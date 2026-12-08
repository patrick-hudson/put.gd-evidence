# Proton uploads at realistic image sizes

Measured on d69 (Debian 13, native Plasma Wayland, four CPUs), 2026-12-08 UTC. This extends `final-benchmark.md`; it is a live performance benchmark, not release acceptance.

| Variant | Source | Bundled helper SHA-256 |
|---|---|---|
| BASE | `9a327ea79cf96de2b57d3a24e5b38a71c4033e78` | `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b` |
| CPP | `6b4affa25dcdc89d0f0adfc0f51e5dcc86255a95` | `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b` |
| ALL | CPP application tree; runtime.ts, account.ts, crypto-cache.ts, their existing tests and notices/SOURCES.json from `054d7fcf3ccd5f23c04ff96ff54d528f4fac88c5` | `f785a6e6787bc99f004464381da4d7c70a4b48f4d33dd43551a5e79a3130a757` |

One scratch source/build tree, `/home/patrick/work/tmp/pr.EZhJjz/src`, exact commit archives and bounded overlays. Dev preset, Ninja, `PUTGD_BUNDLE_PROTON=ON`, same seven product targets and three stripped runnable prefixes as the earlier run. AWS SDK 1.11.945 official source commit `30dc60e774b7d24512a6231b31252a347df87656` and SDK/license links from `/home/patrick/work/sdk-1.11.945b`; pinned Proton SDK/crypto source reused read-only from the earlier provisioning. No repository edits, commits, pushes or GitHub activity.

Eight rounds alternate BASE, CPP, ALL. Each variant has a fresh resident for three file uploads: 3,000,000 bytes cold, a different 3,000,000-byte file 10 seconds after observed link, then 5,000,000 bytes another 10 seconds later (two blocks above 4 MiB). These are valid PNGs with ancillary padding and unique synthetic names. A second fresh resident captures our fullscreen synthetic noisy image with `delaySeconds:3`. Text check off; isolated lab destination; sharing enabled; notifications and local archive off. Resident readiness uses the earlier seven-second settle plus three seconds after profile configuration.

Timing is invoke through first `operation.inspect` observation of a direct link, polling at 40 ms plus CLI execution time, an upper bound on actual link creation. Every link is revoked after the timed cells within its owning private profile; unknown sharing is inspected by exact History row before profile removal. Traces use `strace -f -ttt -T -yy -s 0`; request ordering, positive pipe writes and final positive reads identify warm, checkName, upload and share. Stage intervals measure resident dispatch to observed answer; warm includes capture overlap when the application defers reading. URLs, account data and payload strings are never printed or retained. Files remain in the isolated lab folder by design.

## Findings and limits

All 96 requested operations ended with a shared link; all 96 links were confirmed revoked. No request failed, no unknown share required reconciliation, and no sample was trimmed or replaced. All 96 timelines have exactly one validated RPC sequence. All 24 captures exceeded 2 MB: 4,665,128–4,708,829 bytes; each actual captured PNG size appears in round order in the bytes column.

The changes do not yield a consistent measured end-to-end improvement at these sizes. Paired median CPP savings were 12.4 ms cold, **−1182.5 ms** for repeated 3 MB, **−1395.0 ms** for repeated 5 MB, and **−5.3 ms** for capture (negative savings means slower). ALL over CPP saved paired medians 52.4, 1249.0, 911.0 and 376.8 ms respectively. These eight-round measurements retain large transfer and share outliers; they do not establish a general throughput effect.

Subtracting the measured upload stage makes repeat savings easier to see: CPP−BASE paired median remainder changes are +311.5 ms cold, −954.1 ms repeated 3 MB, −1165.6 ms repeated 5 MB and +99.1 ms capture. ALL−CPP remainder changes are −230.8, −363.4, −192.0 and −261.5 ms. The remainder includes sharing, capture delay/encoding, local staging and observation overhead; it is not isolated CPU time. A few sharing outliers also affect it: CPP round 6 5 MB has a 13,332.3 ms remainder. Upload dispatch-to-answer spans 2,981.7–31,370.0 ms in the file cells. No upstream cause is inferred from these traces.

Every cold/capture operation started a new helper. BASE started a new helper for every repeat. CPP reused it for all eight 3 MB repeats and seven of eight 5 MB repeats; ALL reused it for all sixteen file repeats. CPP round 4's 3 MB repeat had a 3846.5 ms share answer, followed by normal helper exit before the next invoke; the 5 MB operation therefore started a fresh helper. This agrees with the source's existing >2500 ms slow-answer retirement rule for share/checkName/stat/reconcile, rather than 90-second idle expiry. Each validated publish had exactly one warm RPC. New-exec timings and actual helper PIDs are listed per operation below.

## Execution and cleanup

Preparation began around 16:40 UTC. d69's quiet lease was initially occupied; no lease was held while waiting. The first unpinned SSH attempt was refused before accessing the host; all subsequent access used the documented identity and known-host pin with BatchMode. The build ran 16:42:51–approximately 17:00:55 UTC under nice with four jobs. It used quiet only 16:42:51–16:43:26, then continued without it following the coordinator's updated instruction. Other sessions' build/tests ran during compilation. Both timing blocks began only after guards found no CMake/Ninja/compiler/ctest activity and low one-minute load (0.42 and 0.40 / four CPUs); repeated guards during timing found no competing build/tests.

First timed block held quiet/desktop/Proton 17:02:32/33–17:20:59/17:21:00 UTC. Second held them 17:21:28/29–17:41:15/23 UTC. Each Proton hold was under 45 minutes; heartbeats were recorded at three-minute intervals while the controller remained attached. The second local controller ultimately returned 143 (its last captured heartbeat was around 17:30); its remote runner continued to completion. Exact final-session evidence was inspected: operation linked, revocation confirmed, quit with zero helper PIDs, private live profile absent. The leases were manually released verified-clean immediately on observing completion; no timing was rerun or dropped. All three final statuses were free. No remote job remains pending.

Actual operations ran **17:02:43.966–17:40:49.303 UTC**, first invoke to last link observation. All socket preflights recorded resident/D-Bus/Wayland lengths 33/18/24 UTF-8 bytes, below 107. Forty-eight resident quits recorded zero helper processes and a free account lock. No resident/helper overlap, account-busy error or forced process cleanup occurred. Existing signer agent/cache recorded at lock acquisition were preserved; no unrelated process was stopped. No repository edits or GitHub activity.

Sanitized scripts/traces/evidence remain on d69 at `/home/patrick/work/tmp/pr.EZhJjz` (148 MiB) and locally at the same path. All 48 strace files were checked for URLs, unredacted generated names and nonempty quoted read/write payloads (zero findings); local/remote SHA-256 matches were verified before cleanup. Parsed per-operation absolute RPC timelines are in each session's `timeline.json`; `trace-sha256.json` is the restore/check index. No live profile, raw app log, payload file, account content, share link, build output or runnable prefix remains on d69. Synthetic uploaded files remain in the isolated lab folder as requested.

Cleanup at 17:41:59 UTC verified scratch ownership, realpaths, no executing binary under it, profile absence, 96 good operations and 96 revocations. Removed build outputs first: `src/build`, `BASE`, `CPP`, `ALL`, then `src`, the exact `base.tar`, `cpp.tar`, `all.tar` source exports and generated Python cache, all under that owned scratch root. Shared SDK/source links were removed only with the private tree; their targets were preserved. The full exact-path receipt is `cleanup-receipt.json`.

| d69 free disk | Bytes | GiB |
|---|---:|---:|
| Before build | 24,469,606,400 | 22.79 |
| Immediately before cleanup | 20,835,295,232 | 19.40 |
| After cleanup | 24,466,706,432 | 22.79 |

Cleanup reclaimed 3,631,411,200 available bytes. The shared host's overall disk delta is not solely attributable to this run.

## Measurements

All durations milliseconds. Statistics: mean / median / min / max. Every sample retained, including transfer outliers.

| Cell | Variant | n | Bytes | Invoke → link | Upload | Remainder (link − upload) | Upload share % |
|---|---|---:|---|---|---|---|---|
| file3m-cold | BASE | 8 | 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000 | 6639.8 / 6206.1 / 5675.7 / 8651.8 | 4038.1 / 3486.6 / 3179.3 / 5986.5 | 2601.7 / 2610.1 / 2410.8 / 2821.9 | 60.1 / 57.2 / 54.8 / 69.2 |
| file3m-cold | CPP | 8 | 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000 | 11236.4 / 6329.0 / 5943.9 / 24261.8 | 8243.5 / 3757.5 / 3234.0 / 20524.0 | 2992.9 / 2767.4 / 2495.9 / 3844.9 | 66.0 / 59.4 / 54.0 / 84.6 |
| file3m-cold | ALL | 8 | 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000 | 9419.1 / 6515.1 / 5645.1 / 22843.7 | 6804.2 / 4111.8 / 3381.8 / 19675.4 | 2614.9 / 2452.9 / 2263.3 / 3391.8 | 66.8 / 63.1 / 58.9 / 86.1 |
| file3m-repeat | BASE | 8 | 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000 | 6852.8 / 6370.8 / 5512.9 / 9716.9 | 3803.1 / 3321.1 / 2981.7 / 6910.7 | 3049.7 / 3086.5 / 2510.0 / 3788.1 | 54.6 / 52.3 / 47.5 / 71.1 |
| file3m-repeat | CPP | 8 | 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000 | 8856.6 / 7432.6 / 4574.0 / 19531.7 | 6548.0 / 4024.2 / 3047.9 / 17241.8 | 2308.6 / 2101.0 / 1474.3 / 4421.3 | 69.3 / 69.7 / 40.8 / 88.3 |
| file3m-repeat | ALL | 8 | 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000, 3000000 | 7737.7 / 5815.7 / 4464.1 / 17012.2 | 6083.4 / 4354.9 / 3166.7 / 14121.1 | 1654.3 / 1529.7 / 1297.4 / 2891.1 | 75.8 / 74.4 / 68.3 / 87.2 |
| file5m-repeat | BASE | 8 | 5000000, 5000000, 5000000, 5000000, 5000000, 5000000, 5000000, 5000000 | 9591.1 / 8570.6 / 7025.5 / 15054.3 | 6221.7 / 5175.8 / 3696.5 / 11975.6 | 3369.4 / 3271.8 / 2979.2 / 4463.1 | 62.7 / 61.3 / 45.3 / 79.5 |
| file5m-repeat | CPP | 8 | 5000000, 5000000, 5000000, 5000000, 5000000, 5000000, 5000000, 5000000 | 14223.2 / 9231.1 / 5889.9 / 33521.1 | 10056.0 / 7272.0 / 3863.0 / 31370.0 | 4167.2 / 2097.4 / 1894.4 / 13332.3 | 69.4 / 68.9 / 38.3 / 93.6 |
| file5m-repeat | ALL | 8 | 5000000, 5000000, 5000000, 5000000, 5000000, 5000000, 5000000, 5000000 | 9508.0 / 8433.3 / 5979.1 / 20390.4 | 7575.8 / 6510.1 / 4147.3 / 18266.5 | 1932.2 / 1922.2 / 1831.8 / 2123.9 | 77.0 / 77.1 / 68.7 / 89.6 |
| capture-real | BASE | 8 | 4686483, 4693579, 4673605, 4697702, 4682201, 4692007, 4703549, 4708829 | 10811.0 / 10451.2 / 9402.8 / 12636.5 | 5051.6 / 4720.2 / 3679.2 / 6778.1 | 5759.4 / 5754.5 / 5573.8 / 5893.7 | 46.0 / 45.2 / 38.4 / 54.1 |
| capture-real | CPP | 8 | 4665128, 4679089, 4677619, 4682353, 4705313, 4692296, 4669067, 4693755 | 12671.1 / 10526.5 / 9716.8 / 22154.7 | 6837.9 / 4716.5 / 3843.4 / 16318.1 | 5833.2 / 5859.2 / 5584.3 / 5933.9 | 49.8 / 44.8 / 39.3 / 73.7 |
| capture-real | ALL | 8 | 4699429, 4689332, 4673194, 4666595, 4702760, 4704288, 4697138, 4694008 | 14545.5 / 9835.1 / 9188.6 / 26508.7 | 8948.2 / 4157.3 / 3636.0 / 20908.5 | 5597.3 / 5569.4 / 5525.5 / 5788.0 | 53.6 / 42.3 / 39.3 / 78.9 |

Per-stage dispatch → answer; warm includes capture overlap when resident defers reading.

| Cell | Variant | Stage | n | Duration |
|---|---|---|---:|---|
| file3m-cold | BASE | warm | 8 | 1180.8 / 1156.8 / 1104.1 / 1320.9 |
| file3m-cold | BASE | checkName | 8 | 206.5 / 209.2 / 192.1 / 222.1 |
| file3m-cold | BASE | upload | 8 | 4038.1 / 3486.6 / 3179.3 / 5986.5 |
| file3m-cold | BASE | share | 8 | 1023.0 / 1027.7 / 910.3 / 1152.4 |
| file3m-cold | CPP | warm | 8 | 1387.2 / 1261.1 / 1190.0 / 1815.0 |
| file3m-cold | CPP | checkName | 8 | 204.9 / 202.2 / 194.6 / 223.6 |
| file3m-cold | CPP | upload | 8 | 8243.5 / 3757.5 / 3234.0 / 20524.0 |
| file3m-cold | CPP | share | 8 | 1200.9 / 1016.5 / 913.2 / 1589.1 |
| file3m-cold | ALL | warm | 8 | 1172.9 / 1142.0 / 1037.4 / 1372.8 |
| file3m-cold | ALL | checkName | 8 | 228.9 / 211.1 / 196.8 / 311.5 |
| file3m-cold | ALL | upload | 8 | 6804.2 / 4111.8 / 3381.8 / 19675.4 |
| file3m-cold | ALL | share | 8 | 1002.0 / 806.3 / 782.1 / 1595.3 |
| file3m-repeat | BASE | warm | 8 | 1534.5 / 1688.7 / 1110.9 / 1840.3 |
| file3m-repeat | BASE | checkName | 8 | 245.3 / 219.3 / 199.1 / 374.9 |
| file3m-repeat | BASE | upload | 8 | 3803.1 / 3321.1 / 2981.7 / 6910.7 |
| file3m-repeat | BASE | share | 8 | 1076.7 / 990.3 / 951.1 / 1591.0 |
| file3m-repeat | CPP | warm | 8 | 209.7 / 210.6 / 188.7 / 236.2 |
| file3m-repeat | CPP | checkName | 8 | 262.9 / 211.6 / 186.9 / 392.4 |
| file3m-repeat | CPP | upload | 8 | 6548.0 / 4024.2 / 3047.9 / 17241.8 |
| file3m-repeat | CPP | share | 8 | 1671.4 / 1367.3 / 904.9 / 3846.5 |
| file3m-repeat | ALL | warm | 8 | 212.1 / 203.6 / 193.2 / 263.7 |
| file3m-repeat | ALL | checkName | 8 | 293.9 / 280.4 / 191.7 / 417.5 |
| file3m-repeat | ALL | upload | 8 | 6083.4 / 4354.9 / 3166.7 / 14121.1 |
| file3m-repeat | ALL | share | 8 | 945.8 / 806.8 / 740.0 / 2066.3 |
| file5m-repeat | BASE | warm | 8 | 1263.7 / 1282.5 / 1119.5 / 1349.0 |
| file5m-repeat | BASE | checkName | 8 | 211.7 / 207.3 / 194.7 / 247.0 |
| file5m-repeat | BASE | upload | 8 | 6221.7 / 5175.8 / 3696.5 / 11975.6 |
| file5m-repeat | BASE | share | 8 | 1704.3 / 1543.6 / 1391.7 / 2901.4 |
| file5m-repeat | CPP | warm | 8 | 336.8 / 212.8 / 202.4 / 1203.9 |
| file5m-repeat | CPP | checkName | 8 | 259.3 / 291.0 / 180.1 / 308.5 |
| file5m-repeat | CPP | upload | 8 | 10056.0 / 7272.0 / 3863.0 / 31370.0 |
| file5m-repeat | CPP | share | 8 | 3380.8 / 1375.4 / 1291.9 / 12769.4 |
| file5m-repeat | ALL | warm | 8 | 225.0 / 218.0 / 196.8 / 290.4 |
| file5m-repeat | ALL | checkName | 8 | 318.9 / 321.0 / 241.0 / 376.4 |
| file5m-repeat | ALL | upload | 8 | 7575.8 / 6510.1 / 4147.3 / 18266.5 |
| file5m-repeat | ALL | share | 8 | 1177.1 / 1151.2 / 1088.1 / 1402.2 |
| capture-real | BASE | warm | 8 | 3934.0 / 3929.9 / 3896.8 / 3968.1 |
| capture-real | BASE | checkName | 8 | 225.3 / 220.8 / 213.1 / 244.5 |
| capture-real | BASE | upload | 8 | 5051.6 / 4720.2 / 3679.2 / 6778.1 |
| capture-real | BASE | share | 8 | 1429.7 / 1415.3 / 1305.8 / 1533.5 |
| capture-real | CPP | warm | 8 | 3940.4 / 3926.6 / 3894.4 / 4014.8 |
| capture-real | CPP | checkName | 8 | 253.1 / 235.3 / 198.7 / 380.6 |
| capture-real | CPP | upload | 8 | 6837.9 / 4716.5 / 3843.4 / 16318.1 |
| capture-real | CPP | share | 8 | 1455.2 / 1433.0 / 1295.4 / 1632.4 |
| capture-real | ALL | warm | 8 | 3940.3 / 3929.4 / 3905.5 / 3982.4 |
| capture-real | ALL | checkName | 8 | 251.0 / 224.3 / 211.5 / 448.5 |
| capture-real | ALL | upload | 8 | 8948.2 / 4157.3 / 3636.0 / 20908.5 |
| capture-real | ALL | share | 8 | 1231.5 / 1221.4 / 1159.6 / 1285.4 |

Paired differences (later variant minus earlier; negative faster).

| Cell | Difference | Metric | n | Mean / median / min / max | Each round |
|---|---|---|---:|---|---|
| file3m-cold | CPP−BASE | invoke→link | 8 | 4596.6 / -12.4 / -2437.3 / 18586.1 | 1: -304.7, 2: 280.0, 3: 12601.3, 4: -452.2, 5: 10183.8, 6: -1684.1, 7: 18586.1, 8: -2437.3 |
| file3m-cold | CPP−BASE | remainder | 8 | 391.1 / 311.5 / -272.6 / 1241.4 | 1: -272.6, 2: -6.9, 3: 566.8, 4: 299.9, 5: 1146.5, 6: 323.0, 7: 1241.4, 8: -169.3 |
| file3m-cold | ALL−CPP | invoke→link | 8 | -1817.3 / -52.4 / -18616.7 / 16875.8 | 1: 2003.0, 2: 7991.5, 3: -12092.7, 4: 408.7, 5: -10594.8, 6: 16875.8, 7: -18616.7, 8: -513.5 |
| file3m-cold | ALL−CPP | remainder | 8 | -378.0 / -230.8 / -1480.4 / 744.8 | 1: 81.2, 2: 744.8, 3: -868.0, 4: -259.6, 5: -1480.4, 6: 434.5, 7: -1474.4, 8: -202.0 |
| file3m-repeat | CPP−BASE | invoke→link | 8 | 2003.9 / 1182.5 / -4538.8 / 14018.9 | 1: -1749.4, 2: -1889.6, 3: 5338.4, 4: 1191.2, 5: 2486.3, 6: 1173.8, 7: 14018.9, 8: -4538.8 |
| file3m-repeat | CPP−BASE | remainder | 8 | -741.1 / -954.1 / -1743.9 / 1125.0 | 1: -1540.8, 2: -1743.9, 3: -1586.8, 4: 1125.0, 5: -576.2, 6: -54.2, 7: -220.1, 8: -1332.0 |
| file3m-repeat | ALL−CPP | invoke→link | 8 | -1118.9 / -1249.0 / -15067.6 / 9616.2 | 1: 6772.7, 2: 2825.5, 3: -6738.2, 4: -2473.1, 5: -3861.8, 6: 9616.2, 7: -15067.6, 8: -24.9 |
| file3m-repeat | ALL−CPP | remainder | 8 | -654.3 / -363.4 / -2836.7 / 127.6 | 1: -51.9, 2: 127.6, 3: -865.1, 4: -2836.7, 5: -566.4, 6: -160.4, 7: -992.6, 8: 111.1 |
| file5m-repeat | CPP−BASE | invoke→link | 8 | 4632.2 / 1395.0 / -4200.8 / 25026.6 | 1: -1963.5, 2: -4200.8, 3: 1144.6, 4: 5651.3, 5: -374.6, 6: 10128.2, 7: 25026.6, 8: 1645.4 |
| file5m-repeat | CPP−BASE | remainder | 8 | 797.8 / -1165.6 / -2364.5 / 9989.3 | 1: -2364.5, 2: -1074.0, 3: -1306.4, 4: 4680.0, 5: -883.0, 6: 9989.3, 7: -1257.2, 8: -1401.5 |
| file5m-repeat | ALL−CPP | invoke→link | 8 | -4715.2 / -911.0 / -27542.0 / 3990.4 | 1: 3990.4, 2: 1942.3, 3: 1476.5, 4: -11671.3, 5: -611.9, 6: -1210.1, 7: -27542.0, 8: -4095.8 |
| file5m-repeat | ALL−CPP | remainder | 8 | -2235.1 / -192.0 / -11208.4 / 7.6 | 1: -139.7, 2: -139.7, 3: 7.6, 4: -5799.4, 5: -244.2, 6: -11208.4, 7: -319.3, 8: -37.3 |
| capture-real | CPP−BASE | invoke→link | 8 | 1860.1 / 5.3 / -2277.3 / 9743.1 | 1: 9743.1, 2: -697.4, 3: 1120.9, 4: -2277.3, 5: 7846.3, 6: 314.1, 7: -865.3, 8: -303.6 |
| capture-real | CPP−BASE | remainder | 8 | 73.8 / 99.1 / -177.4 / 297.9 | 1: 145.3, 2: 184.8, 3: -46.9, 4: -85.3, 5: -177.4, 6: 297.9, 7: 52.9, 8: 219.0 |
| capture-real | ALL−CPP | invoke→link | 8 | 1874.4 / -376.8 / -12901.9 / 16382.6 | 1: -12901.9, 2: 14497.5, 3: 7506.2, 4: -1170.6, 5: -8081.2, 6: 416.9, 7: -1654.3, 8: 16382.6 |
| capture-real | ALL−CPP | remainder | 8 | -235.9 / -261.5 / -367.3 / -40.1 | 1: -219.9, 2: -367.3, 3: -275.3, 4: -247.6, 5: -40.1, 6: -83.7, 7: -319.6, 8: -333.7 |

Helper timeline per operation (absolute times in retained timeline.json).

| Round | Variant | Cell | Bytes | Link ms | Remainder ms | Helper PID | Exec from invoke ms / reused |
|---:|---|---|---:|---:|---:|---|---|
| 1 | ALL | file3m-cold | 3000000 | 7946.9 | 2630.5 | [2138684] | 29.3 |
| 1 | ALL | file3m-repeat | 3000000 | 11516.3 | 1474.7 | [2138684] | reused |
| 1 | ALL | file5m-repeat | 5000000 | 10186.4 | 1958.9 | [2138684] | reused |
| 1 | ALL | capture-real | 4699429 | 9252.8 | 5616.8 | [2139853] | 26.3 |
| 1 | BASE | file3m-cold | 3000000 | 6248.6 | 2821.9 | [2135576] | 29.6 |
| 1 | BASE | file3m-repeat | 3000000 | 6493.0 | 3067.4 | [2135801] | 29.0 |
| 1 | BASE | file5m-repeat | 5000000 | 8159.6 | 4463.1 | [2136029] | 29.2 |
| 1 | BASE | capture-real | 4686483 | 12411.6 | 5691.3 | [2136557] | 25.9 |
| 1 | CPP | file3m-cold | 3000000 | 5943.9 | 2549.3 | [2137085] | 28.6 |
| 1 | CPP | file3m-repeat | 3000000 | 4743.6 | 1526.6 | [2137085] | reused |
| 1 | CPP | file5m-repeat | 5000000 | 6196.1 | 2098.6 | [2137085] | reused |
| 1 | CPP | capture-real | 4665128 | 22154.7 | 5836.6 | [2137898] | 26.0 |
| 2 | ALL | file3m-cold | 3000000 | 14435.0 | 3391.8 | [2142972] | 29.5 |
| 2 | ALL | file3m-repeat | 3000000 | 7399.5 | 1630.7 | [2142972] | reused |
| 2 | ALL | file5m-repeat | 5000000 | 7832.2 | 1887.2 | [2142972] | reused |
| 2 | ALL | capture-real | 4689332 | 24272.9 | 5564.7 | [2144135] | 26.4 |
| 2 | BASE | file3m-cold | 3000000 | 6163.5 | 2653.8 | [2140248] | 28.8 |
| 2 | BASE | file3m-repeat | 3000000 | 6463.6 | 3247.0 | [2140453] | 28.8 |
| 2 | BASE | file5m-repeat | 5000000 | 10090.7 | 3100.8 | [2140688] | 29.1 |
| 2 | BASE | capture-real | 4693579 | 10472.7 | 5747.2 | [2141273] | 25.7 |
| 2 | CPP | file3m-cold | 3000000 | 6443.5 | 2646.9 | [2141769] | 29.4 |
| 2 | CPP | file3m-repeat | 3000000 | 4574.0 | 1503.2 | [2141769] | reused |
| 2 | CPP | file5m-repeat | 5000000 | 5889.9 | 2026.9 | [2141769] | reused |
| 2 | CPP | capture-real | 4679089 | 9775.4 | 5932.0 | [2142564] | 27.5 |
| 3 | ALL | file3m-cold | 3000000 | 6532.0 | 2265.3 | [2148296] | 28.6 |
| 3 | ALL | file3m-repeat | 3000000 | 6478.3 | 1336.2 | [2148296] | reused |
| 3 | ALL | file5m-repeat | 5000000 | 9646.6 | 1902.0 | [2148296] | reused |
| 3 | ALL | capture-real | 4673194 | 18200.0 | 5571.4 | [2149254] | 27.5 |
| 3 | BASE | file3m-cold | 3000000 | 6023.4 | 2566.5 | [2144965] | 28.6 |
| 3 | BASE | file3m-repeat | 3000000 | 7878.1 | 3788.1 | [2145168] | 28.8 |
| 3 | BASE | file5m-repeat | 5000000 | 7025.5 | 3200.7 | [2145435] | 29.0 |
| 3 | BASE | capture-real | 4673605 | 9572.9 | 5893.7 | [2145960] | 26.3 |
| 3 | CPP | file3m-cold | 3000000 | 18624.7 | 3133.3 | [2146399] | 29.7 |
| 3 | CPP | file3m-repeat | 3000000 | 13216.5 | 2201.3 | [2146399] | reused |
| 3 | CPP | file5m-repeat | 5000000 | 8170.1 | 1894.4 | [2146399] | reused |
| 3 | CPP | capture-real | 4677619 | 10693.8 | 5846.8 | [2147811] | 25.7 |
| 4 | ALL | file3m-cold | 3000000 | 6498.2 | 2541.3 | [2153406] | 28.8 |
| 4 | ALL | file3m-repeat | 3000000 | 4996.1 | 1584.6 | [2153406] | reused |
| 4 | ALL | file5m-repeat | 5000000 | 9034.4 | 1959.3 | [2153406] | reused |
| 4 | ALL | capture-real | 4666595 | 9188.6 | 5525.5 | [2154341] | 26.0 |
| 4 | BASE | file3m-cold | 3000000 | 6541.7 | 2501.0 | [2149892] | 29.3 |
| 4 | BASE | file3m-repeat | 3000000 | 6278.1 | 3296.3 | [2150124] | 29.6 |
| 4 | BASE | file5m-repeat | 5000000 | 15054.3 | 3078.7 | [2150338] | 28.7 |
| 4 | BASE | capture-real | 4697702 | 12636.5 | 5858.5 | [2151084] | 25.4 |
| 4 | CPP | file3m-cold | 3000000 | 6089.5 | 2800.9 | [2151605] | 29.8 |
| 4 | CPP | file3m-repeat | 3000000 | 7469.2 | 4421.3 | [2151605] | reused |
| 4 | CPP | file5m-repeat | 5000000 | 20705.6 | 7758.7 | [2152047] | 29.0 |
| 4 | CPP | capture-real | 4682353 | 10359.3 | 5773.2 | [2152977] | 25.8 |
| 5 | ALL | file3m-cold | 3000000 | 5750.8 | 2364.6 | [2158199] | 29.9 |
| 5 | ALL | file3m-repeat | 3000000 | 4882.1 | 1434.2 | [2158199] | reused |
| 5 | ALL | file5m-repeat | 5000000 | 6798.5 | 1852.0 | [2158199] | reused |
| 5 | ALL | capture-real | 4702760 | 9271.2 | 5544.2 | [2159048] | 26.1 |
| 5 | BASE | file3m-cold | 3000000 | 6161.8 | 2698.4 | [2154868] | 28.7 |
| 5 | BASE | file3m-repeat | 3000000 | 6257.6 | 2576.8 | [2155090] | 29.5 |
| 5 | BASE | file5m-repeat | 5000000 | 7785.1 | 2979.2 | [2155312] | 28.9 |
| 5 | BASE | capture-real | 4682201 | 9506.1 | 5761.8 | [2155860] | 26.5 |
| 5 | CPP | file3m-cold | 3000000 | 16345.6 | 3844.9 | [2156299] | 29.3 |
| 5 | CPP | file3m-repeat | 3000000 | 8743.9 | 2000.6 | [2156299] | reused |
| 5 | CPP | file5m-repeat | 5000000 | 7410.5 | 2096.2 | [2156299] | reused |
| 5 | CPP | capture-real | 4705313 | 17352.4 | 5584.3 | [2157550] | 26.5 |
| 6 | ALL | file3m-cold | 3000000 | 22843.7 | 3168.3 | [2162728] | 29.2 |
| 6 | ALL | file3m-repeat | 3000000 | 17012.2 | 2891.1 | [2162728] | reused |
| 6 | ALL | file5m-repeat | 5000000 | 20390.4 | 2123.9 | [2162728] | reused |
| 6 | ALL | capture-real | 4704288 | 10133.8 | 5788.0 | [2164748] | 25.8 |
| 6 | BASE | file3m-cold | 3000000 | 7652.0 | 2410.8 | [2159433] | 29.5 |
| 6 | BASE | file3m-repeat | 3000000 | 6222.2 | 3105.6 | [2159691] | 29.1 |
| 6 | BASE | file5m-repeat | 5000000 | 11472.3 | 3343.0 | [2159913] | 29.1 |
| 6 | BASE | capture-real | 4692007 | 9402.8 | 5573.8 | [2160526] | 25.5 |
| 6 | CPP | file3m-cold | 3000000 | 5967.9 | 2733.8 | [2160985] | 29.7 |
| 6 | CPP | file3m-repeat | 3000000 | 7396.0 | 3051.5 | [2160985] | reused |
| 6 | CPP | file5m-repeat | 5000000 | 21600.5 | 13332.3 | [2160985] | reused |
| 6 | CPP | capture-real | 4692296 | 9716.8 | 5871.7 | [2162312] | 26.8 |
| 7 | ALL | file3m-cold | 3000000 | 5645.1 | 2263.3 | [2169512] | 29.6 |
| 7 | ALL | file3m-repeat | 3000000 | 4464.1 | 1297.4 | [2169512] | reused |
| 7 | ALL | file5m-repeat | 5000000 | 5979.1 | 1831.8 | [2169512] | reused |
| 7 | ALL | capture-real | 4697138 | 9536.3 | 5567.4 | [2170287] | 25.9 |
| 7 | BASE | file3m-cold | 3000000 | 5675.7 | 2496.3 | [2165174] | 29.4 |
| 7 | BASE | file3m-repeat | 3000000 | 5512.9 | 2510.0 | [2165376] | 29.5 |
| 7 | BASE | file5m-repeat | 5000000 | 8494.5 | 3408.3 | [2165582] | 29.1 |
| 7 | BASE | capture-real | 4703549 | 12056.0 | 5834.1 | [2166125] | 25.2 |
| 7 | CPP | file3m-cold | 3000000 | 24261.8 | 3737.7 | [2166623] | 29.4 |
| 7 | CPP | file3m-repeat | 3000000 | 19531.7 | 2290.0 | [2166623] | reused |
| 7 | CPP | file5m-repeat | 5000000 | 33521.1 | 2151.1 | [2166623] | reused |
| 7 | CPP | capture-real | 4669067 | 11190.6 | 5887.0 | [2169071] | 26.0 |
| 8 | ALL | file3m-cold | 3000000 | 5700.9 | 2293.9 | [2173726] | 30.0 |
| 8 | ALL | file3m-repeat | 3000000 | 5153.2 | 1585.3 | [2173726] | reused |
| 8 | ALL | file5m-repeat | 5000000 | 6196.3 | 1942.3 | [2173726] | reused |
| 8 | ALL | capture-real | 4694008 | 26508.7 | 5600.3 | [2174538] | 26.1 |
| 8 | BASE | file3m-cold | 3000000 | 8651.8 | 2665.2 | [2170691] | 29.3 |
| 8 | BASE | file3m-repeat | 3000000 | 9716.9 | 2806.2 | [2170977] | 28.8 |
| 8 | BASE | file5m-repeat | 5000000 | 8646.6 | 3381.2 | [2171277] | 29.0 |
| 8 | BASE | capture-real | 4708829 | 10429.7 | 5715.0 | [2171854] | 25.8 |
| 8 | CPP | file3m-cold | 3000000 | 6214.4 | 2495.9 | [2172331] | 28.9 |
| 8 | CPP | file3m-repeat | 3000000 | 5178.1 | 1474.3 | [2172331] | reused |
| 8 | CPP | file5m-repeat | 5000000 | 10292.1 | 1979.7 | [2172331] | reused |
| 8 | CPP | capture-real | 4693755 | 10126.1 | 5933.9 | [2173268] | 26.4 |

Operations: 96 linked: 96 revoked: 96
UTC first invoke: 2026-12-08T17:02:43.965892+00:00 last link: 2026-12-08T17:40:49.302689+00:00
