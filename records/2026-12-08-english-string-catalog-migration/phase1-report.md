# English string catalog — phase 1 report (2026-12-08 17:45Z / 11:45 CST)

Worktree `/home/patrick/.t3/worktrees/put.gd/feat-english-string-cat-8de540eb9b4d7273`, branch
`feat/english-string-catalog` at `origin/nightly` 692dc77b8. Everything is under `work/strings/`
(gitignored): `map_r3.csv`/`.json` (the map), `findings.json` (every council find),
`council_r{1,2,3}_{opus,sol,gemini}.md`, scanners `scan.py`/`scan_r2.py`, `fold.py`.

## The map

68,042 string literals scanned (C/C++, the GNOME extension, MCP Python, shell launchers, AppRun,
.desktop/.nemo_action/.contract/AppStream, file-manager manifests, viewer.html). 662 the scanner
couldn't place were read by two Sonnet passes; council finds were folded in on top.

| Category | Rows | Meaning |
| --- | ---: | --- |
| user | 6,558 | a person reads it (windows, tray, notifications, dialogs, file manager, desktop files) |
| message | 3,845 | `Error.message`/status prose from the resident, core, workers, adapters |
| cli | 173 | `putgd-cli` output |
| agent | 153 | MCP tool descriptions and returned text |
| log | 943 | log-only, stays English, out of the catalog |
| ident | 55,996 | codes, keys, paths, SQL, regex, CSS, D-Bus, HTTP, scripts |
| name / dev | 224 / 150 | brands; test and diagnostic helpers |

About 10,700 catalog rows hold 7,892 distinct texts. Of those rows, 1,626 are glued with `+` or
`<<`, 721 have placeholders, and 322 are in code that compares or rewrites them.

By area (user + message): storage workers 1,923; other windows 1,660; Settings 1,581; History
1,085; resident 1,013; desktop adapters 708; core 612; recording/scroll helpers 546; recording
review 399; tray 222; image editor 132; hotkeys 147; GNOME extension 129; viewer 84;
encrypt 46; packaging 36; secrets 21; file-manager plugins 11; the rest under 10 each.

## The council (Opus 5.5, GPT 6.1 Sol, Gemini 4 Neon, all high; three rounds)

The council flagged 419 sites, and 304 of them were wrong or missing in my round-1 map:

| Kind | New sites |
| --- | ---: |
| Wrong category or missing (misses) | 137 |
| Self-parse: code that tests, rewrites or keys on its own English | 73 |
| False positives | 58 |
| Glued sentences and plurals not flagged | 36 |

Credit by member: Gemini 187, Opus 80, Sol 80 (some sites were found by more than one member).

Misses by round: 86 → 82 → 30. **Convergence was not reached.** Round 3 had each member sweep one
slice of the tree, and all three still found new sites. Almost all of them were composition
problems, not wrong categories: sentences built from pieces, re-cased or re-punctuated messages
embedded in others, manual plurals, and code that tests its own English. The most serious of
these break features as soon as text changes:

- Settings pages are looked up by their visible tab text (`SettingsWindow.cpp:3660`, about 12 callers).
- History picks the row's click action by comparing button text (`HistoryWindow.cpp:1767`).
- Hyprland finds put.gd's own binds by their description (`HyprlandShortcuts.cpp:236,251,435`).
- The GNOME extension finds the recording bar by its window title (`extension.js:1710`).
- ShortcutEditor, ReviewWindow, BudgieSourceAdapter and ScrollCaptureService branch on message
  prefixes.
- TrayController rewrites its own notification sentences.

A literal-level scan can't settle these. They have to be resolved by hand, file by file, during
the rewrite.

## Settled design (all three members agree after round 3; their objections are folded in)

1. **Catalog file.** `src/strings/en.toml` is the one source of truth.
   - Entries have stable ids (`area.topic.name`) and `%{name}` placeholders. `{token}` collides
     with the `{filename}` text users already see.
   - Plurals have `one`/`other` forms and a declared count parameter.
   - Each entry has a `context` note.
   - `translate=false` marks brands, code snippets passed as arguments, and identities used
     outside put.gd: Hyprland bind descriptions, the recording-bar title, the systemd
     Description, XDG tokens and file-manager script names.
2. **Generator.** A Python generator (stdlib `tomllib`, no Qt LinguistTools, no new build
   dependency) emits:
   - per-area headers with one `constexpr` English string, a dense index and a typed accessor
     per id, so the compiler checks ids and arguments and `--gc-sections` keeps only what each
     binary uses;
   - `en.cat`: a versioned header, content checksum, `offsets[]` and a UTF-8 blob.
3. **Loading (the file Patrick asked for).**
   - Lookup starts itself on first use (`call_once`), so it works before Qt starts, without
     Qt, and from static tables.
   - It maps `<prefix>/share/putgd/strings/en.cat`, found from the executable's real path for
     bin, libexec helpers and the AppImage (`PUTGD_STRINGS_DIR` for tests).
   - Before use it checks length, every offset, UTF-8, the checksum, and a build fingerprint
     compiled into the consumer. That last check catches a valid catalog from another build.
   - On any failure it uses the compiled English and writes one log line.
   - The file is installed by the normal CMake install for DEB/RPM/pacman/AUR/AppImage. Tests
     cover installed, relocated, missing, corrupt and wrong-build catalogs in every executable.
4. **Text rules.**
   - Placeholders are filled in one pass; producer messages keep English number formatting.
   - One helper builds lists, with "and" or "or" and two-item and 3+-item forms.
   - No "sentence surgery": no chopping, re-casing or re-punctuating one message to embed it in
     another. An embedded message gets its own clause form in the catalog.
   - `ByteSize::labels` and the "a"/"an" logic go.
5. **Non-Qt consumers** get build-time output from the same catalog:
   - `strings.js` for the GNOME extension;
   - a sourced `strings.sh` for AppRun;
   - build-time substitution for the standalone shell scripts and `packaging/install.sh`;
   - a C header for the file-manager plugins;
   - a Python module for the MCP helper's returned failure text.

   Stay outside the catalog file, inventoried and checked:
   - MCP tool descriptions stay English in Python;
   - viewer.html keeps its pinned `WORDS` table;
   - `.desktop` and AppStream files stay native.
6. **`Error.message`** is built from the catalog where the message is made and stays canonical
   English for agents, logs and stored rows. Carrying the message id and arguments over IPC
   for translation in the UI waits for the first real translation.
7. **Prerequisite PR.** A small PR removes all 73 self-parse and display-as-identity sites,
   replacing them with codes and state, before the migration.
8. **CI check.** `tests/ci/test_strings.py` in the contracts group.
   - Log calls are exempt by the function they go through.
   - The allowlist `tools/strings/allow.tsv` is keyed by path + sha1(text) + reason; a stale
     entry fails.
   - The scanner's false-positive classes are fixed before the allowlist is seeded.
   - Fixtures cover labels derived from state, `.arg()` fragments and nested JS templates.
   - It also checks that ids are used and defined, placeholders and plurals are complete, no
     code compares or re-cases catalog output, and the generator's output is reproducible.

## Dissent left on record

- **Qt Linguist.** Gemini (round 1) wanted Qt `.qm` with source-text keys and Sol wanted `.qm`
  with ids. Both accepted the custom catalog in rounds 2–3. The trade is no new build dependency
  and compile-checked ids, against reimplementing what Qt gives for free (plural rules for other
  languages, Linguist and Weblate `.ts` tooling). The generator can export `.ts`/`.po` later.
- **Message ids over IPC.** Opus and Sol wanted ids and arguments carried over IPC now. I
  deferred that as scope for English only, and both agreed.

## Landing plan

1. **Self-parse PR (now, small).** It changes behaviour only where code reads its own text.
2. **Merge the open PRs first:** #2417, #2413, #2443, #2440, #2451, #2435.
3. **One migration PR from nightly head**, built by `tools/strings/migrate.py`:
   - it rewrites by file + text + occurrence and fails loudly on ambiguity;
   - English stays byte-identical except at the hand-rewritten fragment sites;
   - it moves the 183+ English-text test assertions;
   - it installs `en.cat` and turns the check on.

   Built by Opus implementers split by area on one branch; reviewed by a council pass on the diff,
   whose job is to find any user text the rewrite skipped.
4. **Open branches** run `migrate.py --rebase`, which assigns ids to their new literals.
5. **Docs PR**, linked and merged after the code PR.

## Decisions for you

1. **Convergence.** Stop the full-tree rounds here and treat the migration's file-by-file hand pass
   plus the CI check plus a council review of the diff as the closing sweep (my recommendation),
   or run a fourth whole-tree round first.
2. **MCP tool descriptions** stay English in Python (agent API). Patrick said "all of them";
   confirm or move them into the catalog too.
3. **Message ids over IPC** stay deferred until a real translation.
4. **Scale.** About 10.7k literals, about 1,600 glued lines and 73 self-parse sites. The
   migration is a multi-day, very large PR and needs a short merge freeze on nightly while it
   lands.

## Infra branch notes (`feat/english-string-catalog-infra`, 1bb6d55)

- `tests/desktop/test_surface_clipboard.py::ClipboardLeaseTests::test_runner_pipe_eof_restores_all_bytes_and_exits`
  failed once on aurora-amd on both unchanged nightly and the infra branch, and passed on rerun.
  Nightly CI (run 48116607188, d1897d3a1, `contracts` job) passes it (569 passed, 1 skipped):
  an aurora timing/setup flake, not a nightly failure. No issue filed.
- Storage worker's surface pytest showed 2 accessibility failures. They also fail on the base commit, and
  that run was local, not CI. Nightly CI (run 48189064101 at e3adf367c, contracts job) shows 569 passed and
  1 skipped, with 0 failures. Treated as a local environment issue, not a nightly failure; no issue filed.
