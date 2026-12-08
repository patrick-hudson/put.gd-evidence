# PR 2457 packaged Proton helper acceptance

Two sequences on d69's real desktop completed all 12 uploads and created working links. Cases 3 and 4 FAIL their unconditional same-helper/kept-count expectations in round 2: a 6.022-second name check correctly triggered the documented slow-helper retirement. The other case expectations passed. This is explained behavior, not evidence of an upload-only retention defect. No additional runs were made to replace that result.

Host: d69, 192.168.68.69, physical Debian GNU/Linux 13, KDE Plasma/KWin 6.3.6, native Wayland (`XDG_SESSION_TYPE=wayland`, `XDG_CURRENT_DESKTOP=KDE`). Aurora was originally assigned, but another campaign held its desktop, so the coordinator changed the host to d69. Nothing was staged on Aurora.

Package: artifact `release-native-debian13`, GitHub CI run **48143473460**, attempt **2**, event `pull_request`. Package file `putgd_26.1208.8349~dev+ge79770afd5e1_amd64.deb`.

- SHA-256: `146729fea6b7f63f30b1c1c8734bb27027dac2a5ecf992367e5e4e8c477ec304` (workstation and copied file independently agree).
- Resident reports `putgd 26.1208.8349-dev+ge79770afd5e1`.
- Package commit **e79770afd5e1f62f2ce0954f6cb01864e2f02a3f**, GitHub's test merge of PR head **48dfa2b3c6d512313094faaf8906a3f113f1797a** into nightly **dd1456bffe864cf5d94eb778a323a0c30572e639**. It is not described as a build of the head alone. The API parents and artifact build metadata agree. Tree `7001ec0e616f11a57a7e022ecd452a5b25d3fb5d`, clean build.
- Bundled Proton helper SHA-256: `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b`.

Both leases were acquired successfully before desktop work: desktop **2026-12-08T19:55:54Z**, Proton **19:55:56Z**, session `pkg2457-d69`. UTC event times below use the builder's clock. No quiet lease was taken. Periodic heartbeats succeeded.

The deb was extracted with `dpkg-deb -x` to the new private scratch `/home/patrick/work/tmp/pc.viHnO0/app`, without a system installation. The resident used the packaged launcher and binaries and the native desktop/keyring; no source-built executable was substituted. New private config/data/state profiles routed every capture action and file upload defaults to the lab Proton destination with share publication. No session material was read or copied. Notifications were disabled; local copies were saved privately as byte-comparison oracles. Synthetic 3,000,000-byte PNGs used valid IHDR/IDAT/IEND chunks plus an ancillary padding chunk. The full-screen pattern contained 20 lines of readable synthetic prose and no email or account data. An explicit capture delay was three seconds. Recognition was observed, not inferred from its enabled setting.

Before each resident launch, resolved socket paths were checked: session 33, D-Bus 18 and Wayland 24 UTF-8 bytes, all below 108. Temporary `putgd.desktop` files named the exact extracted executable for Plasma capture permission and were removed with a desktop-cache refresh. Startup used the normal initialization settle (seven seconds, plus three seconds after routing or restart); “restart uploads” means the first upload after that settle, with no account-lock workaround.

| Case | Runs | Result | Observation |
|---|---:|---|---|
| 1. Capture, text check on, early helper | 2 | PASS | Round 1 exec PID 2194887 at 19:57:49.384764, invoke 19:57:49.359479; recognition 19:57:52.827–55.052. Round 2 exec PID 2200236 at 20:05:00.309640, invoke 20:05:00.283811; recognition 20:05:03.745–05.971. Both linked. |
| 2. Second capture within 20 s | 2 | PASS | Invoked 0.067/0.059 s after preceding terminal-link observation; same helper pipe, no new exec, exactly one warm write before name check in both rounds. Both linked, downloaded identically and revoked. Round 2 helper retired after its slow name check (below). |
| 3. 3 MB PNG within 20 s, same helper | 2 | FAIL against expectation in round 2 | Round 1 reused 2194887; round 2 used new 2200863 because 2200236 had retired. Invocations were 0.072/0.064 s after preceding terminal-link observation. Both files uploaded and linked. |
| 4. Kept count 1 and only extra put.gd process | 2 sequences | FAIL against expectation in round 2 | Round 1 counts after the first three uploads: 1,1,1. Round 2: 1,0,1. With the evidence UI closed, inventories showed resident+one helper only. OCR helpers were temporary during recognition. The UI was deliberately open for the retained Settings/History frames. |
| 5. Idle expiry and wait tool | 2 | PASS | Read-only wait tool began at kept=1 with one PID and finished at kept=active=0 with no PID, 90.067/90.035 s after the final upload's completion observation. A second invocation returned none immediately. Account lock files were absent. |
| 6. Public download and revoke | every created link | PASS | Every original recipient download matched saved/uploaded bytes exactly; every link was revoked through its exact History row, then a fresh uncached navigation showed unavailable. Counts are recorded below. No capability URL was retained. |
| 7. Text check off, two files 15 s apart | 2 pairs | PASS | Round 1 helper 2196338 reused; round 2 helper 2201625 reused. Gaps 15.059/15.058 s. All linked and were subsequently verified/revoked. |
| 8. Quit soon after upload; restart | 2 | PASS | Quit called less than 0.1 s after upload observations; resident exits took 0.141/0.088 s, with no helper remaining. First uploads after restart linked, without `proton_account_busy`. |

## Round 2 slow-name finding

The second capture took 15.042420 seconds from invocation to terminal-link observation. The validated four pipe requests were warm, name check, upload and link. There was exactly one warm request and no helper exec during this operation.

| Segment | Seconds |
|---|---:|
| Invoke to recognition start, including three-second countdown and capture | 3.355188 |
| Recognition | 2.217000 |
| Recognition end to name request (includes artifact staging) | 0.175382 |
| Name request, write to answer | **6.021973** |
| Name answer to upload write | 0.030502 |
| Upload request, write to answer | 2.142912 |
| Upload answer to link write | 0.046359 |
| Link request, write to answer | 0.928366 |
| Link answer to completion poll | 0.124738 |

Warm write: 20:05:09.947616; resident reads its answer by 20:05:15.668125: **5.720509 s** observed write-to-read interval. This overlaps the countdown, acquisition and recognition; it is not added again to the table. That final read itself took **25 microseconds**, so there was no additional material warm-up wait after staging. The trace did not include helper `writev`, so it does not establish when the helper originally wrote that buffered answer, or a literal helper wire latency.

Name request: 20:05:15.668382–21.690355. This exceeds the 2.5-second name/share/stat/reconcile slow threshold. Upload slowness alone would not trigger retirement; here the name step establishes why retirement was appropriate. PID 2200236 exited normally at 20:05:24.879822, 83.410 ms before terminal observation; PID 2200863 was executed at 20:05:25.056168, **176.346 ms after the old helper exited**. There was no overlap. The case 3 and 4 FAIL lines remain beside this explanation.

## Harness attempts and limitations

The initial Fedora artifact reported the test-merge commit rather than the originally required PR head, so deployment stopped. The coordinator corrected the identity gate to that verified test merge and changed the target to d69. No blocked record was published and no Aurora lock was acquired.

The first capture request incorrectly included unsupported `profileId` in `action.invoke`; it returned `invalid_request` before any upload. The resident exited cleanly (0.195 s, no helper). The corrected request relies on the already configured action route; file uploads still pass their required `profileId`. This was a harness error, not a product result.

Round 1's initial recipient driver reused one Firefox instance. The nightly completed-download oracle expects one completed download, so it waited on the second despite the actual downloaded bytes matching the saved original (433,465 bytes). The exact driver PID was paused, its own Firefox was stopped, and the remaining five links were checked with one fresh kiosk/profile per link. All five passed, including a fresh repeat of the second capture's recipient check. The original driver was resumed so its `finally` cleanup settled History and quit the resident; its expected Firefox-connection error is retained as a harness outcome. Round 2 used a fresh recipient per link throughout. A driver syntax error before round 2 launched any app was corrected and its output preserved. A separate desktop-version query without graphical environment aborted; repeating it with the actual desktop session environment returned Plasma 6.3.6. This was the version-query process, not the running desktop or app; no app crash/error dialog was observed.

Each recipient uses Firefox ESR kiosk without an address bar, receives the capability only over its in-memory protocol, downloads to a private runtime tmpfs directory, and compares original bytes using the nightly recipient oracle. Preview pixels alone were never counted as proof. Links were reloaded after revocation from about:blank with memory/disk caches disabled. Download checks and revocations ran after the retention/quit sequence, so they did not reset the idle test. Only yes/no link results and payload sizes are retained. No pre-existing account object was intentionally changed; the run created only synthetic uploads and revoked their own links.

`strace -f -ttt -T -yy -s 0` retained process/pipe timing and byte counts, with read/write strings elided. Validated four-request pipe sequences distinguish warm/name/upload/link. Resident log extraction is allowlisted to event names, UTC time and operation ID; no raw fields, receipt, account details or remote names are exported. Trace read intervals are resident-observed, and completion polling gives an upper bound on terminal completion. The first-round saved first trace predates its off pair; their reuse is established by live PID samples. The second-round first trace includes its off pair. Full traces and test drivers remain private on the workstation, outside source and the published record.

## Final accounting and cleanup

Live operations: 2026-12-08 **19:57:49–20:07:54 UTC**; final recipient revocation and resident cleanup completed **20:09:27 UTC**. All **12 created links were revoked**; 12/12 recipient downloads matched their source bytes, and 12/12 post-revocation navigations showed unavailable (yes). There were no unknown share outcomes, no account-busy errors, no abandoned helpers and no app crash or error dialog. The `passed` field on individual operation records means the upload completed with a link; the table above separately judges the stricter process-retention expectations.

The safe export is 15,134,720 bytes, SHA-256 `7403f3cf42ef95ca70aaecfafd77091f7132540f86154c8310b941654fcc052f`; every exported file was independently compared with the remote SHA-256 before remote deletion. The extracted package, both private profiles, the failed-attempt profile, test scripts, scratch payloads and traces under the exact scratch directory `/home/patrick/work/tmp/pc.viHnO0` were removed. Temporary desktop entries were removed and Plasma's desktop cache refreshed. All owned resident, OCR, capture-pattern, trace and Firefox processes ended. The private runtime download/profile directories were removed. Nothing was added on Aurora.

Locks released: **yes**. Proton verified-clean release at **20:10:21Z**, desktop verified-clean release at **20:10:22Z**, both exit status zero. Host release receipts are `~/putgd-lab/locks/history/2026-12-08T20-10-21Z-proton-release.json` and `2026-12-08T20-10-22Z-release.json`. Release found only its two pre-existing baseline items: the standing signer agent and existing putgd cache, with no putgd package installed (old Debian config-files-only state unchanged). Left on d69: the lab's 12 synthetic uploaded files with their links revoked, normal lab session/keyring and pre-existing host state, plus the lock receipts. No campaign scratch or process remains.

The published frames were each visually reviewed: History shows three synthetic uploaded items with Shared link state, and Settings shows Text & redaction. No frame contains a capability link, account identity or email. Published text was checked for capability/account patterns and scanned with the CI-pinned gitleaks 8.30.1 before publication. Raw profile/History data and session contents are excluded. Source checkouts were not edited, committed or pushed, and no comment was left on the desktop repository.
