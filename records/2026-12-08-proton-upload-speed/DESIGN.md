# Proton Drive capture-to-link speed: diagnosis and design

Branch `perf/proton-capture-speed` (worktree
`/home/patrick/.t3/worktrees/put.gd/perf-proton-capture-spe-5e4766d127a70835`), based on
nightly `597cde259`. Helper at that commit: `148d4c62…` (SDK 0.25.0, Bun 1.4.5), all
redistribution gates closed by #2380. Written 2026-12-07 from code reading; numbers marked
"recorded" come from `tools/proton/VERIFICATION.md` (2026-11-11, d69), everything marked
"to measure" is a hypothesis until the baseline run reports.

## 1. The path today

For one captured image published to Proton with a link:

1. **Action invoked** (`OperationService::invoke`, line ~448): `anticipate(op)` asks
   `ProtonProvider::anticipate`, which starts a `--session` helper and writes `warm`.
   Not done for Edit & upload, for an encrypted request, and **not until `enqueue()` when
   the sensitive text check is on** (`anticipate(op, final=false)` returns early).
2. Capture, encode, stage the artifact, hash it. History rows are written.
3. `OperationService::run`: destination lease, `openSession`, then
   `checkName` → helper request 1: destination read (one batched node read) beside the
   hashed name query. One round trip. Recorded 0.19 s.
4. `upload` → helper request 2. Under 120 KiB one request (recorded 0.64 s for 64 KiB).
   Larger: draft, verification, block request, block PUT to a storage host, commit, five in
   sequence (recorded 1.98 s for 360 KB; the block PUT alone 1.1–1.5 s on the lab uplink).
5. `share` → helper request 3: ownership read, share, link, ownership read again, four in
   sequence. Recorded 0.91 s. The password hashing, modulus read and session-key wrap
   already run beside the transfer and the share request (#1414).
6. Link committed to History, copied to the clipboard.

Between every pair of helper requests the app commits to `history.sqlite`. I count about
eleven commits from enqueue to link (enqueue, names, Running, item preflight, preflight
save, uploading, uploaded, sharing phase, share document, share intent checkpoint, share
result, final). `HistoryStore` opens SQLite with no pragmas: rollback journal and
`synchronous=FULL`, so every commit is several fsyncs, and each `persist`/checkpoint opens
a new connection. Their cost is **to measure**; on btrfs (Patrick's Fedora workstation,
aurora) it may be tens of ms each. None of this is in the recorded probe numbers, because
`proton_latency_probe` journals to plain files.

Recorded totals, helper started 1.5 s ahead, fast connection: 64 KiB 1.73 s, 360 KB 3.09 s.
Cold (helper started at the first request): about 2 s more (64 KiB 4.4 s against 2.3 s
before #1414; the cold figure after #1414 is to measure).

## 2. Where time can still be saved

Each API request from the lab is one round trip to Proton (ping about 125 ms) plus 40–60 ms
of service time on a fast backend: 0.18–0.26 s. A warm small publish is six of those in
sequence plus the body. No change below alters that protocol; they remove waits around it.

| # | What | Where | Saves | When it applies | Helper hash |
| --- | --- | --- | --- | --- | --- |
| P1 | Start the warm-up at invoke even with the text check on, when the destination cannot be encrypted anyway | `OperationService::anticipate` | the whole cold start (1–2 s, to measure) | every Proton upload with the sensitive text check on | unchanged |
| P2 | Keep the signed-in helper for a short time after an operation, re-warmed and health-checked when the next action is invoked | `ProtonProvider` (`Session`, `Waiting`, `anticipate`, `callOnce`) | the cold start, where it is not hidden by a region selection | a second capture within the keep time: full screen, window, file, clipboard, quick regions | unchanged |
| P3 | Fewer and cheaper History commits between helper requests (merge adjacent saves, reuse one connection) | `OperationService::run`, `HistoryStore` | to measure (11 commits × fsync cost) | every upload, every provider | unchanged |
| H1 | Start the pre-link ownership read when the upload completes, instead of when the share request arrives | `runtime.ts` `upload`/`share`, `crypto-cache.ts` `fresh` | the app's commit gap between upload answer and share request, up to one round trip | uploads whose link follows | **changes** |
| H2 | Make the post-link ownership read beside the link request instead of after it | `runtime.ts` `share`, `account.ts` `SharedAccountReads` | one round trip (0.2 s) | new links on a just-uploaded file | **changes** |
| H3 | Open the API candidate connections at process start, before the keychain read and account setup | `account.ts` `fastestConnectionFetch`, `runtime.ts` `--session` | up to two ping round trips of cold start (0.25 s), bounded by the helper's own start time (to measure) | cold starts | **changes** |
| H4 | Compile the helper with bytecode | `provision_runtime.py` | part of Bun's module load (to measure; may be nothing, may not work with this Bun) | cold starts | **changes** |

Considered and set aside:

- **Skipping the pre-link ownership read**: tried in #1414, the SDK reads the node itself.
- **Answering the name check locally** and letting the service's atomic create decide: saves
  one round trip only when a destination read under ten seconds old exists, and makes every
  real collision cost a refused upload plus a full folder listing. Not worth the new paths.
- **Sharing a draft before its commit**, **predicting the link**: the link token comes from
  the service after the node exists.
- **Keeping account answers or keys across helpers**: nothing decrypted or account-specific
  is kept outside a helper process today, and P2 removes the same cost without it.
- **The block path** (five requests over 120 KiB): the limit is the service's, the order is
  the SDK's, and on the lab uplink the block PUT is bandwidth. The baseline traces it once
  more in case one request stands out.
- **WAL or `synchronous=NORMAL` for History**: a storage-format and durability decision that
  reaches every process reading `history.sqlite`. Only raised with Patrick if P3's
  measurement shows commits dominate.

## 3. Rules every change keeps

- A speed-up degrades to today's path; it is never a new way to fail. Each fallback is
  written down and tested (no helper, helper silent, helper dead, answer late, answer
  unclear).
- Nothing new is stored: no session, key, name or answer on disk or in the app.
- The account lock is held for a helper's whole life, as now (a second helper refreshing
  the same session signs the account out).
- Every request still makes its own destination and ownership reads from the service; the
  only reuse is the existing name-check-to-upload ten seconds.
- No credential, session, capability URL, account name or file name in logs, traces,
  reports or commits. Traces record method, path shape and milliseconds only.

## 4. C++-only changes (helper hash unchanged, no gate reopened)

### P1 — warm-up with the text check on

`anticipate(op, final=false)` returns when `op.settings.sensitiveTextCheck` is on, because
the check's editor can still turn Encrypt on, and an encrypted request must reach nothing
before it is encrypted (#2079). Proton declares `encryptUnavailable`: Encrypt can never be
turned on there. So the deferral applies only where encryption is possible for the
operation's destination; elsewhere the warm-up starts at invoke. Use the same availability
answer the Encrypt toggle uses (`encryptOptions`/`encryptStateFor`), not a provider name.
Test in `test_operations`: with the check on, a destination that cannot encrypt is
anticipated at invoke, one that can is anticipated only at enqueue, and an operation that
asks for encryption never is.

### P2 — a kept helper between operations

Today the session's helper is passed on only to an operation already registered
(`Waiting::asked`); otherwise it is retired when the operation's registration ends.

Change: when the last registration for an account ends and its passed-on helper is clean
(waiting for a request, nothing said since its last clean answer), it stays in
`Waiting::helpers` as **kept**, with an expiry `KeptHelperMs` later (start at 90 s; one
constant). It is retired when the expiry passes, when the provider stops, or when anything
about it is unclear.

- **Expiry clock**: `CLOCK_BOOTTIME`, so a suspended machine finds it expired on resume.
  One waiter thread per kept helper on a condition variable, counted in `retiring_` so the
  destructor waits for it; it retires the helper only if it is still the same one
  (by `serial`, a new number given when it is kept).
- **Next action** (`anticipate`): a kept helper is found waiting. Write `warm` to it and
  mark it `warming` with a short settle bound (`KeptWarmMs`, 2500): the warm-up is its
  health check (a dead connection, an expired token, a changed destination all show there)
  and it overlaps the capture. `callOnce` already waits for a warming helper's answer and
  starts its own helper when that answer is late, refused or unclear; a kept helper uses
  the short bound instead of 30 s. Cancels its expiry.
- **Requests without a session** (History's stat/share/inspect) already take a waiting
  helper through `takeStandby`; a kept one is not `warming`, so they use it as it is and it
  ends with them. Setup requests (`connect`, `inspectAccount`, `createFolder`,
  `storeSharePassword`) end it first, as they do a started-ahead helper.
- **Never kept**: a helper that answered anything but a clean result, one whose output is
  readable or closed, one that is not `--session`, and any helper while the provider stops.
- `diagnostics()` reports the count of kept helpers.

Costs to state to Patrick, with numbers from the baseline: the helper's memory for up to
the keep time after each Proton upload (RSS/PSS to measure); "every helper had exited"
checks in memory acceptance must wait out the keep time or the gate reads the kept helper;
another *process* asking for the same account within the keep time waits 2 s and gets
`proton_account_busy` (check `tools/lab` for such a sequence against a running resident).

Tests in `test_proton_transport` with the fixture peer, in the orders the app really calls
(threaded, either order): kept then taken by the next operation after a clean re-warm; kept
helper silent at re-warm → new helper, upload still succeeds; kept helper dead → new
helper; expiry retires it; destructor with a kept helper ends promptly; setup request ends
it first; two operations invoked together still share one helper whichever runs first.
Confirm each new test fails on the old code.

### P3 — History commits on the hot path (only if the baseline shows a cost)

Candidates, in order of safety: reuse one `HistoryStore` connection for a run's
checkpoints instead of opening one per `persist`; merge adjacent saves that nothing
observable separates (names chosen + Running; item preflight + preflight save; sharing
phase + share document). Journal-before-mutation order is untouched: the intent is still
durable before the request that depends on it is written to the helper.

## 5. Helper changes (one new helper hash for all of them)

Any edit to `tools/proton/*.ts` or the compile flags changes the helper's SHA-256. That
means: rebind `notices/SOURCES.json` (`helperSha256`, overlay file hashes), set the three
proof flags false and list both gates in `openGates`, and repeat the native relink proof
and desktop acceptance (what #2380 just did for 148d4c62) before the next stable. Every
SDK or Bun bump reopens the same gates, so these changes cost nothing extra if they ride
with one. They are stacked after the C++-only changes so Patrick can take either stack.

### H1 — pre-link read started at upload completion

In `upload`, when `request.linkFollows` and the upload completed, start the same read
`share` begins with (`readFile` for the new receipt) at once, on its own abort controller
(the upload request's is aborted when it answers), and keep its promise beside
`uploadedHere`. `share`'s first `ownershipAfterUpload` read takes that promise when it is
for the same node, revision, publication and destination; any other request drops it, as
it drops `uploadedHere`. An `early` answer goes through the existing re-read pauses.
`RequestCache.fresh` becomes a depth counter: two overlapping fresh reads must both miss
the cache until the last one ends.

### H3 — connections opened at process start

`--session` calls `useFastestApiConnection()` and opens the six candidate connections
before the first request line is parsed. `race` uses candidates that are already open and
opens the rest; a pre-opened candidate that failed counts as one that never answered;
candidates not used within five seconds are closed. Proxy environment: none opened, as now.

### H2 — post-link read beside the link request (Patrick decides)

For a just-uploaded file, start the second ownership read when the link's request is
dispatched and await it after `shareNode` returns; an early or unclear answer falls back
to the read made afterwards, as today. Trade: the documented check moves from after the
link's answer to during its request, so a change by someone else landing in that last
~0.2 s is no longer seen before the URL is returned. Benchmarked as its own variant and
left out unless Patrick takes it.

### H4 — bytecode (measure first)

Time `--version` and spawn-to-first-request for the helper built with and without
`--bytecode`. Kept only if it saves 100 ms or more and every provisioning test passes.

## 6. Measurement

Baseline (published nightly helper) and after, on a builder against the lab account:

- **App timeline** per stage from invoke to link-in-History, with the resident's own
  commits: file uploads of 64 KiB, 360 KB and 3 MB, a desktop capture, with the text check
  off and on; helper started ahead, cold, and kept.
- **Helper trace**: spawn → first request dispatched → connection chosen → `warm` answered,
  then each request of name check, upload and link (method, path shape, ms).
- **Idle helper**: RSS and PSS of a warm, waiting `--session` helper.
- Alternate variants in one loop (Proton's latency swings 2x between minutes), n ≥ 8 per
  cell, report mean and range, and a same-hour nightly control for anything over 4 MiB.

## 7. After the baseline (2026-12-08 04:19–04:34 UTC, d69, helper 148d4c62)

Full numbers: `baseline.md` beside this file. What they changed:

| Item | Measured opportunity | Decision |
| --- | --- | --- |
| P1 | With the text check on the helper is spawned 2.6 ms after the check ends (4237 ms after invoke on a delayed desktop capture, against 33 ms with it off); the cold warm-up it then pays is 1284 ms | do (C++-only) |
| P2 | A second upload 10 s after the first starts a new helper every time (8 of 8) and waits 1365 ms for its warm-up. A waiting helper holds 70 MiB PSS, 113 MiB just after a 3 MB upload | do (C++-only); keep time and memory are Patrick's call |
| P3 | 16–18 History commits per publish at 6.4 ms each, about 110 ms in all; the gaps between helper requests are 30 ms and 50 ms. Merging saves at most 40–60 ms and touches the journal order. aurora's home is ext4 too, 1.6 ms per commit | not done |
| H1 | The app's gap between the upload's answer and the share request is 50–66 ms | do, in the helper stack |
| H2 | The post-link read is 186–199 ms | own commit, Patrick decides |
| H3 | The helper dispatches its first request 155 ms after spawn, so connections opened at start gain under 60 ms | replaced by H3b |
| H4 | Bun 1.4.5 refuses `--bytecode` with top-level await; startup is 93 ms in all | dropped |

**Cold warm-up is four rounds in sequence** (1180 ms): start 155 ms, connect 315 ms, then
`addresses` on six connections (200 ms), then `users` beside `my-files` (200 ms), then the
root share beside the destination read (200–300 ms). The second round waits only because
every request queues behind the connection choice.

### H3b — reads that queue behind the connection choice join it

A GET that arrives while the first choice is undecided is sent on every candidate
connection too, and is answered from the winning connection's stream when the choice is
made; the others end with their connections. A GET changes nothing however often it is
seen, which is the rule the race already relies on. Requests that are not GETs wait as
now. No winner: the ordinary client carries it, as now. Expected: one round less,
about 200 ms off every cold start.

Before building it: confirm in the pinned account code that several requests answered 401
at once make **one** token refresh. Two refreshes of a rotating token sign the account out.
If that is not certain, a joined GET whose winning answer is a 401 is not handed on; it is
sent again alone after the first GET's own answer has been handled.

**The upload itself is at TCP's floor, not bandwidth's.** 64 KiB takes 600 ms in one
request and a 360 KB block 1231 ms, on connections that have carried almost nothing: at a
125 ms round trip, slow start needs three and five round trips for them. Nothing in the
helper or the app changes that.

Expected after both stacks: a file upload with no lead falls from about 3.35 s to about
2.2 s when a kept helper is there, and about 3.1 s cold; a publish whose helper is already
warm falls from about 1.81 s to about 1.76 s, or 1.57 s with H2.

## 8. Owner decisions, 2026-12-08

**H2 is taken** (the post-link ownership read beside the link's request), with three
tightenings: the read goes out after the link's request is dispatched; only a clean `own`
is believed, anything else is read again after the link; only for a new link on a file the
helper has just uploaded. H1 stays set aside.

**N1 — a capture's name is not checked before its upload** (taken). Before every upload
put.gd asks Proton whether the name is free (one round trip, 0.19–0.21 s measured). Proton
refuses a duplicate name itself when the upload starts, so the question only matters when
there is a collision, and a capture's name carries its time.

- *Application.* A provider may say what reference a name check would return for a free
  name without asking (`StorageProvider::absentReference`, empty by default; Proton returns
  account root, folder and name, the same object its helper's check returns). In
  `OperationService::run`'s preflight, an item whose name put.gd made from the capture's
  time (a capture, with naming mode `original`) takes that reference with condition
  `absent` instead of calling `checkName`. Files, clipboard files, file-manager uploads,
  pages, templates and generated random names keep the check. Everything after the
  preflight is unchanged: a refused upload is `collision`, reconciled, and renamed or
  skipped by the existing code, whose later name checks are real ones.
- *Helper.* An upload with no name check before it reads the destination itself, which is
  the same round trip. So the warm-up's destination read serves the one upload that
  follows it within ten seconds, exactly as a name check's read does today
  (`checkedDestination`). A capture finished within ten seconds of its invoke then starts
  its upload with no request before it; a slower one reads the destination itself, as
  costly as today's name check.
- *What gets slower.* A real collision (two captures named in the same second, or a name
  already in the folder) costs a refused upload and a full folder listing before the
  rename, where the check cost one round trip. The outcome is the same.
- Alone, the application half saves nothing and loses nothing; the saving needs both.
