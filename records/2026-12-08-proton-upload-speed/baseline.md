# Proton Drive capture-to-link latency baseline

Measurement campaign: **2026-12-08 UTC** (night of December 7, Chicago). d69, Debian 13, physical Plasma Wayland desktop; synthetic payloads in the isolated lab destination. Read-only source worktree, no implementation changes.

- Source: nightly commit 597cde2597912daf2efaf04ffa93e30661c77a99, CI run 47978433212, artifact release-native-debian13, package version 26.1208.8157~nightly (extracted, not installed).
- DEB SHA-256: 219b8e6ef71ba5258d134a92d7a3663d83c1431cc92163f393f0f8173867c30e.
- Packaged helper SHA-256: 148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b. Scratch provisioning from the same source reproduced that exact hash (SDK 0.25.0, Bun 1.4.5).
- Timing lease, Proton lease, and desktop lease taken at 04:18:43, 04:18:45 and 04:18:48 UTC. Initial load: 0.01 / 0.05 / 0.05 (4 CPUs).
- Raw evidence on d69: /home/patrick/work/tmp/pbs.AEDdDe (private mode 0700), including sanitized request traces, syscall trace, per-run event tables, scripts and provisioning/build logs. Sizes: 64 KiB = 65,536 bytes, 360 KB = 360,000 bytes, 3 MB = 3,000,000 bytes.
- This is comparative performance evidence, not a graphical release-acceptance gate. No account identities, credentials or capability URLs are included in retained traces/report.

## A. Helper/session latency

Method: exact sources at the nightly commit were provisioned on d69, reproducing the packaged helper SHA-256. A Bun source-run preloader wrapped HTTP/2 stream requests/end and global fetch request/response-header events; it recorded only method, allowlisted path shape (:id for every unrecognized segment, query omitted), host class, connection number, start and end epoch milliseconds. No bodies, headers, identities or URLs were recorded. One new --session process per publish, warm → checkName → upload (linkFollows:true) → share(create) → share(revoke). Eight cycles alternated the three exact byte sizes. Storage host hint was carried in memory from the preceding block upload, like the resident. 24/24 uploaded, shared and revoked. Source instrumentation is not a compiled-helper timing; the package is measured separately in B and C.

Source timings: 04:19:56.852–04:22:12.787 UTC; first load average 0.188, overall 1-minute load mean 0.2 (0.2–0.4). Per-size 1-minute load means/ranges: 64 KiB 0.2 (0.2–0.3), 360 KB 0.2 (0.2–0.3), 3 MB 0.3 (0.2–0.4). All times below are milliseconds, mean (min–max), except where labeled otherwise.

| Stage | 64 KiB, n=8 | 360 KB, n=8 | 3 MB, n=8 |
|---|---:|---:|---:|
| Warm request | 1213.4 (1044.7–1631.8) | 1248.2 (1051.2–1746.1) | 1078.2 (1033.9–1153.3) |
| Name check | 207.3 (184.4–278.1) | 194.1 (180.5–208.4) | 194.4 (184.5–198.0) |
| Upload | 654.5 (553.2–960.6) | 2099.3 (1947.6–2341.7) | 3214.2 (2845.9–3838.3) |
| Link | 950.0 (899.7–1017.1) | 937.4 (893.4–1009.3) | 921.8 (889.4–957.6) |
| Warm publish: name to link | 1812.1 (1665.6–2198.0) | 3232.0 (3071.6–3460.6) | 4338.9 (3949.1–4957.2) |
| Cold publish: spawn to link | 3026.0 (2741.2–3748.4) | 4480.9 (4133.6–5184.2) | 5418.5 (4988.8–6027.4) |
| Revoke (outside publish) | 1351.5 (1284.9–1436.0) | 1373.4 (1257.1–1707.4) | 1317.5 (1229.4–1486.9) |

### A1. Startup and warm-up

| Measurement | Mean (min–max), ms | n |
|---|---:|---:|
| Packaged compiled helper --version (wall, including exit) | 93.4 (92.6–95.2) | 20 |
| Source spawn → first API dispatch | 155.0 (152.7–161.2) | 24 |
| Winning request dispatch → winning connection connect event | 314.5 (284.0–460.0) | 24 |
| Source spawn → first connection selected (winning GET end, identified by the connection used by the next non-race request) | 669.6 (590.5–844.2) | 24 |
| Source spawn → warm answer | 1180.4 (1034.4–1746.5) | 24 |

The first GET to /core/v4/addresses goes to six fresh connections in parallel. Four of 24 publishes opened a second six-candidate race for a better connection; raw traces distinguish these from substantive requests. Candidate end times for losing streams can be cancellation, not server completion. The chosen GET is followed by /core/v4/users and /drive/v2/shares/my-files concurrently. The first connection-choice gate serializes their dispatch behind the addresses GET, though these reads have no inherent data dependency on the addresses HTTP answer. Root share GET depends on My Files naming it; the batched destination read overlaps part of the root share GET. openAccount needs keychain/session setup before authenticated dispatch; opening the TLS candidates earlier would not need that account data. This is a latency decomposition, not a tested H3 variant.

Representative chronological warm trace, 64 KiB run 0 (offsets from spawn; end = offset + duration; API unless stated):

| Method | Path shape | Start | Duration | End |
|---|---|---:|---:|---:|
| GET × 6 | /core/v4/addresses | 158–162 | 527–534 | 687–693 |
| GET | /core/v4/users | 690 | 177 | 867 |
| GET | /drive/v2/shares/my-files | 690 | 196 | 886 |
| GET | /drive/shares/:id | 887 | 197 | 1084 |
| POST | /drive/v2/volumes/:id/links | 917 | 188 | 1105 |
| — | warm answer | — | — | 1129 |

All race candidate requests (GET, API, /core/v4/addresses); start relative to spawn, duration to stream end/cancel, ms mean (min–max). The second race is not always wholly inside warm.

| Candidate | n | Start | Duration |
|---|---:|---:|---:|
| 1 | 24 | 155.0 (152.7–161.2) | 519.1 (437.0–683.0) |
| 2 | 24 | 157.2 (154.7–164.2) | 517.8 (440.0–685.0) |
| 3 | 24 | 157.9 (154.7–164.2) | 516.7 (440.0–686.0) |
| 4 | 24 | 158.2 (155.7–164.2) | 516.0 (440.0–686.0) |
| 5 | 24 | 158.8 (155.7–165.2) | 515.8 (439.0–685.0) |
| 6 | 24 | 159.0 (156.2–165.2) | 515.8 (439.0–685.0) |
| 7 | 4 | 961.4 (930.6–1000.2) | 522.8 (463.0–653.0) |
| 8 | 4 | 962.1 (931.6–1001.2) | 522.2 (463.0–653.0) |
| 9 | 4 | 962.9 (932.6–1002.2) | 520.5 (460.0–651.0) |
| 10 | 4 | 963.1 (932.6–1002.2) | 521.5 (462.0–652.0) |
| 11 | 4 | 963.1 (932.6–1002.2) | 521.5 (462.0–652.0) |
| 12 | 4 | 963.9 (933.6–1003.2) | 520.5 (461.0–652.0) |

### A2. Per-request trace

Start offsets below are **relative to the corresponding helper request dispatch**; warm offsets are nearly the same as spawn (the pipe write immediately follows spawn). Duration is HTTP/2 stream end or fetch response headers for storage, so the latter measures until headers, not body drain. Every row is n=8 except noted; exact per-run start/end values, including all race candidates, are in the 24 source traces. Paths are the observed sanitized shapes; unknown static path segments are also :id, rather than risk revealing identifiers.

#### 65,536 bytes

| Stage | Method | Host | Sanitized path | Start offset, ms | Duration, ms | n |
|---|---|---|---|---:|---:|---:|
| warm (chosen) | GET | API | /core/v4/addresses | 157.6 (155.1–160.3) | 523.0 (444.0–664.0) | 8 |
| warm | GET | API | /core/v4/users | 683.8 (604.6–822.1) | 254.2 (175.0–470.0) | 8 |
| warm | GET | API | /drive/v2/shares/my-files | 684.0 (604.6–822.1) | 200.6 (152.0–305.0) | 8 |
| warm | GET | API | /drive/shares/:id | 886.4 (758.6–1129.1) | 200.9 (169.0–250.0) | 8 |
| warm | POST | API | /drive/v2/volumes/:id/links | 987.0 (855.9–1335.6) | 201.5 (163.0–273.0) | 8 |
| checkName | POST | API | /drive/v2/volumes/:id/links | 1.8 (1.2–2.1) | 187.1 (165.0–257.0) | 8 |
| checkName | POST | API | /drive/v2/volumes/:id/links/:id/:id | 2.4 (2.0–2.9) | 169.9 (149.0–231.0) | 8 |
| upload | POST | API | /drive/v2/volumes/:id/files/:id | 47.0 (45.6–50.6) | 601.4 (491.0–897.0) | 8 |
| upload | GET | API | /core/v4/auth/modulus | 167.0 (165.1–173.6) | 347.5 (278.0–687.0) | 8 |
| create | POST | API | /drive/v2/volumes/:id/links | 8.9 (8.2–9.3) | 185.2 (170.0–201.0) | 8 |
| create | POST | API | /drive/volumes/:id/shares | 230.6 (214.0–247.3) | 260.2 (255.0–273.0) | 8 |
| create | POST | API | /drive/shares/:id/urls | 496.5 (484.0–506.3) | 228.1 (180.0–302.0) | 8 |
| create (post-link) | POST | API | /drive/v2/volumes/:id/links | 725.9 (683.1–791.2) | 199.1 (181.0–219.0) | 8 |

#### 360,000 bytes

| Stage | Method | Host | Sanitized path | Start offset, ms | Duration, ms | n |
|---|---|---|---|---:|---:|---:|
| warm (chosen) | GET | API | /core/v4/addresses | 157.6 (153.9–160.8) | 543.1 (466.0–683.0) | 8 |
| warm | GET | API | /core/v4/users | 703.4 (626.7–846.8) | 274.6 (177.0–554.0) | 8 |
| warm | GET | API | /drive/v2/shares/my-files | 703.9 (627.7–846.8) | 196.8 (157.0–334.0) | 8 |
| warm | GET | API | /drive/shares/:id | 902.0 (785.7–1182.8) | 204.0 (170.0–273.0) | 8 |
| warm | POST | API | /drive/v2/volumes/:id/links | 1026.5 (865.7–1447.8) | 196.5 (161.0–273.0) | 8 |
| checkName | POST | API | /drive/v2/volumes/:id/links | 1.7 (1.4–1.9) | 174.2 (160.0–189.0) | 8 |
| checkName | POST | API | /drive/v2/volumes/:id/links/:id/:id | 2.5 (1.9–2.9) | 167.8 (146.0–182.0) | 8 |
| upload | GET | storage | / | 5.3 (4.8–5.8) | 567.9 (513.0–761.0) | 7 |
| upload | POST | API | /drive/v2/volumes/:id/files | 32.5 (31.8–33.2) | 199.1 (183.0–225.0) | 8 |
| upload | GET | API | /drive/v2/volumes/:id/links/:id/revisions/:id/verification | 233.1 (216.5–259.4) | 155.2 (144.0–165.0) | 8 |
| upload | POST | API | /drive/blocks | 443.4 (418.8–474.4) | 205.0 (173.0–266.0) | 8 |
| upload | POST | storage | /storage/blocks | 651.0 (594.8–729.0) | 1231.1 (1095.0–1466.0) | 8 |
| upload | GET | API | /core/v4/auth/modulus | 771.4 (713.8–849.0) | 148.4 (136.0–160.0) | 8 |
| upload | PUT | API | /drive/v2/volumes/:id/files/:id/revisions/:id | 1887.8 (1735.7–2117.9) | 208.8 (186.0–225.0) | 8 |
| create | POST | API | /drive/v2/volumes/:id/links | 9.3 (8.3–10.7) | 186.2 (169.0–205.0) | 8 |
| create | POST | API | /drive/volumes/:id/shares | 230.3 (213.7–248.9) | 259.0 (255.0–270.0) | 8 |
| create | POST | API | /drive/shares/:id/urls | 493.8 (481.2–511.9) | 223.2 (199.0–266.0) | 8 |
| create (post-link) | POST | API | /drive/v2/volumes/:id/links | 718.3 (684.2–778.9) | 195.0 (182.0–206.0) | 8 |

#### 3,000,000 bytes

| Stage | Method | Host | Sanitized path | Start offset, ms | Duration, ms | n |
|---|---|---|---|---:|---:|---:|
| warm (chosen) | GET | API | /core/v4/addresses | 156.8 (153.0–161.5) | 469.1 (437.0–503.0) | 8 |
| warm | GET | API | /core/v4/users | 629.1 (593.0–667.5) | 202.8 (176.0–246.0) | 8 |
| warm | GET | API | /drive/v2/shares/my-files | 629.1 (593.0–667.5) | 166.0 (153.0–176.0) | 8 |
| warm | GET | API | /drive/shares/:id | 796.8 (748.0–836.5) | 185.6 (159.0–210.0) | 8 |
| warm | POST | API | /drive/v2/volumes/:id/links | 879.2 (839.6–950.4) | 172.9 (161.0–193.0) | 8 |
| checkName | POST | API | /drive/v2/volumes/:id/links | 1.6 (1.0–2.3) | 174.9 (166.0–179.0) | 8 |
| checkName | POST | API | /drive/v2/volumes/:id/links/:id/:id | 2.4 (2.0–3.3) | 162.2 (145.0–187.0) | 8 |
| upload | GET | storage | / | 19.3 (18.8–20.3) | 563.2 (494.0–774.0) | 8 |
| upload | POST | API | /drive/v2/volumes/:id/files | 46.7 (45.8–48.4) | 209.6 (184.0–251.0) | 8 |
| upload | GET | API | /drive/v2/volumes/:id/links/:id/revisions/:id/verification | 257.5 (233.4–300.3) | 162.8 (144.0–182.0) | 8 |
| upload | POST | API | /drive/blocks | 528.8 (498.2–573.3) | 193.1 (171.0–262.0) | 8 |
| upload | POST | storage | /storage/blocks | 727.4 (675.2–771.0) | 2246.0 (1862.0–2887.0) | 8 |
| upload | GET | API | /core/v4/auth/modulus | 846.0 (792.2–889.0) | 150.5 (138.0–167.0) | 8 |
| upload | PUT | API | /drive/v2/volumes/:id/files/:id/revisions/:id | 2979.4 (2610.6–3610.9) | 231.8 (185.0–274.0) | 8 |
| create | POST | API | /drive/v2/volumes/:id/links | 9.3 (8.6–10.7) | 186.1 (169.0–204.0) | 8 |
| create | POST | API | /drive/volumes/:id/shares | 230.8 (214.2–248.0) | 258.0 (254.0–265.0) | 8 |
| create | POST | API | /drive/shares/:id/urls | 492.3 (473.1–509.0) | 218.1 (186.0–273.0) | 8 |
| create (post-link) | POST | API | /drive/v2/volumes/:id/links | 711.7 (688.6–747.2) | 185.8 (171.0–202.0) | 8 |

360 KB and 3 MB follow the block path (draft → verification → block reservation → storage upload → commit); storage is the largest term (1231 and 2246 ms respectively). The traced HTTP method of the actual storage upload is POST (not PUT). GET / to storage is speculative host warming, with no account data; on 360 KB sample 0 no previous storage host was known (thus n=7). The modulus GET overlaps body transfer. Small-file single request was 601 ms on average; modulus preparation overlapped it.

### A3. Immediately after upload

From receipt of the upload's final answer in the driver to dispatch of the share's first batched ownership read: **9.2 ms (8.2–10.7), n=24**. All 24 creates succeeded; zero had an extra ownership read/retry before or after link creation (inferred from the request count and the runtime's retry behavior, not by reading response bodies). Per-request mean pre-link ownership read was 185–186 ms, post-link ownership read 186–199 ms across payloads. Millisecond trace timestamps can round across adjacent RPC boundaries: one apparent third read was the initial revoke read, whose completion was after create returned; the parser excludes it from create.

### A4. Bytecode feasibility

Attempted the same pinned Bun 1.4.5 compile with --bytecode in scratch. It failed on the existing runtime's top-level await and for await ("await can only be used inside an async function"). No bytecode executable or equivalent workload timing resulted; no estimate is reported as benchmark. The unmodified compiled startup itself is 93.4 ms including exit, leaving under 100 ms on that isolated metric.

## B. App-level resident timing

Timed operations: 04:24:02.603 to 04:30:28.789 UTC; all link revocations and cleanup finished by 04:33:00 UTC.

Method: real packaged resident on d69 Plasma Wayland, with new private XDG config/data/state directories and the native session socket. Explicitly routed each capture action and file captureDefaults to the isolated lab Proton profile, publicationMode share; disabled notifications and local archive. The desktop action used delaySeconds=3. A dedicated fullscreen one-monitor Qt pattern was active immediately before each capture (no other desktop content intentionally captured); captures were 10,793-byte PNGs. The 64 KiB file was a valid synthetic PNG, padded via an ancillary chunk, so the text-check-on case actually exercised recognition, not just the setting. Other files were random synthetic payloads. Each cycle ran the seven cells in order; the second file was invoked 10 s after the preceding completion observation, without changing settings in that interval. Eight cycles, 56/56 operations completed with a share link, and 56 separate successful revocations after timings.

Socket preflight: resolved resident session, Secret Service D-Bus and Wayland socket paths were 33, 18 and 24 UTF-8 bytes, respectively (limit 107). The extracted package's temporary desktop entry named its exact executable; it was removed after the run. The resident was allowed 7 s after capabilities before setting up the private profile. Sensitive text check off/on was alternated using the enabled field and the email category; all on cases had an actual check start/end log.

Tracing: strace -f -ttt -T -yy -s 0 of read/write, fsync/fdatasync, pipe2, clone/clone3 and execve. Bytes were elided; process and pipe identities, counts and times only. Helper start is execve, request dispatch a resident pipe write, answer the last positive resident pipe read for that request (progress reads excluded); 56/56 validated pipe pairs, identified by four resident writes and the corresponding response pipe (including the 24-byte warm answer). A warm answer may arrive before the resident reads it: especially the 3 s capture lead, so warm write→read is the resident's **observed** wait/hold interval, not helper wire latency. The latter is measured in A. Invoke and durable-link observation times are wall clock, polling operation.inspect every 40 ms plus CLI call time; the observed link is an upper bound, since OperationService saves the History checkpoint before exposing it. Strace/CLI overhead is included, not subtracted. Exact per-run events are retained in app-timelines.jsonl.

Staging boundary: the production log Artifacts acquired is timestamped after the staged artifact was persisted, before name selection. The literal enqueue() boundary is not logged, and phase polling may miss it or see a later queue phase; do not treat a poll as exact enqueue. The stage→name gap below is the requested post-acquisition boundary, not a claimed literal enqueue timestamp. The early warm write is separately timestamped and can precede staging. For text check on, warm starts as enqueue() re-admits the checked source, still before staging.

### B1. End-to-end and spawn

| Cell | n | Bytes | 1-min load | Invoke→staged (log) | Invoke→helper exec | Invoke→durable link observed |
|---|---:|---:|---:|---:|---:|---:|
| file64-off | 8 | 65536.0 (65536.0–65536.0) | 0.8 (0.1–1.3) | 210.3 (132.4–241.9) | 85.9 (28.5–103.2) | 3347.2 (3149.0–3831.0) |
| file64-after10s | 8 | 65536.0 (65536.0–65536.0) | 0.7 (0.2–1.1) | 135.7 (124.4–158.1) | 28.9 (28.0–30.5) | 3516.9 (3123.9–4490.2) |
| file360-off | 8 | 360000.0 (360000.0–360000.0) | 0.7 (0.2–1.1) | 142.0 (110.2–179.4) | 40.4 (31.9–51.2) | 4803.1 (4558.6–5192.6) |
| file3m-off | 8 | 3000000.0 (3000000.0–3000000.0) | 0.7 (0.3–1.1) | 171.9 (150.5–192.2) | 36.2 (31.6–46.2) | 9506.1 (5490.2–13805.4) |
| desktop-off | 8 | 10793.0 (10793.0–10793.0) | 0.8 (0.4–1.0) | 3675.5 (3643.6–3703.8) | 32.6 (27.9–42.4) | 5544.5 (5400.5–5876.0) |
| file64-on | 8 | 65536.0 (65536.0–65536.0) | 0.8 (0.5–1.2) | 718.3 (680.6–737.9) | 671.0 (640.6–689.9) | 3791.4 (3681.7–3912.5) |
| desktop-on | 8 | 10793.0 (10793.0–10793.0) | 0.9 (0.6–1.2) | 4444.2 (4377.6–4542.4) | 4236.5 (4174.7–4312.8) | 7479.0 (7124.3–8554.3) |

Direct P1 check timing, all n=8:

| Cell | Text check wall duration, ms | Check-end log → helper exec, ms |
|---|---:|---:|
| 64 KiB PNG, check on | 553.6 (528.0–567.0) | 2.5 (1.6–6.1) |
| Desktop, check on | 796.1 (766.0–883.0) | 2.6 (1.8–5.8) |

There were 56 distinct helper PIDs for 56 publishes; all eight 10-second follow-ups spawned a fresh helper. In both check-on cells, the helper exec followed the check-end event by only a few milliseconds, directly confirming P1's deferral. In both check-off cells it occurred close to invoke.

### B2. Timeline of each RPC

Each offset is from invocation; times in milliseconds, mean (min–max), n=8 per cell.

| Cell | RPC | Request written | Answer read | Write→read |
|---|---|---:|---:|---:|
| file64-off | warm | 86.3 (28.9–103.6) | 1313.8 (1226.3–1470.1) | 1227.5 (1122.7–1376.6) |
| file64-off | checkName | 1314.1 (1226.6–1470.3) | 1521.2 (1425.1–1683.8) | 207.1 (196.4–226.4) |
| file64-off | upload | 1552.8 (1459.7–1711.0) | 2207.7 (2045.4–2710.0) | 654.9 (585.7–999.0) |
| file64-off | share | 2257.3 (2095.1–2751.6) | 3275.2 (3055.1–3788.5) | 1017.9 (960.0–1090.0) |
| file64-after10s | warm | 29.3 (28.4–30.9) | 1394.6 (1212.6–1801.4) | 1365.4 (1183.6–1771.8) |
| file64-after10s | checkName | 1394.9 (1212.8–1801.6) | 1616.1 (1422.0–2017.4) | 221.3 (197.4–291.5) |
| file64-after10s | upload | 1647.8 (1451.2–2050.5) | 2340.0 (2055.1–2825.8) | 692.2 (592.9–1044.7) |
| file64-after10s | share | 2392.9 (2110.4–2877.8) | 3451.8 (3086.4–4389.6) | 1058.8 (952.9–1511.7) |
| file360-off | warm | 41.1 (32.4–52.1) | 1306.9 (1209.1–1745.7) | 1265.9 (1176.8–1694.5) |
| file360-off | checkName | 1307.2 (1209.4–1746.0) | 1527.3 (1412.4–1949.0) | 220.1 (192.1–291.2) |
| file360-off | upload | 1558.6 (1458.2–1977.7) | 3719.8 (3497.4–4087.1) | 2161.3 (2025.6–2383.8) |
| file360-off | share | 3772.6 (3554.6–4137.7) | 4744.7 (4512.4–5178.1) | 972.1 (930.6–1040.4) |
| file3m-off | warm | 36.7 (32.1–46.7) | 1231.4 (1176.3–1292.6) | 1194.6 (1144.2–1245.9) |
| file3m-off | checkName | 1231.6 (1176.5–1292.9) | 1437.7 (1357.0–1501.7) | 206.1 (180.5–220.5) |
| file3m-off | upload | 1467.7 (1386.4–1529.7) | 8247.4 (4438.0–12132.8) | 6779.7 (2940.6–10702.6) |
| file3m-off | share | 8313.6 (4490.5–12200.7) | 9450.1 (5459.0–13737.8) | 1136.5 (937.0–1662.3) |
| desktop-off | warm | 33.1 (28.4–42.8) | 3696.1 (3666.8–3720.8) | 3663.0 (3637.7–3690.0) |
| desktop-off | checkName | 3696.4 (3667.1–3721.0) | 3924.6 (3858.4–4092.0) | 228.2 (191.4–387.1) |
| desktop-off | upload | 3954.7 (3882.9–4123.4) | 4447.6 (4346.1–4765.6) | 492.8 (451.1–642.2) |
| desktop-off | share | 4498.0 (4406.6–4815.1) | 5480.2 (5359.1–5803.3) | 982.2 (917.3–1037.8) |
| file64-on | warm | 671.4 (641.0–690.3) | 1798.6 (1746.4–1825.9) | 1127.1 (1069.4–1160.4) |
| file64-on | checkName | 1798.9 (1746.8–1826.1) | 2001.1 (1938.8–2027.8) | 202.2 (189.6–219.0) |
| file64-on | upload | 2031.1 (1974.4–2065.4) | 2692.3 (2576.7–2809.7) | 661.2 (578.3–775.7) |
| file64-on | share | 2746.7 (2629.0–2860.9) | 3728.9 (3636.5–3819.3) | 982.1 (952.1–1026.0) |
| desktop-on | warm | 4236.9 (4175.1–4313.2) | 5520.8 (5285.6–5969.4) | 1283.9 (1110.6–1662.7) |
| desktop-on | checkName | 5521.1 (5285.9–5969.6) | 5747.9 (5490.3–6236.8) | 226.9 (202.6–273.5) |
| desktop-on | upload | 5779.3 (5522.8–6265.1) | 6320.3 (5984.2–6905.7) | 541.0 (458.6–709.4) |
| desktop-on | share | 6370.5 (6037.5–6957.3) | 7419.5 (7070.2–8501.6) | 1049.0 (912.2–1544.3) |

### B3. Gaps and resident durability writes

All durations in ms, mean (min–max). The sync counts and cumulative syscall time include **all resident threads**, not helper/UI child processes. History-specific figures are the database and rollback journal plus associated data-directory syncs; they are a subset of the all-resident numbers (do not add the two). Commit count is successful database-file syncs. Counts are means and can be fractional across eight samples. Staged→name overlaps the warm interval on cold files; do not add overlapping gaps. Post-share time includes the polling upper bound and may include the final operation checkpoint. All listed gaps have n=8.

| Cell | Gap | Wall ms | All sync count | All sync ms | History sync count | History sync ms | History commits |
|---|---|---:|---:|---:|---:|---:|---:|
| file64-off | invoke-warm | 86.3 (28.9–103.6) | 15.9 (1.0–18.0) | 31.9 (0.0–41.8) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file64-off | staged-check | 1103.8 (993.5–1266.6) | 8.0 (8.0–8.0) | 15.7 (13.4–18.8) | 8.0 (8.0–8.0) | 15.7 (13.4–18.8) | 2.0 (2.0–2.0) |
| file64-off | warm-check | 0.3 (0.2–0.4) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file64-off | check-upload | 31.5 (27.2–36.7) | 12.0 (12.0–12.0) | 19.1 (15.7–23.3) | 12.0 (12.0–12.0) | 19.1 (15.7–23.3) | 3.0 (3.0–3.0) |
| file64-off | upload-share | 49.6 (41.6–55.8) | 16.0 (16.0–16.0) | 22.4 (18.3–26.7) | 16.0 (16.0–16.0) | 22.4 (18.3–26.7) | 4.0 (4.0–4.0) |
| file64-off | share-link-observed | 72.0 (38.1–93.9) | 17.4 (12.0–20.0) | 27.8 (15.6–34.3) | 17.2 (12.0–20.0) | 27.6 (15.6–34.3) | 4.2 (3.0–5.0) |
| file64-after10s | invoke-warm | 29.3 (28.4–30.9) | 1.0 (1.0–1.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file64-after10s | staged-check | 1259.2 (1072.3–1671.0) | 8.0 (8.0–8.0) | 17.0 (11.7–22.0) | 8.0 (8.0–8.0) | 17.0 (11.7–22.0) | 2.0 (2.0–2.0) |
| file64-after10s | warm-check | 0.2 (0.2–0.3) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file64-after10s | check-upload | 31.7 (26.3–37.8) | 12.0 (12.0–12.0) | 17.5 (13.4–24.7) | 12.0 (12.0–12.0) | 17.5 (13.4–24.7) | 3.0 (3.0–3.0) |
| file64-after10s | upload-share | 52.9 (47.0–60.2) | 16.0 (16.0–16.0) | 25.0 (20.1–29.6) | 16.0 (16.0–16.0) | 25.0 (20.1–29.6) | 4.0 (4.0–4.0) |
| file64-after10s | share-link-observed | 65.2 (37.5–100.6) | 15.6 (12.0–20.0) | 25.0 (16.2–35.6) | 15.6 (12.0–20.0) | 25.0 (16.2–35.6) | 3.9 (3.0–5.0) |
| file360-off | invoke-warm | 41.1 (32.4–52.1) | 3.6 (1.0–7.0) | 4.5 (0.0–9.1) | 2.6 (0.0–6.0) | 4.5 (0.0–9.1) | 0.9 (0.0–2.0) |
| file360-off | staged-check | 1165.1 (1071.9–1589.6) | 8.0 (8.0–8.0) | 13.4 (10.5–17.7) | 8.0 (8.0–8.0) | 13.4 (10.5–17.7) | 2.0 (2.0–2.0) |
| file360-off | warm-check | 0.3 (0.2–0.3) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file360-off | check-upload | 31.3 (23.8–45.8) | 12.0 (12.0–12.0) | 19.0 (11.7–33.8) | 12.0 (12.0–12.0) | 19.0 (11.7–33.8) | 3.0 (3.0–3.0) |
| file360-off | upload-share | 52.8 (42.4–70.5) | 16.0 (16.0–16.0) | 23.5 (20.2–27.1) | 16.0 (16.0–16.0) | 23.5 (20.2–27.1) | 4.0 (4.0–4.0) |
| file360-off | share-link-observed | 58.4 (14.5–97.5) | 15.0 (5.0–20.0) | 25.3 (7.6–37.0) | 15.0 (5.0–20.0) | 25.3 (7.6–37.0) | 3.6 (1.0–5.0) |
| file3m-off | invoke-warm | 36.7 (32.1–46.7) | 2.0 (1.0–7.0) | 1.1 (0.0–6.9) | 1.0 (0.0–6.0) | 1.1 (0.0–6.9) | 0.4 (0.0–2.0) |
| file3m-off | staged-check | 1059.7 (992.3–1142.4) | 8.0 (8.0–8.0) | 14.6 (8.6–27.2) | 8.0 (8.0–8.0) | 14.6 (8.6–27.2) | 2.0 (2.0–2.0) |
| file3m-off | warm-check | 0.3 (0.2–0.3) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file3m-off | check-upload | 30.0 (25.3–35.4) | 12.0 (12.0–12.0) | 16.9 (13.1–20.4) | 12.0 (12.0–12.0) | 16.9 (13.1–20.4) | 3.0 (3.0–3.0) |
| file3m-off | upload-share | 66.2 (48.4–83.5) | 16.0 (16.0–16.0) | 24.6 (18.2–30.0) | 16.0 (16.0–16.0) | 24.6 (18.2–30.0) | 4.0 (4.0–4.0) |
| file3m-off | share-link-observed | 56.0 (15.7–85.0) | 14.8 (5.0–20.0) | 25.4 (10.1–40.3) | 14.8 (5.0–20.0) | 25.4 (10.1–40.3) | 3.4 (1.0–5.0) |
| desktop-off | invoke-warm | 33.1 (28.4–42.8) | 1.9 (1.0–8.0) | 1.5 (0.0–11.6) | 0.9 (0.0–7.0) | 1.4 (0.0–11.6) | 0.2 (0.0–2.0) |
| desktop-off | staged-check | 20.8 (17.3–26.4) | 8.0 (8.0–8.0) | 12.8 (9.4–16.5) | 8.0 (8.0–8.0) | 12.8 (9.4–16.5) | 2.0 (2.0–2.0) |
| desktop-off | warm-check | 0.2 (0.2–0.3) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| desktop-off | check-upload | 30.2 (24.4–34.0) | 12.0 (12.0–12.0) | 17.3 (13.3–21.5) | 12.0 (12.0–12.0) | 17.3 (13.3–21.5) | 3.0 (3.0–3.0) |
| desktop-off | upload-share | 50.4 (46.1–60.5) | 16.0 (16.0–16.0) | 24.2 (19.5–32.2) | 16.0 (16.0–16.0) | 24.2 (19.5–32.2) | 4.0 (4.0–4.0) |
| desktop-off | share-link-observed | 64.3 (15.1–90.3) | 16.4 (5.0–20.0) | 28.5 (9.6–36.6) | 16.4 (5.0–20.0) | 28.5 (9.6–36.6) | 3.9 (1.0–5.0) |
| file64-on | invoke-warm | 671.4 (641.0–690.3) | 22.0 (22.0–22.0) | 44.9 (35.9–59.8) | 4.0 (4.0–4.0) | 6.1 (3.5–11.4) | 1.0 (1.0–1.0) |
| file64-on | staged-check | 1080.6 (1023.0–1121.0) | 8.0 (8.0–8.0) | 12.0 (8.7–15.6) | 8.0 (8.0–8.0) | 12.0 (8.7–15.6) | 2.0 (2.0–2.0) |
| file64-on | warm-check | 0.3 (0.2–0.4) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| file64-on | check-upload | 30.0 (23.6–38.4) | 12.0 (12.0–12.0) | 17.0 (12.5–24.6) | 12.0 (12.0–12.0) | 17.0 (12.5–24.6) | 3.0 (3.0–3.0) |
| file64-on | upload-share | 54.4 (51.1–57.7) | 16.0 (16.0–16.0) | 26.4 (21.0–30.7) | 16.0 (16.0–16.0) | 26.4 (21.0–30.7) | 4.0 (4.0–4.0) |
| file64-on | share-link-observed | 62.5 (24.8–103.5) | 16.0 (9.0–20.0) | 24.7 (13.3–31.9) | 16.0 (9.0–20.0) | 24.7 (13.3–31.9) | 3.9 (2.0–5.0) |
| desktop-on | invoke-warm | 4236.9 (4175.1–4313.2) | 10.2 (9.0–15.0) | 12.5 (7.9–23.5) | 9.2 (8.0–14.0) | 12.5 (7.9–23.5) | 2.4 (2.0–4.0) |
| desktop-on | staged-check | 1076.9 (904.0–1462.2) | 8.0 (8.0–8.0) | 13.4 (10.3–18.6) | 8.0 (8.0–8.0) | 13.4 (10.3–18.6) | 2.0 (2.0–2.0) |
| desktop-on | warm-check | 0.3 (0.2–0.4) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) |
| desktop-on | check-upload | 31.4 (28.0–37.0) | 12.0 (12.0–12.0) | 18.0 (15.2–22.8) | 12.0 (12.0–12.0) | 18.0 (15.2–22.8) | 3.0 (3.0–3.0) |
| desktop-on | upload-share | 50.3 (42.0–65.7) | 16.0 (16.0–16.0) | 24.9 (17.2–38.2) | 16.0 (16.0–16.0) | 24.9 (17.2–38.2) | 4.0 (4.0–4.0) |
| desktop-on | share-link-observed | 59.5 (29.9–86.8) | 15.4 (8.0–20.0) | 26.4 (14.5–37.3) | 15.4 (8.0–20.0) | 26.4 (14.5–37.3) | 3.8 (2.0–5.0) |

Total resident sync cost from invoke to link observation, all eight per cell:

| Cell | All calls | All sync ms | History sync ms | History commits |
|---|---:|---:|---:|---:|
| file64-off | 84.2 (69.0–89.0) | 145.5 (118.5–162.7) | 105.1 (90.6–118.7) | 16.2 (15.0–17.0) |
| file64-after10s | 67.6 (64.0–72.0) | 112.4 (95.0–130.7) | 104.9 (88.9–118.5) | 15.9 (15.0–17.0) |
| file360-off | 72.0 (63.0–77.0) | 117.4 (98.5–135.2) | 111.1 (89.5–130.2) | 17.4 (15.0–19.0) |
| file3m-off | 70.4 (65.0–77.0) | 121.2 (86.8–138.0) | 109.4 (75.8–127.1) | 16.8 (16.0–19.0) |
| desktop-off | 75.1 (69.0–79.0) | 121.5 (112.5–139.6) | 113.1 (101.8–132.9) | 17.6 (16.0–19.0) |
| file64-on | 86.4 (81.0–89.0) | 146.2 (132.9–169.0) | 100.7 (85.5–111.7) | 16.2 (15.0–17.0) |
| desktop-on | 74.1 (72.0–76.0) | 119.2 (100.8–147.8) | 112.1 (91.0–141.7) | 17.5 (17.0–18.0) |

**History single-commit durability sync cost (ext4):** 6.4 ms (1.7–21.8), n=940. This sums actual journal, directory and database fsync/fdatasync durations per completed commit on its own thread, not SQL statement/connection/transaction wall time. Journal syncs grouped through the database sync. The design’s initial roughly eleven checkpoints was a conservative count: the resident measures around 16–18 total commits from invoke to link observation, including acquisition and final checkpoints. Code inspection shows OperationService::run already keeps a HistoryStore connection across its save/saveItem calls, although the share mutation checkpoint opens a separate connection; connection-reuse benefit must not be inferred from the fsync count.

The large app 3 MB cell had several slow uploads; the increased time is in the upload RPC, not History. Keep the full range (rather than discarding it or claiming a storage-server cause); A and B were consecutive blocks, not a same-minute traced-vs-untraced A/B control. The timing run does not isolate what caused the larger network/transfer path variation.
## C. Idle packaged helper footprint

One compiled --session process, warm answer then idle, then one 3 MB upload and share. Read /proc/PID/smaps_rollup, units KiB (kernel kB); no strace/preloader in this run. 04:22:12.794–04:23:49.962 UTC; load at start 0.127 / 0.132 / 0.083. The warm RPC was 1816 ms. Every action succeeded, including revocation after the last memory sample.

| When | RSS KiB | PSS KiB | RSS MiB | PSS MiB |
|---|---:|---:|---:|---:|
| 5 s after warm | 81,068 | 74,349 | 79.2 | 72.6 |
| 30 s after warm | 78,220 | 71,501 | 76.4 | 69.8 |
| 90 s after warm | 78,216 | 71,497 | 76.4 | 69.8 |
| After 3 MB upload + share | 122,896 | 116,177 | 120.0 | 113.5 |

This single helper sample is the requested idle footprint, not a repeated memory benchmark. The 90 s sample precedes the upload. The post-upload sample is immediate; it does not establish the steady-state RSS after an upload.

## D. Filesystem facts

d69's scratch resident data directory is on ext4. A default rollback-journal SQLite commit has journal and database durability barriers; the actual cost from the resident trace is in B, below the per-gap table.

Aurora comparison: 20 single-row INSERT + COMMIT iterations, Python standard-library SQLite (the same SQLite semantics; no app), default journal mode DELETE, explicitly synchronous=FULL, private temporary directory underneath the real home path /var/home/patrick. At 04:23 UTC, 1.619 ms mean (1.451–1.935 ms), n=20; host load 9.70 / 7.39 / 3.45. A preliminary loop under the real ~/work path gave 1.638 (1.446–1.951) ms, load 12.21 / 6.49 / 2.63. Both findmnt checks identified **ext4**, including the real home itself, not btrfs as hypothesized in DESIGN. These are simple SQLite commit wall times, not full app operation checkpoints; they cannot establish a btrfs cost.

## What the numbers say about P1, P2, P3, H1, H2, H3, H4

These are **measured opportunities (gross bounds)**, not measured speed-ups of proposed implementations. No variant code was installed or tested.

- **P1 — highest value for capture with text checking.** Desktop check-off spawned at 32.6 ms after invoke versus 4236.5 ms check-on. The checked capture's cold warm RPC was 1283.9 ms (1110.6–1662.7), while the 3 s countdown plus capture/OCR provides ample lead. Check-on took 7.479 s versus 5.545 s off including the same 3 s countdown; the 1.935 s observed difference includes the actual OCR cost (796 ms) and backend variability, not just the deferral. The helper starts 2.6 ms after the check-end log. A 64 KiB PNG with text check on spawned at 671.0 ms, versus 85.9 ms off, a measured 585 ms lost overlap; OCR took 554 ms. The gross file opportunity is roughly the measured 0.55–0.59 s of overlapping work, not the entire cold warm time, as there is no selection countdown. The observed on/off total difference was 444 ms.
- **P2 — significant cold cost for repetitions, significant memory trade.** Eight of eight 10-second follow-up files spawned new helpers and their warm write→read averaged 1365.4 ms, range 1183.6–1771.8. That is the gross cold opportunity; a retained helper's health-check warm RPC would still cost something and is not measured here. The warm-idle process measured 69.8 MiB PSS at 90 s after warm (76.4 MiB RSS), with 113.5 MiB PSS after 3 MB + link immediately. The existing idle gate must distinguish resident from kept-helper resources; post-upload 90 s memory was not measured. P2 is an explicit resource/latency policy decision rather than free acceleration.
- **P3 — modest on d69.** Actual ext4 commit durability calls average 6.4 ms (940 groups); total history sync is about 101–113 ms per invoke-to-link across cells. Check→upload (three commits) wall ~30–32 ms, History sync ~17–19 ms; upload→share (four commits) wall ~50–66 ms, sync ~22–26 ms. Staged→name has two commits (12–17 ms sync); on cold files most of that wall gap is waiting for warm, not disk. Reducing adjacent saves can recover only a subset of those costs while preserving mutation ordering. The simple Aurora loop was ~1.62 ms per commit on ext4, not btrfs. No evidence yet of tens of milliseconds per commit on btrfs. Don't prioritize durability-format changes on these measurements.
- **H1 — small overlap opportunity.** Upload-answer→share-request gap is 49.6–66.2 ms mean by app cell (the 64 KiB off cell 49.6 ms, 41.6–55.8), compared with 185–186 ms for the pre-link ownership read itself. In A, immediate share-read dispatch was 9.2 ms (8.2–10.7) after receipt, with no early ownership retry in 24/24 runs. Starting the read earlier could hide at most the measured app gap (roughly 0.05–0.07 s); this is not a whole RTT saved. A rare early read remains possible; the small sample cannot prove absence.
- **H2 — about one API request.** Post-link ownership read means 199.1 ms (64 KiB), 195.0 ms (360 KB), 185.8 ms (3 MB), with the link request itself about 218–228 ms. This is the gross plausible overlap; the changed ownership freshness window would be a semantic decision. No correctness change was measured or authorized.
- **H3 — bounded preconnection opportunity.** First dispatch at 155.0 ms from source spawn, winning connect event another 314.5 ms later, chosen response at 669.6 ms, warm at 1180.4 ms. Opening connections earlier may overlap part of that connect time with module/account setup, but even the source spawn→dispatch interval is only 155 ms; beginning after module initialization provides less lead. The measured 314.5 ms is not all removable; the 250 ms saving hypothesized in the design is not demonstrated on this trace. The 93.4 ms compiled version invocation is a separate isolated metric, not a measured account-setup duration.
- **H4 — unsupported compile variant at current pin.** Compiled startup 93.4 ms total wall including exit (20 samples), and Bun's bytecode compile fails on the top-level await runtime. No bytecode timing was possible. Do not rank a hypothetical saving as evidence; the isolated version startup itself cannot yield a 100 ms reduction.

**Suggested order solely from baseline:** P1 first for text-checked captures; P2 only with deliberate memory/idle policy; P3 limited safe merges where worthwhile. H1's opportunity is tens of milliseconds, H2 is ~0.19 s with the explicit freshness trade, H3 is bounded by the observed dispatch lead, H4 did not build. Network transfer variance in the 3 MB resident cell dominates any of these small changes.

## Evidence, failures, and cleanup

- Historical trace harness was absent. Recreated a metadata-only source trace and source provisioning in scratch; independently reproduced the exact packaged helper hash.
- Standalone bytecode build failed, preserved diagnostic in bytecode-build.log. No substitute runtime or compile variant was used. No failed real publishes: A 24/24, C 1/1, B 56/56; 81/81 new test links revoked. The isolated synthetic uploaded files remain private in the lab destination by design; put.gd cannot safely delete them.
- Actual D-Bus socket resolved to 18 bytes, no put.gd session socket in the helper-only runs. Its numeric byte-length check was recorded after the first helper run had started (preflight omission); the resident's three resolved socket lengths were checked before launch. No socket failure occurred. No literal enqueue log; staging timestamp is the measured alternate boundary as described in B.
- Sanitization: strace never recorded payload bytes (-s 0); 4,775 private local-path occurrences were replaced with a placeholder, leaving SQLite and pipe targets needed for analysis. Re-running the parser on the sanitized trace yielded byte-identical aggregate output. The retained 32 trace/data files were scanned without printing matches: URL, email-like, nonempty read/write payload-string, and secret-label patterns each matched zero. All 2,019 structured HTTP trace records passed the strict field/path-segment allowlist. The required project-doc read included the documented lab account identity in tool output; it was not copied into test traces or this report.
- Raw data and reproduction scripts remain in the private d69 scratch directory /home/patrick/work/tmp/pbs.AEDdDe (~40 MiB). Key files: identity.txt, helper-summary.jsonl, source-*.jsonl, helper-aggregate.txt, trace.ts, app.strace (sanitized metadata), app-summary.jsonl, app-timelines.jsonl, app-aggregate.txt, helper.py, app.py, and the summary parsers. Source provisioning, extracted package, downloaded package, private app profile/History, payloads, helper scratch identity directory and local artifact download were deleted after revocations. No resident, helper, test pattern, strace or other owned job remains running. The lab desktop entry was removed; the pre-existing desktop state was preserved.
- All three d69 leases released with verified-clean at 04:33:57–04:33:58 UTC. Receipts on d69 under ~/putgd-lab/locks/history: 2026-12-08T04-33-57Z-release.json, 2026-12-08T04-33-58Z-proton-release.json, 2026-12-08T04-33-58Z-quiet-release.json. No locks were taken on Aurora (file-only SQLite scratch tests removed themselves).
- Worktree was clean when archived at the exact nightly commit. Another worker's implementation edits appeared during the measurement; no code was edited, committed, or pushed by this tester.
