# Proton capture-to-link — three-variant live resident benchmark

**Host:** d69 (Debian 13, native Plasma Wayland, 4 CPUs). **Date:** 2026-12-08 UTC.
This is a performance/behaviour benchmark of the live lab account through the real resident; not release acceptance or a mock test.

## Identity and build

| Variant | Source | Helper binary SHA-256 |
|---|---|---|
| BASE | `597cde2597912daf2efaf04ffa93e30661c77a99` | `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b` |
| CPP | `9fc9d03d6c530df81a40892c56fd94948dd9d7b9` | `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b` |
| ALL | CPP application tree with account.ts, runtime.ts, crypto-cache.ts, present corresponding tests and notices/SOURCES.json from `054d7fcf3ccd5f23c04ff96ff54d528f4fac88c5` | `f785a6e6787bc99f004464381da4d7c70a4b48f4d33dd43551a5e79a3130a757` |

One scratch source/build tree at `/home/patrick/work/tmp/pf.KPsmHV/src` on d69. Exact commit exports and file overlays via git archive piped over pinned BatchMode SSH. Used the pinned SDK 1.11.945b headers/libraries and read-only source license links on d69. BASE and ALL ran `python3 tools/proton/provision_runtime.py --offline --source <pinned sdk-source> --crypto-source <pinned crypto-source>`; BASE and CPP share the exact unchanged provision. Bun 1.4.5 / Drive SDK js@0.25.0 / protocol 1; both provisionings passed their tests and no-account protocol smoke and produced the expected SHA-256 on the first attempt. Configured `cmake --preset dev -DPUTGD_BUNDLE_PROTON=ON` and built with `cmake --build --preset dev --parallel 4 --target putgd putgd-cli putgd-ui putgd-ocr putgd-region putgd-capture putgd-clipboard-keeper`. Source overlay paths touched before incrementally rebuilding. Copied only these runnable product binaries, generated launcher, desktop entry and exact bundled helper into three private prefixes (~215 MiB each), stripping debug symbols from copies only. BASE and CPP report their supplied archive commit; ALL correctly reports unknown Git identity because it is a mixed tree, not a commit. The three resident version and helper version invocations succeeded; helper binaries in all prefixes independently hashed as above, and live publishes verify their resident-pinned hash. No repository edits, commits or GitHub activity.

Build quiet lease 08:54:43–08:55:05 (first configure failed on missing AWS source license link); fixed the scratch symlink and rebuilt 08:55:17–09:02:58. Build output total ~2.6 GiB because only the benchmark product targets were built. All timings below use the dev binaries, not the baseline's packaged release binaries.

## Method

Repeated baseline B's private profile and synthetic fullscreen pattern, native session socket, isolated lab destination, links enabled, no local archive or notifications. Each variant/round uses three separate resident launches. An initial 7 s resident settle and an additional 3 s after routing to the private profile allow the asynchronous runtime-integrity verifier to complete; the desktop pattern receives another 2 s and must be fullscreen, active and on a single screen just before invoke. 64 KiB exact valid PNG with ancillary padding, different synthetic local name per upload; 360,000-byte synthetic binary. For the repeat cells, 10 s from the first durable-link observation to the next invoke. Every confirmed link is revoked in the owning private profile *after* the timed cells and prior to resident quit. Every resident was checked for a preceding helper and for exit/helper cleanup before the next launch. The socket preflight measured resident 33, D-Bus 18, Wayland 24 UTF-8 bytes (<107).

Tracing used the baseline's `strace -f -ttt -T -yy -s 0` read/write/fsync/fdatasync/pipe2/clone/clone3/execve (B adds close/kill/wait tracing). Positive resident pipe writes and last positive corresponding reads locate RPC dispatch/answer; the ordering and byte counts validate name/upload/share and warm (24-byte warm answer); strings elided. Invocation and first observed link are wall clock, using operation.inspect every 40 ms plus CLI execution time. As in baseline, observation is an upper bound on durable-link creation. Read time includes capture overlap, not helper wire time. No payload bytes, session contents, capability URLs or remote filenames retained; path annotations were sanitized. For B memory, read RSS and PSS from /proc/PID/smaps_rollup at 30/85 s from the observed terminal operation (strace attached for behaviour evidence, unlike baseline C's standalone helper). Case 7 second operation's link observation may be upper-bounded by following the first operation before the second.

## Earlier attempts and findings (not included in definitive A statistics)

- Pilot 09:03:12–09:07:17: 15/15 shared, 15/15 revoked, all residents/helpers exited. The first file actions immediately after profile configuration sometimes lacked an explicit warm RPC: the runtime verifier started on configuration acceptance and had not finished. Pilot preserved separately; corrected with 3 s settle after configuration, and repeated the entire round. Other lab campaign held quiet lease 09:07:22–09:16:50; no live activity by this test during that hold.
- 09:17:06 BASE cold attempt returned partial after 41.67 s. Trace shows first warm sent but unconfirmed for 30 s, helper killed, replacement preflight dispatched then failed. No upload phase observed and no link recorded, no leftover helper. Item-level error was not collected on this first attempt.
- 09:18:13 retry: BASE cold and 64 KiB repeat succeeded and both links were revoked. 360 KB reached uploaded and share status unknown (item error `operation_unknown`, 7491 ms). No link was recorded. The cleanup harness revoked the two confirmed links but did not independently confirm this unknown share before deleting the private profile; an unrecorded mutation cannot be ruled out. This is a cleanup limitation, not a claim of revocation. Afterward cleanup also inspects unknown/finishable history rows by exact ID and requires explicit status before discarding a profile.
- 09:19:45–09:38:14 definitive rounds 1–4. Local streaming controller exited with 143 at ~09:23:48, but the in-flight ALL text-check resident completed its link/revocation and exited normally. Confirmed exact remote process gone, profile removed, no helpers; resumed with a detached, receipt-bearing progress runner, skipping only completed session directories. No overlapping residents. All 60 definitive links succeeded.
- 09:38:15–09:56:56 definitive rounds 5–8. All 60 links succeeded. Every slow successful sample retained. All leases verified-clean released at each block boundary. 
## A. Timing results

All values in ms, mean / median / min / max. Link observation is the first poll with a direct URL, not the completion poll.

| Cell | Variant | n | Invoke → link | Invoke → helper exec (new only) | Reused PID count | Staged → checkName (critical-path proxy) | Warm ups (count) |
|---|---|---:|---|---|---:|---|---|
| file64-cold | BASE | 8 | 3515.1 / 3445.7 / 3141.8 / 4004.7 | 29.0 / 28.9 / 28.4 / 29.9 | 0 | 1308.5 / 1108.1 / 1040.8 / 1780.9 | {1: 8} |
| file64-cold | CPP | 8 | 3632.3 / 3414.0 / 3123.6 / 5479.3 | 28.9 / 28.7 / 28.4 / 29.9 | 0 | 1158.0 / 1104.9 / 1055.7 / 1594.2 | {1: 8} |
| file64-cold | ALL | 8 | 3375.0 / 3126.3 / 2827.9 / 5413.4 | 29.0 / 28.8 / 28.5 / 29.7 | 0 | 1099.9 / 928.8 / 858.8 / 2002.9 | {1: 8} |
| file64-repeat | BASE | 8 | 3443.1 / 3481.7 / 3012.1 / 3838.0 | 29.0 / 28.8 / 28.4 / 30.7 | 0 | 1252.2 / 1142.9 / 1017.2 / 1690.3 | {1: 8} |
| file64-repeat | CPP | 8 | 3081.4 / 2355.9 / 2075.6 / 8567.1 | — | 8 | 128.4 / 132.3 / 92.5 / 145.3 | {1: 8} |
| file64-repeat | ALL | 8 | 2103.0 / 2112.5 / 1936.8 / 2411.1 | — | 8 | 126.4 / 124.6 / 108.0 / 149.0 | {1: 8} |
| file360-repeat | BASE | 8 | 5614.0 / 5208.0 / 4928.6 / 7675.7 | 29.4 / 29.3 / 28.8 / 30.7 | 0 | 1149.1 / 1126.3 / 1086.6 / 1278.8 | {1: 8} |
| file360-repeat | CPP | 8 | 6630.4 / 5395.9 / 3981.7 / 15293.7 | — | 8 | 134.3 / 136.1 / 111.0 / 151.1 | {1: 8} |
| file360-repeat | ALL | 8 | 4623.3 / 3997.5 / 3817.9 / 6840.2 | — | 8 | 141.5 / 136.8 / 119.5 / 165.3 | {1: 8} |
| file64-check-cold | BASE | 8 | 3902.3 / 3920.1 / 3642.3 / 4041.2 | 626.9 / 611.9 / 587.1 / 695.3 | 0 | 1150.0 / 1153.8 / 1046.9 / 1304.1 | {1: 8} |
| file64-check-cold | CPP | 8 | 3416.7 / 3429.4 / 3142.9 / 3705.2 | 29.5 / 28.8 / 28.6 / 33.8 | 0 | 523.2 / 527.5 / 468.3 / 546.9 | {1: 8} |
| file64-check-cold | ALL | 8 | 2904.9 / 2877.4 / 2813.3 / 3147.0 | 29.0 / 29.1 / 28.4 / 29.7 | 0 | 299.2 / 294.7 / 278.3 / 335.2 | {1: 8} |
| desktop-check-cold | BASE | 8 | 7576.3 / 7344.9 / 7172.7 / 8561.0 | 4241.6 / 4199.3 / 4171.5 / 4395.9 | 0 | 1165.0 / 1025.7 / 945.8 / 1668.3 | {1: 8} |
| desktop-check-cold | CPP | 8 | 6455.1 / 6428.4 / 6178.4 / 6795.7 | 26.0 / 25.9 / 25.5 / 26.7 | 0 | 21.6 / 19.9 / 16.1 / 35.8 | {1: 8} |
| desktop-check-cold | ALL | 8 | 6213.4 / 6181.4 / 6063.0 / 6561.3 | 26.6 / 26.1 / 25.9 / 29.4 | 0 | 21.1 / 20.0 / 16.6 / 28.2 | {1: 8} |

The staged-to-check interval includes name-selection/queue durability overhead and is not a literal isolated warm-only duration. The baseline similarly used the production Artifacts acquired log as its boundary. The warm write-to-read is the resident-observed interval (may include capture lead), not the helper wire latency.

| Cell | Variant | RPC | n | Dispatch from invoke | Answer from invoke | Dispatch → answer |
|---|---|---|---:|---|---|---|
| file64-cold | BASE | warm | 8 | 29.4 / 29.4 / 28.9 / 30.3 | 1470.3 / 1266.6 / 1193.9 / 1954.7 | 1440.9 / 1237.0 / 1164.7 / 1924.5 |
| file64-cold | BASE | checkName | 8 | 1470.6 / 1266.8 / 1194.1 / 1955.0 | 1682.5 / 1480.4 / 1392.6 / 2176.3 | 211.9 / 212.0 / 198.5 / 221.3 |
| file64-cold | BASE | upload | 8 | 1716.1 / 1515.2 / 1425.4 / 2207.1 | 2366.5 / 2252.2 / 2018.9 / 2842.6 | 650.4 / 631.0 / 593.5 / 841.7 |
| file64-cold | BASE | share | 8 | 2418.2 / 2304.8 / 2073.8 / 2886.5 | 3435.8 / 3370.5 / 3037.0 / 3950.3 | 1017.6 / 1001.4 / 942.3 / 1117.2 |
| file64-cold | CPP | warm | 8 | 29.3 / 29.1 / 28.8 / 30.4 | 1310.0 / 1247.7 / 1216.1 / 1738.7 | 1280.7 / 1218.2 / 1186.9 / 1709.9 |
| file64-cold | CPP | checkName | 8 | 1310.3 / 1248.0 / 1216.4 / 1739.0 | 1519.8 / 1452.1 / 1426.3 / 1938.5 | 209.5 / 208.3 / 196.8 / 223.2 |
| file64-cold | CPP | upload | 8 | 1553.7 / 1490.4 / 1458.2 / 1966.6 | 2192.2 / 2124.1 / 2041.3 / 2580.5 | 638.5 / 611.8 / 583.1 / 859.9 |
| file64-cold | CPP | share | 8 | 2246.9 / 2180.3 / 2098.5 / 2631.0 | 3550.9 / 3278.9 / 3075.4 / 5434.4 | 1304.0 / 1028.5 / 964.6 / 3303.6 |
| file64-cold | ALL | warm | 8 | 29.4 / 29.3 / 28.9 / 30.1 | 1270.7 / 1129.6 / 1024.5 / 2143.7 | 1241.3 / 1099.6 / 995.6 / 2114.4 |
| file64-cold | ALL | checkName | 8 | 1271.0 / 1129.9 / 1024.7 / 2144.1 | 1524.2 / 1357.4 / 1234.7 / 2572.2 | 253.2 / 218.7 / 199.7 / 428.1 |
| file64-cold | ALL | upload | 8 | 1560.4 / 1391.0 / 1271.4 / 2607.9 | 2350.6 / 2147.8 / 1895.0 / 3832.7 | 790.2 / 645.7 / 592.2 / 1224.8 |
| file64-cold | ALL | share | 8 | 2405.0 / 2201.9 / 1950.4 / 3884.6 | 3298.5 / 3029.5 / 2763.1 / 5330.6 | 893.5 / 819.4 / 765.5 / 1446.0 |
| file64-repeat | BASE | warm | 8 | 29.5 / 29.2 / 28.8 / 31.2 | 1388.4 / 1295.0 / 1146.5 / 1805.5 | 1359.0 / 1265.7 / 1117.7 / 1775.8 |
| file64-repeat | BASE | checkName | 8 | 1388.7 / 1295.3 / 1146.8 / 1805.8 | 1604.2 / 1512.6 / 1360.7 / 2020.8 | 215.5 / 213.2 / 208.9 / 227.6 |
| file64-repeat | BASE | upload | 8 | 1639.6 / 1546.5 / 1396.1 / 2058.7 | 2315.6 / 2247.8 / 1977.5 / 2715.0 | 676.0 / 626.7 / 581.4 / 1052.6 |
| file64-repeat | BASE | share | 8 | 2370.9 / 2308.9 / 2030.7 / 2770.2 | 3381.4 / 3379.6 / 2944.5 / 3790.0 | 1010.5 / 1011.0 / 913.8 / 1098.4 |
| file64-repeat | CPP | warm | 8 | 28.3 / 28.0 / 27.2 / 30.6 | 240.0 / 238.6 / 227.5 / 255.3 | 211.6 / 210.9 / 200.1 / 224.7 |
| file64-repeat | CPP | checkName | 8 | 240.4 / 238.9 / 227.8 / 255.6 | 521.9 / 511.3 / 426.7 / 641.2 | 281.5 / 266.9 / 198.4 / 403.0 |
| file64-repeat | CPP | upload | 8 | 552.7 / 540.2 / 456.8 / 671.5 | 1161.6 / 1153.4 / 1019.5 / 1347.0 | 609.0 / 596.6 / 555.0 / 689.7 |
| file64-repeat | CPP | share | 8 | 1213.3 / 1211.7 / 1061.8 / 1388.3 | 3005.6 / 2262.0 / 2031.1 / 8472.2 | 1792.3 / 1035.8 / 969.2 / 7180.0 |
| file64-repeat | ALL | warm | 8 | 27.9 / 27.7 / 26.7 / 30.3 | 236.2 / 233.0 / 219.7 / 261.2 | 208.3 / 206.3 / 191.3 / 233.4 |
| file64-repeat | ALL | checkName | 8 | 236.5 / 233.3 / 220.1 / 261.5 | 491.2 / 481.0 / 428.0 / 571.5 | 254.8 / 224.8 / 202.1 / 324.2 |
| file64-repeat | ALL | upload | 8 | 525.5 / 517.5 / 460.6 / 607.5 | 1163.0 / 1127.6 / 1020.8 / 1448.3 | 637.5 / 609.8 / 557.2 / 840.8 |
| file64-repeat | ALL | share | 8 | 1214.2 / 1171.9 / 1068.2 / 1500.5 | 2033.8 / 2048.3 / 1869.2 / 2311.7 | 819.6 / 812.1 / 739.1 / 887.1 |
| file360-repeat | BASE | warm | 8 | 29.8 / 29.7 / 29.2 / 31.2 | 1271.5 / 1240.9 / 1195.9 / 1414.7 | 1241.7 / 1210.7 / 1166.5 / 1384.8 |
| file360-repeat | BASE | checkName | 8 | 1271.8 / 1241.2 / 1196.2 / 1415.0 | 1487.0 / 1460.3 / 1396.1 / 1669.2 | 215.2 / 211.2 / 198.8 / 254.2 |
| file360-repeat | BASE | upload | 8 | 1518.9 / 1493.4 / 1423.9 / 1696.2 | 4466.0 / 4032.4 / 3833.0 / 6500.4 | 2947.1 / 2538.9 / 2409.0 / 5039.4 |
| file360-repeat | BASE | share | 8 | 4525.2 / 4098.7 / 3895.8 / 6543.3 | 5539.5 / 5092.3 / 4899.1 / 7624.0 | 1014.4 / 993.3 / 910.5 / 1116.5 |
| file360-repeat | CPP | warm | 8 | 27.9 / 27.5 / 26.8 / 31.5 | 242.0 / 244.7 / 224.4 / 250.7 | 214.1 / 217.2 / 197.6 / 223.5 |
| file360-repeat | CPP | checkName | 8 | 242.2 / 245.0 / 224.7 / 250.9 | 592.4 / 625.9 / 459.5 / 662.7 | 350.2 / 381.4 / 212.0 / 411.8 |
| file360-repeat | CPP | upload | 8 | 625.9 / 658.2 / 490.4 / 697.3 | 4086.2 / 3126.4 / 2873.5 / 6512.2 | 3460.3 / 2448.7 / 2228.5 / 5850.0 |
| file360-repeat | CPP | share | 8 | 4157.0 / 3182.2 / 2939.5 / 6566.7 | 6546.3 / 5323.1 / 3904.9 / 15237.1 | 2389.3 / 1001.1 / 902.5 / 12192.2 |
| file360-repeat | ALL | warm | 8 | 27.5 / 27.0 / 26.8 / 29.4 | 241.8 / 240.3 / 225.9 / 257.1 | 214.4 / 213.1 / 198.9 / 230.1 |
| file360-repeat | ALL | checkName | 8 | 242.1 / 240.5 / 226.1 / 257.4 | 600.8 / 603.6 / 545.7 / 654.2 | 358.7 / 359.8 / 314.1 / 405.8 |
| file360-repeat | ALL | upload | 8 | 634.4 / 637.4 / 574.8 / 685.0 | 3691.0 / 3064.2 / 2897.0 / 5957.1 | 3056.7 / 2444.1 / 2291.9 / 5296.0 |
| file360-repeat | ALL | share | 8 | 3749.4 / 3130.2 / 2957.9 / 6008.3 | 4559.8 / 3950.1 / 3779.2 / 6800.9 | 810.4 / 801.2 / 731.9 / 974.5 |
| file64-check-cold | BASE | warm | 8 | 627.4 / 612.3 / 587.5 / 695.7 | 1846.9 / 1826.9 / 1712.1 / 2063.8 | 1219.5 / 1221.2 / 1122.1 / 1380.4 |
| file64-check-cold | BASE | checkName | 8 | 1847.2 / 1827.1 / 1712.4 / 2064.2 | 2062.2 / 2043.8 / 1918.5 / 2274.0 | 215.0 / 208.0 / 203.0 / 246.7 |
| file64-check-cold | BASE | upload | 8 | 2095.9 / 2075.7 / 1953.3 / 2311.0 | 2744.9 / 2697.1 / 2554.9 / 2935.5 | 649.0 / 629.8 / 601.3 / 741.7 |
| file64-check-cold | BASE | share | 8 | 2798.7 / 2749.1 / 2612.2 / 2991.3 | 3834.7 / 3845.4 / 3587.7 / 4003.0 | 1036.1 / 1030.7 / 975.4 / 1121.5 |
| file64-check-cold | CPP | warm | 8 | 29.9 / 29.2 / 29.0 / 34.3 | 1318.3 / 1310.3 / 1232.5 / 1402.2 | 1288.4 / 1281.2 / 1203.3 / 1372.0 |
| file64-check-cold | CPP | checkName | 8 | 1318.6 / 1310.6 / 1232.8 / 1402.6 | 1532.7 / 1521.4 / 1432.9 / 1645.9 | 214.0 / 214.2 / 188.9 / 243.3 |
| file64-check-cold | CPP | upload | 8 | 1566.1 / 1557.2 / 1460.2 / 1680.0 | 2270.8 / 2254.3 / 2082.5 / 2495.3 | 704.7 / 659.8 / 582.7 / 882.0 |
| file64-check-cold | CPP | share | 8 | 2325.4 / 2314.2 / 2134.9 / 2545.8 | 3339.7 / 3340.8 / 3111.6 / 3596.9 | 1014.4 / 994.4 / 976.7 / 1063.3 |
| file64-check-cold | ALL | warm | 8 | 29.4 / 29.5 / 28.8 / 30.1 | 1097.0 / 1075.0 / 1060.6 / 1263.0 | 1067.6 / 1045.8 / 1031.6 / 1232.9 |
| file64-check-cold | ALL | checkName | 8 | 1097.3 / 1075.3 / 1060.8 / 1263.3 | 1319.1 / 1285.7 / 1274.8 / 1545.0 | 221.8 / 218.0 / 198.9 / 281.7 |
| file64-check-cold | ALL | upload | 8 | 1354.3 / 1320.8 / 1304.5 / 1587.6 | 1973.9 / 1942.1 / 1876.2 / 2259.9 | 619.6 / 608.8 / 570.9 / 678.2 |
| file64-check-cold | ALL | share | 8 | 2026.9 / 1989.7 / 1931.7 / 2313.8 | 2838.4 / 2784.2 / 2760.1 / 3119.7 | 811.4 / 805.4 / 766.1 / 852.9 |
| desktop-check-cold | BASE | warm | 8 | 4242.0 / 4199.7 / 4171.9 / 4396.4 | 5610.6 / 5483.7 / 5344.0 / 6119.3 | 1368.6 / 1237.1 / 1158.2 / 1878.0 |
| desktop-check-cold | BASE | checkName | 8 | 5611.0 / 5484.0 / 5344.3 / 6119.8 | 5823.5 / 5708.8 / 5546.6 / 6320.2 | 212.6 / 208.5 / 200.4 / 228.5 |
| desktop-check-cold | BASE | upload | 8 | 5855.9 / 5743.0 / 5580.8 / 6352.3 | 6399.8 / 6221.5 / 6024.3 / 7149.1 | 543.9 / 507.1 / 443.5 / 796.8 |
| desktop-check-cold | BASE | share | 8 | 6454.1 / 6269.1 / 6080.8 / 7208.3 | 7500.9 / 7272.9 / 7112.6 / 8430.1 | 1046.8 / 1003.8 / 969.6 / 1221.7 |
| desktop-check-cold | CPP | warm | 8 | 26.5 / 26.4 / 25.9 / 27.1 | 4544.2 / 4506.1 / 4429.5 / 4822.7 | 4517.7 / 4479.5 / 4403.4 / 4796.2 |
| desktop-check-cold | CPP | checkName | 8 | 4544.4 / 4506.3 / 4429.8 / 4822.9 | 4767.2 / 4735.5 / 4634.2 / 5067.0 | 222.8 / 217.6 / 203.7 / 251.4 |
| desktop-check-cold | CPP | upload | 8 | 4798.0 / 4768.3 / 4664.3 / 5098.6 | 5296.7 / 5245.5 / 5133.1 / 5583.9 | 498.7 / 477.2 / 457.4 / 625.2 |
| desktop-check-cold | CPP | share | 8 | 5346.9 / 5294.4 / 5176.8 / 5638.9 | 6374.7 / 6336.9 / 6102.7 / 6717.0 | 1027.8 / 1044.8 / 925.9 / 1116.7 |
| desktop-check-cold | ALL | warm | 8 | 27.0 / 26.5 / 26.3 / 29.8 | 4530.0 / 4493.6 / 4472.5 / 4765.0 | 4503.0 / 4467.1 / 4446.0 / 4737.9 |
| desktop-check-cold | ALL | checkName | 8 | 4530.2 / 4493.8 / 4472.8 / 4765.2 | 4756.6 / 4723.2 / 4695.3 / 5011.7 | 226.4 / 226.5 / 202.7 / 251.0 |
| desktop-check-cold | ALL | upload | 8 | 4787.0 / 4751.2 / 4727.6 / 5041.3 | 5281.6 / 5232.1 / 5191.1 / 5612.5 | 494.6 / 474.8 / 454.3 / 579.1 |
| desktop-check-cold | ALL | share | 8 | 5334.8 / 5286.0 / 5235.6 / 5669.2 | 6142.8 / 6105.4 / 6009.3 / 6509.9 | 808.0 / 807.4 / 773.8 / 840.7 |

### Paired invoke → link differences
Negative is faster. Pair by same round.

| Cell | Difference | n | Mean / median / min / max | Per-round differences |
|---|---|---:|---|---|
| file64-cold | CPP−BASE | 8 | 117.1 / -54.9 / -425.5 / 1715.6 | 1: -425.5, 2: -75.1, 3: 222.9, 4: 68.2, 5: -175.5, 6: -358.7, 7: -34.7, 8: 1715.6 |
| file64-cold | ALL−CPP | 8 | -257.3 / -301.0 / -2278.0 / 1875.5 | 1: -566.2, 2: -239.0, 3: 1875.5, 4: -363.1, 5: -842.6, 6: 155.7, 7: 199.6, 8: -2278.0 |
| file64-repeat | CPP−BASE | 8 | -361.6 / -1159.6 / -1445.3 / 5555.0 | 1: -1311.3, 2: -1047.0, 3: -1442.9, 4: -1189.2, 5: -1445.3, 6: -882.2, 7: -1130.1, 8: 5555.0 |
| file64-repeat | ALL−CPP | 8 | -978.4 / -274.5 / -6630.3 / 335.5 | 1: -65.3, 2: -272.5, 3: -290.4, 4: -431.7, 5: -276.5, 6: -196.4, 7: 335.5, 8: -6630.3 |
| file360-repeat | CPP−BASE | 8 | 1016.4 / -886.6 / -1721.0 / 10365.1 | 1: 967.3, 2: -1128.8, 3: -903.0, 4: 2586.0, 5: -1164.1, 6: -870.1, 7: -1721.0, 8: 10365.1 |
| file360-repeat | ALL−CPP | 8 | -2007.1 / -151.2 / -11368.8 / 2664.3 | 1: -3179.7, 2: -152.8, 3: -149.6, 4: -3654.9, 5: -123.9, 6: 2664.3, 7: -91.6, 8: -11368.8 |
| file64-check-cold | CPP−BASE | 8 | -485.6 / -458.1 / -764.8 / -336.1 | 1: -409.4, 2: -536.0, 3: -483.2, 4: -433.0, 5: -336.1, 6: -764.8, 7: -539.3, 8: -383.3 |
| file64-check-cold | ALL−CPP | 8 | -511.8 / -483.9 / -775.8 / -288.6 | 1: -475.3, 2: -686.8, 3: -492.6, 4: -611.3, 5: -775.8, 6: -288.6, 7: -428.7, 8: -335.3 |
| desktop-check-cold | CPP−BASE | 8 | -1121.2 / -1040.3 / -1765.3 / -746.7 | 1: -1180.5, 2: -1765.3, 3: -846.7, 4: -985.5, 5: -1095.1, 6: -750.3, 7: -1599.9, 8: -746.7 |
| desktop-check-cold | ALL−CPP | 8 | -241.7 / -210.9 / -606.1 / 25.7 | 1: -101.6, 2: -606.1, 3: -204.6, 4: -266.4, 5: 25.7, 6: -378.0, 7: -185.3, 8: -217.2 |

### Per-operation trace validation

| Round | Variant | Cell | Bytes | Invoke to link ms | PID (new/reused) | Warm count | Trace validation |
|---:|---|---|---:|---:|---|---:|---|
| 1 | BASE | file64-cold | 65536 | 4004.7 | 1501013 new | 1 | 1 validated pairs |
| 2 | BASE | file64-cold | 65536 | 3365.3 | 1505123 new | 1 | 1 validated pairs |
| 3 | BASE | file64-cold | 65536 | 3314.9 | 1509045 new | 1 | 1 validated pairs |
| 4 | BASE | file64-cold | 65536 | 3141.8 | 1513206 new | 1 | 1 validated pairs |
| 5 | BASE | file64-cold | 65536 | 3846.0 | 1517627 new | 1 | 1 validated pairs |
| 6 | BASE | file64-cold | 65536 | 3526.2 | 1521885 new | 1 | 1 validated pairs |
| 7 | BASE | file64-cold | 65536 | 3158.3 | 1526018 new | 1 | 1 validated pairs |
| 8 | BASE | file64-cold | 65536 | 3763.7 | 1530165 new | 1 | 1 validated pairs |
| 1 | CPP | file64-cold | 65536 | 3579.2 | 1502469 new | 1 | 1 validated pairs |
| 2 | CPP | file64-cold | 65536 | 3290.1 | 1506567 new | 1 | 1 validated pairs |
| 3 | CPP | file64-cold | 65536 | 3537.8 | 1510600 new | 1 | 1 validated pairs |
| 4 | CPP | file64-cold | 65536 | 3210.0 | 1514757 new | 1 | 1 validated pairs |
| 5 | CPP | file64-cold | 65536 | 3670.5 | 1519203 new | 1 | 1 validated pairs |
| 6 | CPP | file64-cold | 65536 | 3167.5 | 1523388 new | 1 | 1 validated pairs |
| 7 | CPP | file64-cold | 65536 | 3123.6 | 1527608 new | 1 | 1 validated pairs |
| 8 | CPP | file64-cold | 65536 | 5479.3 | 1531633 new | 1 | 1 validated pairs |
| 1 | ALL | file64-cold | 65536 | 3013.0 | 1503779 new | 1 | 1 validated pairs |
| 2 | ALL | file64-cold | 65536 | 3051.2 | 1507834 new | 1 | 1 validated pairs |
| 3 | ALL | file64-cold | 65536 | 5413.4 | 1511883 new | 1 | 1 validated pairs |
| 4 | ALL | file64-cold | 65536 | 2846.9 | 1516134 new | 1 | 1 validated pairs |
| 5 | ALL | file64-cold | 65536 | 2827.9 | 1520588 new | 1 | 1 validated pairs |
| 6 | ALL | file64-cold | 65536 | 3323.2 | 1524708 new | 1 | 1 validated pairs |
| 7 | ALL | file64-cold | 65536 | 3323.2 | 1528857 new | 1 | 1 validated pairs |
| 8 | ALL | file64-cold | 65536 | 3201.3 | 1533490 new | 1 | 1 validated pairs |
| 1 | BASE | file64-repeat | 65536 | 3514.1 | 1501159 new | 1 | 1 validated pairs |
| 2 | BASE | file64-repeat | 65536 | 3449.2 | 1505251 new | 1 | 1 validated pairs |
| 3 | BASE | file64-repeat | 65536 | 3838.0 | 1509210 new | 1 | 1 validated pairs |
| 4 | BASE | file64-repeat | 65536 | 3636.6 | 1513398 new | 1 | 1 validated pairs |
| 5 | BASE | file64-repeat | 65536 | 3689.8 | 1517795 new | 1 | 1 validated pairs |
| 6 | BASE | file64-repeat | 65536 | 3199.0 | 1522034 new | 1 | 1 validated pairs |
| 7 | BASE | file64-repeat | 65536 | 3205.7 | 1526144 new | 1 | 1 validated pairs |
| 8 | BASE | file64-repeat | 65536 | 3012.1 | 1530330 new | 1 | 1 validated pairs |
| 1 | CPP | file64-repeat | 65536 | 2202.9 | [1502469] reused | 1 | 1 validated pairs |
| 2 | CPP | file64-repeat | 65536 | 2402.3 | [1506567] reused | 1 | 1 validated pairs |
| 3 | CPP | file64-repeat | 65536 | 2395.1 | [1510600] reused | 1 | 1 validated pairs |
| 4 | CPP | file64-repeat | 65536 | 2447.4 | [1514757] reused | 1 | 1 validated pairs |
| 5 | CPP | file64-repeat | 65536 | 2244.5 | [1519203] reused | 1 | 1 validated pairs |
| 6 | CPP | file64-repeat | 65536 | 2316.8 | [1523388] reused | 1 | 1 validated pairs |
| 7 | CPP | file64-repeat | 65536 | 2075.6 | [1527608] reused | 1 | 1 validated pairs |
| 8 | CPP | file64-repeat | 65536 | 8567.1 | [1531633] reused | 1 | 1 validated pairs |
| 1 | ALL | file64-repeat | 65536 | 2137.6 | [1503779] reused | 1 | 1 validated pairs |
| 2 | ALL | file64-repeat | 65536 | 2129.8 | [1507834] reused | 1 | 1 validated pairs |
| 3 | ALL | file64-repeat | 65536 | 2104.6 | [1511883] reused | 1 | 1 validated pairs |
| 4 | ALL | file64-repeat | 65536 | 2015.7 | [1516134] reused | 1 | 1 validated pairs |
| 5 | ALL | file64-repeat | 65536 | 1968.0 | [1520588] reused | 1 | 1 validated pairs |
| 6 | ALL | file64-repeat | 65536 | 2120.4 | [1524708] reused | 1 | 1 validated pairs |
| 7 | ALL | file64-repeat | 65536 | 2411.1 | [1528857] reused | 1 | 1 validated pairs |
| 8 | ALL | file64-repeat | 65536 | 1936.8 | [1533490] reused | 1 | 1 validated pairs |
| 1 | BASE | file360-repeat | 360000 | 6030.2 | 1501300 new | 1 | 1 validated pairs |
| 2 | BASE | file360-repeat | 360000 | 5232.7 | 1505382 new | 1 | 1 validated pairs |
| 3 | BASE | file360-repeat | 360000 | 5183.3 | 1509364 new | 1 | 1 validated pairs |
| 4 | BASE | file360-repeat | 360000 | 5112.7 | 1513560 new | 1 | 1 validated pairs |
| 5 | BASE | file360-repeat | 360000 | 7675.7 | 1517947 new | 1 | 1 validated pairs |
| 6 | BASE | file360-repeat | 360000 | 5046.1 | 1522183 new | 1 | 1 validated pairs |
| 7 | BASE | file360-repeat | 360000 | 5702.7 | 1526301 new | 1 | 1 validated pairs |
| 8 | BASE | file360-repeat | 360000 | 4928.6 | 1530462 new | 1 | 1 validated pairs |
| 1 | CPP | file360-repeat | 360000 | 6997.5 | [1502469] reused | 1 | 1 validated pairs |
| 2 | CPP | file360-repeat | 360000 | 4103.9 | [1506567] reused | 1 | 1 validated pairs |
| 3 | CPP | file360-repeat | 360000 | 4280.3 | [1510600] reused | 1 | 1 validated pairs |
| 4 | CPP | file360-repeat | 360000 | 7698.7 | [1514757] reused | 1 | 1 validated pairs |
| 5 | CPP | file360-repeat | 360000 | 6511.6 | [1519203] reused | 1 | 1 validated pairs |
| 6 | CPP | file360-repeat | 360000 | 4176.0 | [1523388] reused | 1 | 1 validated pairs |
| 7 | CPP | file360-repeat | 360000 | 3981.7 | [1527608] reused | 1 | 1 validated pairs |
| 8 | CPP | file360-repeat | 360000 | 15293.7 | [1531633] reused | 1 | 1 validated pairs |
| 1 | ALL | file360-repeat | 360000 | 3817.9 | [1503779] reused | 1 | 1 validated pairs |
| 2 | ALL | file360-repeat | 360000 | 3951.1 | [1507834] reused | 1 | 1 validated pairs |
| 3 | ALL | file360-repeat | 360000 | 4130.7 | [1511883] reused | 1 | 1 validated pairs |
| 4 | ALL | file360-repeat | 360000 | 4043.8 | [1516134] reused | 1 | 1 validated pairs |
| 5 | ALL | file360-repeat | 360000 | 6387.7 | [1520588] reused | 1 | 1 validated pairs |
| 6 | ALL | file360-repeat | 360000 | 6840.2 | [1524708] reused | 1 | 1 validated pairs |
| 7 | ALL | file360-repeat | 360000 | 3890.1 | [1528857] reused | 1 | 1 validated pairs |
| 8 | ALL | file360-repeat | 360000 | 3924.8 | [1533490] reused | 1 | 1 validated pairs |
| 1 | BASE | file64-check-cold | 65536 | 4031.7 | 1501814 new | 1 | 1 validated pairs |
| 2 | BASE | file64-check-cold | 65536 | 4039.2 | 1505868 new | 1 | 1 validated pairs |
| 3 | BASE | file64-check-cold | 65536 | 3842.5 | 1509867 new | 1 | 1 validated pairs |
| 4 | BASE | file64-check-cold | 65536 | 3932.5 | 1514066 new | 1 | 1 validated pairs |
| 5 | BASE | file64-check-cold | 65536 | 4041.2 | 1518507 new | 1 | 1 validated pairs |
| 6 | BASE | file64-check-cold | 65536 | 3907.7 | 1522689 new | 1 | 1 validated pairs |
| 7 | BASE | file64-check-cold | 65536 | 3781.2 | 1526885 new | 1 | 1 validated pairs |
| 8 | BASE | file64-check-cold | 65536 | 3642.3 | 1530950 new | 1 | 1 validated pairs |
| 1 | CPP | file64-check-cold | 65536 | 3622.3 | 1503140 new | 1 | 1 validated pairs |
| 2 | CPP | file64-check-cold | 65536 | 3503.2 | 1507179 new | 1 | 1 validated pairs |
| 3 | CPP | file64-check-cold | 65536 | 3359.3 | 1511267 new | 1 | 1 validated pairs |
| 4 | CPP | file64-check-cold | 65536 | 3499.4 | 1515503 new | 1 | 1 validated pairs |
| 5 | CPP | file64-check-cold | 65536 | 3705.2 | 1519915 new | 1 | 1 validated pairs |
| 6 | CPP | file64-check-cold | 65536 | 3142.9 | 1524096 new | 1 | 1 validated pairs |
| 7 | CPP | file64-check-cold | 65536 | 3242.0 | 1528216 new | 1 | 1 validated pairs |
| 8 | CPP | file64-check-cold | 65536 | 3259.0 | 1532807 new | 1 | 1 validated pairs |
| 1 | ALL | file64-check-cold | 65536 | 3147.0 | 1504366 new | 1 | 1 validated pairs |
| 2 | ALL | file64-check-cold | 65536 | 2816.4 | 1508451 new | 1 | 1 validated pairs |
| 3 | ALL | file64-check-cold | 65536 | 2866.7 | 1512601 new | 1 | 1 validated pairs |
| 4 | ALL | file64-check-cold | 65536 | 2888.1 | 1516793 new | 1 | 1 validated pairs |
| 5 | ALL | file64-check-cold | 65536 | 2929.4 | 1521288 new | 1 | 1 validated pairs |
| 6 | ALL | file64-check-cold | 65536 | 2854.3 | 1525421 new | 1 | 1 validated pairs |
| 7 | ALL | file64-check-cold | 65536 | 2813.3 | 1529547 new | 1 | 1 validated pairs |
| 8 | ALL | file64-check-cold | 65536 | 2923.7 | 1534099 new | 1 | 1 validated pairs |
| 1 | BASE | desktop-check-cold | 10793 | 7843.4 | 1502220 new | 1 | 1 validated pairs |
| 2 | BASE | desktop-check-cold | 10793 | 8561.0 | 1506278 new | 1 | 1 validated pairs |
| 3 | BASE | desktop-check-cold | 10793 | 7194.1 | 1510303 new | 1 | 1 validated pairs |
| 4 | BASE | desktop-check-cold | 10793 | 7416.3 | 1514492 new | 1 | 1 validated pairs |
| 5 | BASE | desktop-check-cold | 10793 | 7273.5 | 1518942 new | 1 | 1 validated pairs |
| 6 | BASE | desktop-check-cold | 10793 | 7191.3 | 1523138 new | 1 | 1 validated pairs |
| 7 | BASE | desktop-check-cold | 10793 | 7958.3 | 1527295 new | 1 | 1 validated pairs |
| 8 | BASE | desktop-check-cold | 10793 | 7172.7 | 1531389 new | 1 | 1 validated pairs |
| 1 | CPP | desktop-check-cold | 10793 | 6662.9 | 1503419 new | 1 | 1 validated pairs |
| 2 | CPP | desktop-check-cold | 10793 | 6795.7 | 1507487 new | 1 | 1 validated pairs |
| 3 | CPP | desktop-check-cold | 10793 | 6347.4 | 1511545 new | 1 | 1 validated pairs |
| 4 | CPP | desktop-check-cold | 10793 | 6430.8 | 1515786 new | 1 | 1 validated pairs |
| 5 | CPP | desktop-check-cold | 10793 | 6178.4 | 1520205 new | 1 | 1 validated pairs |
| 6 | CPP | desktop-check-cold | 10793 | 6441.0 | 1524352 new | 1 | 1 validated pairs |
| 7 | CPP | desktop-check-cold | 10793 | 6358.4 | 1528490 new | 1 | 1 validated pairs |
| 8 | CPP | desktop-check-cold | 10793 | 6426.0 | 1533077 new | 1 | 1 validated pairs |
| 1 | ALL | desktop-check-cold | 10793 | 6561.3 | 1504786 new | 1 | 1 validated pairs |
| 2 | ALL | desktop-check-cold | 10793 | 6189.6 | 1508711 new | 1 | 1 validated pairs |
| 3 | ALL | desktop-check-cold | 10793 | 6142.8 | 1512861 new | 1 | 1 validated pairs |
| 4 | ALL | desktop-check-cold | 10793 | 6164.4 | 1517099 new | 1 | 1 validated pairs |
| 5 | ALL | desktop-check-cold | 10793 | 6204.1 | 1521538 new | 1 | 1 validated pairs |
| 6 | ALL | desktop-check-cold | 10793 | 6063.0 | 1525668 new | 1 | 1 validated pairs |
| 7 | ALL | desktop-check-cold | 10793 | 6173.1 | 1529802 new | 1 | 1 validated pairs |
| 8 | ALL | desktop-check-cold | 10793 | 6208.8 | 1534358 new | 1 | 1 validated pairs |

## Interpretation of A

- P1 is supported directly by the traces. With the text check enabled, median invoke→helper exec moved from 612 ms to 29 ms on a PNG and from 4199 ms to 26 ms on the delayed desktop capture. In all 48 checked cells the actual recognition start/end events were present; the desktop captures were 10,793-byte synthetic pattern PNGs, and every file-check cell was 65,536 bytes. The staged-to-check median fell from 1154 to 528 ms (CPP) and 295 ms (ALL) on the PNG; on desktop it fell from 1026 to ~20 ms. CPP−BASE end-to-end was negative in every checked pair: median −458 ms on the PNG and −1040 ms on desktop.
- P2 is supported by the PID and RPC evidence: both repeat cells reused the session's helper on every CPP/ALL round; BASE always spawned anew. Warm-up still occurs exactly once before checkName but the median staged-to-check gap falls from 1143 ms to 132 ms for the 64 KiB repeat and from 1126 ms to 136 ms for 360 KB. CPP−BASE 64 KiB repeat median paired difference is −1160 ms, but the mean is only −362 ms due to one slow share. At 360 KB, median paired difference is −887 ms but the mean is +1016 ms. These are actual observed samples, not isolated causal estimates.
- ALL−CPP checked PNG improves all eight pairs (median −484 ms); delayed desktop improves seven of eight (median −211 ms). On the 64 KiB repeat the median difference is −275 ms, with one large service-path outlier. Cold 64 KiB file ALL−CPP median difference −301 ms; all samples included. Warm and share RPC timings give the directly observed critical-path changes; no extrapolation to a different uplink.
- CPP round 8's cold/repeat/360 KB share RPCs took 3304 / 7180 / 12192 ms, respectively. Their warm RPCs were 1195 / 211 / 215 ms; the anomalous delay is overwhelmingly in share, not a new PID or warm-up. Other large transfer outliers are in upload: e.g. CPP round 4 5850 ms, BASE round 5 5039 ms, ALL round 6 5296 ms. No trimming and no claim about the upstream cause.
- The two earlier failed attempts are not hidden in the definitive tables. The first's 553-byte warm write was at +29.9 ms, no positive answer on its response pipe; replacement 643-byte checkName at +30301.1 ms, 153-byte response at +41619.0 ms. The second failed at share after a normal 24-byte warm response, name check and upload; share dispatched at +6603.0 ms and returned a 1325-byte response at +7342.7 ms, followed by item error operation_unknown. No direct link was observed.

Actual recognition duration (ms; median, eight each): PNG BASE 559.5, CPP 660.5, ALL 651.5; desktop BASE 854.5, CPP 859.0, ALL 854.0. This records actual activity rather than merely enabling a setting.
## B. Kept-helper behaviour

Each row contains the three uncontaminated definitive runs in repetition order. Times in ms unless stated; every first/second upload below ended with a share link and each confirmed link was subsequently revoked.

| Case | Variant | Runs | Result | Observations and timings |
|---:|---|---:|---|---|
| 1 | ALL | 3 | 3 pass / 0 fail | first links 3328.8, 2922.2, 2858.2; 30 s RSS/PSS KiB 89360/83013, 89172/82777, 89392/82946; 85 s RSS/PSS KiB 89356/83010, 89168/82774, 89388/82943; observed exit 89976.9, 90028.5, 90028.1; keptHelpers 1→0; lock absent. |
| 1 | CPP | 3 | 3 pass / 0 fail | first links 5500.4, 9482.5, 3328.8; 30 s RSS/PSS KiB 87712/81418, 91028/84705, 88924/82640; 85 s RSS/PSS KiB 87708/81415, 91020/84698, 88920/82638; observed exit 89978.3, 89977.6, 89977.6; keptHelpers 1→0; lock absent. |
| 2 | ALL | 3 | 3 pass / 0 fail | first links 3457.0, 2989.8, 2835.0; second links 2190.8, 2194.2, 2169.9; same PID, one warm then name check, keptHelpers 1 afterward. |
| 2 | CPP | 3 | 3 pass / 0 fail | first links 3164.2, 3224.0, 3077.4; second links 2499.7, 2481.5, 2290.2; same PID, one warm then name check, keptHelpers 1 afterward. |
| 3 | ALL | 3 | 3 pass / 0 fail | first links 2811.8, 3330.8, 2951.0; second links 2731.9, 3268.4, 2822.8; new PID, old PID absent, keptHelpers 1 afterward.; SIGKILL exact kept PID; new helper on next invoke. |
| 4 | ALL | 3 | 3 pass / 0 fail | first links 3080.9, 3084.7, 2734.7; second links 8283.3, 8331.6, 8406.8; new PID, old PID absent, keptHelpers 1 afterward.; SIGSTOP exact PID; single unanswered re-warm, retire and kill, old PID absent before exec (trace table below). |
| 4 | CPP | 3 | 3 pass / 0 fail | first links 3378.5, 3799.2, 6556.6; second links 8905.3, 8838.2, 8886.9; new PID, old PID absent, keptHelpers 1 afterward.; SIGSTOP exact PID; single unanswered re-warm, retire and kill, old PID absent before exec (trace table below). |
| 5 | ALL | 3 | 3 pass / 0 fail | first links 2784.8, 2917.3, 3237.2; inspect 1126.9, 1258.8, 1123.5; shared in every run; same helper pipe, exactly one warm and one inspect, no new helper exec, keptHelpers 0 afterward. |
| 6 | ALL | 3 | 3 pass / 0 fail | first links 3008.7, 2855.4, 3447.1; testDestination 7656.9, 7160.8, 7779.1; succeeded; old helper exited before setup helper exec; post-setup links 2867.2, 3006.3, 3235.0. |
| 7 | ALL | 3 | 3 pass / 0 fail | first links 2891.9, 2813.2, 2933.0; invoke spacing 209.5, 210.5, 209.9; second links 4191.3, 4043.9, 4084.1; one helper process/pipe, seven writes (warm, checkName/upload/share twice), keptHelpers 1 afterward. |
| 8 | ALL | 3 | 3 pass / 0 fail | first links 2768.8, 2941.4, 2938.3; quit 157.4, 207.3, 209.1; old helper absent, lock file absent; restarted resident links 2806.8, 2938.2, 2907.4. |
| 9 | ALL | 3 | 3 pass / 0 fail | first links 2790.2, 2893.6, 2991.5; second links 3573.0, 3047.4, 4159.5; new PID, old PID absent, keptHelpers 1 afterward.; 100 s wait; no busy response. |
| 10 | ALL | 3 | 3 pass / 0 fail | first links 2896.2, 3101.5, 2772.2; second links 4346.3, 2547.0, 3925.6; same PID, one warm then name check, keptHelpers 1 afterward. |

**Definitive total: 39 pass / 0 fail, 39 runs.** All ten case types completed, including all three CPP cross-checks (cases 1, 2, 4). No proton_account_busy, crash, forced cleanup or process left behind in definitive B.

### B1–4 trace verification

All 21 case-run harness checks passed. Case 1's observed helper disappearance is 89.976–90.028 s from the *polled* terminal operation; where below 90 s by 22–24 ms this is within the polling observation latency, not evidence of early expiry. All six had keptHelpers 1 after publication, 0 after expiry, and the account lock file was absent afterward.

In all six case 2 second publishes the same PID served the four validated RPCs, with exactly one 24-byte warm answer before checkName. In case 3, all three replacement helpers were new PIDs and no old PID survived. Case 4's stopped process received exactly one warm request on the first helper's established input pipe and could not answer. The resident closed that input after ~2.5 s, killed the stopped helper after ~3 s more, then started the new helper only after the old process exit. The fallback's first request was checkName (no extra warm-up); see exact observed times below.

| Case 4 run | Warm write after invoke (ms) | Warm → close/retire (ms) | Close → SIGKILL (ms) | Old PID exit → new exec (ms) | Invoke → link (ms) |
|---|---:|---:|---:|---:|---:|
| B-4-ALL-1 | 28.0 | 2501.3 | 3004.8 | 4.3 | 8283.3 |
| B-4-ALL-2 | 34.3 | 2500.9 | 3020.7 | 4.2 | 8331.6 |
| B-4-ALL-3 | 34.8 | 2501.3 | 3020.9 | 4.1 | 8406.8 |
| B-4-CPP-1 | 30.9 | 2501.6 | 3026.6 | 3.2 | 8905.3 |
| B-4-CPP-2 | 31.6 | 2501.3 | 3021.0 | 3.9 | 8838.2 |
| B-4-CPP-3 | 28.8 | 2501.1 | 3012.6 | 4.3 | 8886.9 |

No stopped process needed harness-forced cleanup. All case 4 links were confirmed, revoked, and helpers absent at quit.

## Quiet-lease contamination and reruns

Reported Chromium activity during the second B block: **10:58:55–10:59:06 UTC** and **10:59:22–11:00:05 UTC**. Compared all operation intervals (invoke through terminal poll), History inspect, setup, and conservatively the whole quit/restart interval for case 8. The only overlapping case samples were the three rows below (the first upload in case 5 rep 3 overlaps the second window by 10 ms). All originally passed behaviour; their timings are excluded. Each full case was rerun.

| Case/rep | Original timed intervals UTC (excluded) | First rerun (also excluded) | Final rerun timed intervals UTC (used) | Result |
|---|---|---|---|---|
| B-5-ALL-2 | first 10:59:01.152–10:59:04.032; inspect 10:59:04.115–10:59:05.260 | first 11:09:52.832–11:09:57.344; inspect 11:09:57.508–11:09:58.855 | first 11:12:00.509–11:12:03.426; inspect 11:12:03.509–11:12:04.768 | Pass |
| B-5-ALL-3 | first 10:59:18.673–10:59:22.010; inspect 10:59:22.110–10:59:23.312 | first 11:10:13.268–11:10:17.619; inspect 11:10:17.806–11:10:19.204 | first 11:12:18.850–11:12:22.178; inspect 11:12:22.258–11:12:23.381 | Pass |
| B-10-ALL-1 | first 10:59:36.787–10:59:40.762; second 11:00:00.772–11:00:03.797 | first 11:10:33.572–11:10:36.756; second 11:10:56.765–11:10:59.435 | first 11:12:36.682–11:12:39.578; second 11:12:59.586–11:13:03.932 | Pass |

At 11:09:40 the rerun quiet lease acquired at 1-min load 4.20 / 4 CPUs; process check at 11:09:46 showed another Ninja build (PID 1557529, compiler children 1559052, 1559049, 1559032). The runner had already started, so it completed and revoked its four links rather than interrupt in-flight mutations. Its three behaviour passes are retained but all their timings are also excluded. The build had ended by 11:11:40; load 1.86 at 11:11:48, process guard confirmed no CMake/Ninja/compiler activity; the second rerun started 11:11:49 and finished by 11:13:20, with no observed build or Chromium process during the guard/progress checks. All three retransmitted cases passed. **No required sample was dropped or reported without timing.** Original and intermediate rerun traces retained in the two named contaminated evidence directories.

A definitive operations: first invoke 09:19:56.625 UTC; last terminal observation 09:56:04.082 UTC; last link revocation completed 09:56:05.791 UTC.
B definitive operations: first invoke 09:57:08.947 UTC; last terminal observation 11:13:03.932 UTC; last link revocation completed 11:13:07.875 UTC.
### B5–10 independent trace checks

- B5: all three clean History inspect runs used the *same* pipe as their previous publish. Exactly one 553-byte warm write and one 1788-byte inspect write; no new helper exec during inspect. Inspect returned shared and keptHelpers became 0. This is actual observed warm-up behavior, not an assumption that History avoids warm-up.
- B6: old helper exit occurred 66.9 / 72.9 / 67.4 ms after testDestination invoke; setup helper exec occurred 4.3 / 9.4 / 8.1 ms **after** old process exit. All three tests completed, and subsequent uploads had links.
- B7: overlapping invocations cannot be split by the baseline parser's *nonoverlapping* four-request operation heuristic. Instead, for each combined interval validated one helper exec (at +30 ms), one resident request pipe with exactly seven positive writes: warm, checkName, upload, share, checkName, upload, share, and matching positive reads; both operation inspections completed with distinct links, one helper PID remained kept. Link timings use first observation; the second is polled after the first finishes so is an observation upper bound.
- B8: three old residents/helper groups exited in 157–209 ms, the account lock path was absent, and after fresh resident start all three uploads immediately completed normally. Both traces for each test are retained (first.strace and app.strace).
- B9: all three second uploads after 100 s used new helpers, and no busy error. B10: all three text-check repeats used the same helper PID and one re-warm. Both text-check start/end logs were present.

No definitive B case failed. The six additional case-runs (original Chromium-overlapped runs and first rerun under competing build) also passed behaviour but are not part of the 39-run definitive table.

## Final cleanup, leases and evidence

The requested inter-campaign gap ran from release at **10:16:45 UTC** through **10:51:45 UTC**; no d69 access in this interval. The 10:51:53 acquire was refused by color-vote-r5, holding no lease; it released at 10:55:50. Acquired quiet/desktop/Proton for cases 7, 8, 5, 10, 6, 9 at 10:56:06/07; released all verified-clean at 11:09:38/39. The rerun block acquired at 11:09:40/41 and released all verified-clean at **11:14:14/15 UTC**. Proton each hold <45 min, regular heartbeats. All three post-release status calls were **free**. No residents, helper, strace, stopped process or private live profile remained. No unrelated app/process stopped, credentials exposed, or account settings changed. Existing non-test files/processes noted by the lab lease checks were preserved.

Build-output cleanup verified scratch ownership/realpath and absence of live test processes; exact removal paths (build output first): `/home/patrick/work/tmp/pf.KPsmHV/src/build`, `/home/patrick/work/tmp/pf.KPsmHV/BASE`, `/home/patrick/work/tmp/pf.KPsmHV/CPP`, `/home/patrick/work/tmp/pf.KPsmHV/ALL`, then the scratch source export `/home/patrick/work/tmp/pf.KPsmHV/src` and overlays `cpp.tar`, `all.tar`, generated Python cache. Shared AWS SDK/proton source checkouts unchanged; symlinks removed only from our private tree.

| d69 disk available | Bytes | GiB |
|---|---:|---:|
| Before build (08:51 UTC) | 48,703,660,032 | 45.36 |
| Immediately before cleanup | 42,294,583,296 | 39.39 |
| After cleanup | 45,763,424,256 | 42.62 |

The host is shared, so before-to-after disk difference is not all attributable to this test. Scratch cleanup reclaimed 3,468,840,960 available bytes in the immediate before/after measurement. Left on d69: **336 MiB** in `/home/patrick/work/tmp/pf.KPsmHV`, consisting of private sanitized evidence directories (`evidence`, `evidence-pilot`, `evidence-failed-first`, `evidence-failed-second`, `evidence-contaminated`, `evidence-contaminated-build`), benchmark/summary scripts, build/provision/configure and safe progress logs, helper hash and disk receipts. No binaries/build tree/prefix, private profiles or original payload files remain. All synthetic uploaded files remain in the isolated lab folder by design.

**Confirmed link reconciliation:** 189/189 definitive links revoked (120 A, 69 B), plus 4/4 Chromium-overlapped and 4/4 competing-build rerun links, 15/15 pilot, and 2/2 confirmed links from the aborted retry: **214/214 confirmed revocations**. One earlier BASE 360 KB share returned operation_unknown, with no observed URL; its possible unrecorded mutation remains unconfirmed (see findings). No claim that this unknown mutation was revoked. Its private profile was removed by the original cleanup path and exact remote receipt no longer retained, so a further account-wide mutation would not be safe.

Verified locally against all 131 retained strace files: zero HTTP URL strings, zero unredacted generated synthetic names, zero non-empty quoted read/write payloads; fd filesystem paths redacted, and only safe log timing/events and status/error codes retained. No raw application logs or live profile data retained. The local private evidence copy is `/home/patrick/work/tmp/pff.Ki1iyG` (includes per-session parsed `timeline.json` with per-operation absolute invoke/link/spawn, every validated request/answer, bytes and logs; B overlapping cases use combined pipe traces). Remote retained traces can be reparsed with parse.py. All locks released, no remote job pending as of 11:14:16 UTC.
