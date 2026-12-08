# Proton Drive helper speed — alternating live benchmark

**Measurement UTC:** 2026-12-08T05:54:57.103+00:00 to 2026-12-08T06:00:55.006+00:00. Host d69, Debian 13, 4 CPUs. 72/72 attempted publishes clean (72 planned).

## Identity and method

| Variant | Source commit | Existing compiled SHA-256 |
|---|---|---|
| BASE | 597cde2597912daf2efaf04ffa93e30661c77a99 | 148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b |
| V1 | b2c523fa32326d35991362d0a6fd171b1a59f992 | 2fab8c810a909818503e27b55447cebb7c36e9b0930bb806473a43671e6b81f3 |
| V2 | 0dc7458741a77f42316836996050ba6f770e290d | 70691af4ff69ef193e144033cbe239c4af99637b1ef96ddff8f336019353be22 |

Reused the implementer’s provisioned SDK 0.25.0 and Bun 1.4.5 read-only; verified full SHA-256 of the pre-existing compiled binaries, and each of six runtime TypeScript input files against its commit. The three source runs use real copies in independent scratch folders with the same provisioned dependencies. No compile or repository edits by this tester. These are **traced source-run timings**, not compiled-helper timings.

One new session-mode helper per publish, warm → checkName → upload (linkFollows:true) → 50 ms sleep → share(create) → share(revoke). Synthetic random exact-size payloads, unique names, isolated lab destination, storage host hint retained only in memory across block uploads. Each round: BASE 64 KiB, BASE 360 KB, V1 64 KiB, V1 360 KB, V2 64 KiB, V2 360 KB; both sizes alternate and each size sees BASE/V1/V2 in sequence. All timed stages end at helper response; revocation outside timed publish.

## Timing (ms)

Each cell: **mean / median / min / max**. Warm = spawn to warm answer; warm publish = name-check dispatch to link answer; cold publish = spawn to link answer. All successful samples, no trimming. Load averages sampled before each publish.

| Variant | Bytes | n | Load 1 min | Load 5 min | Load 15 min |
|---|---|---|---|---|---|
| BASE | 65536 | 12 | 1.1 / 1.0 / 0.8 / 1.6 | 1.3 / 1.3 / 1.1 / 1.4 | 1.5 / 1.5 / 1.4 / 1.5 |
| BASE | 360000 | 12 | 1.2 / 1.1 / 0.8 / 2.0 | 1.3 / 1.3 / 1.1 / 1.4 | 1.5 / 1.5 / 1.4 / 1.5 |
| V1 | 65536 | 12 | 1.2 / 1.1 / 0.8 / 1.8 | 1.3 / 1.3 / 1.1 / 1.4 | 1.5 / 1.5 / 1.4 / 1.5 |
| V1 | 360000 | 12 | 1.3 / 1.1 / 0.8 / 2.1 | 1.3 / 1.3 / 1.1 / 1.5 | 1.5 / 1.5 / 1.4 / 1.6 |
| V2 | 65536 | 12 | 1.2 / 1.1 / 0.8 / 1.9 | 1.3 / 1.3 / 1.1 / 1.5 | 1.5 / 1.4 / 1.4 / 1.6 |
| V2 | 360000 | 12 | 1.2 / 1.1 / 0.8 / 1.8 | 1.3 / 1.3 / 1.1 / 1.4 | 1.5 / 1.5 / 1.4 / 1.5 |

### 65,536 bytes

| Stage | BASE (n=12) | V1 (n=12) | V2 (n=12) |
|---|---|---|---|
| warm | 1209.5 / 1135.6 / 1042.8 / 1721.1 | 953.5 / 927.7 / 903.5 / 1161.1 | 948.9 / 931.8 / 924.2 / 1028.9 |
| checkName | 196.8 / 196.1 / 189.6 / 209.7 | 205.9 / 198.8 / 189.0 / 257.4 | 207.9 / 205.9 / 187.1 / 266.7 |
| upload | 619.5 / 592.3 / 575.6 / 713.1 | 624.9 / 600.0 / 569.1 / 762.9 | 636.8 / 605.5 / 572.1 / 852.8 |
| share | 962.0 / 950.2 / 900.0 / 1033.2 | 968.0 / 918.4 / 864.3 / 1410.7 | 697.3 / 677.8 / 656.6 / 829.9 |
| warm publish | 1828.7 / 1828.8 / 1742.0 / 1956.3 | 1849.3 / 1789.7 / 1731.6 / 2481.5 | 1592.5 / 1549.4 / 1496.2 / 1801.5 |
| cold publish | 3038.2 / 2942.9 / 2853.9 / 3570.3 | 2802.9 / 2729.6 / 2645.1 / 3642.7 | 2541.5 / 2508.3 / 2456.7 / 2727.3 |
| revoke | 1362.7 / 1358.8 / 1279.2 / 1439.6 | 1428.1 / 1365.1 / 1294.2 / 2051.0 | 1334.0 / 1339.2 / 1263.5 / 1396.1 |

### 360,000 bytes

| Stage | BASE (n=12) | V1 (n=12) | V2 (n=12) |
|---|---|---|---|
| warm | 1264.2 / 1137.8 / 1070.1 / 1708.0 | 987.8 / 950.7 / 913.9 / 1337.1 | 981.6 / 924.0 / 896.9 / 1291.2 |
| checkName | 207.9 / 201.8 / 187.2 / 294.5 | 211.6 / 203.2 / 192.7 / 257.9 | 215.0 / 201.9 / 189.2 / 289.4 |
| upload | 2279.7 / 2195.1 / 2049.1 / 3038.4 | 2091.2 / 2047.0 / 1918.7 / 2407.6 | 2033.9 / 2016.8 / 1973.6 / 2136.9 |
| share | 1007.9 / 944.6 / 897.9 / 1538.1 | 916.5 / 891.0 / 836.3 / 1060.2 | 689.0 / 689.9 / 646.7 / 751.6 |
| warm publish | 3546.9 / 3391.2 / 3208.6 / 4922.4 | 3270.7 / 3206.4 / 3050.8 / 3650.3 | 2989.2 / 2983.4 / 2883.0 / 3097.4 |
| cold publish | 4811.1 / 4542.0 / 4295.9 / 6630.4 | 4258.5 / 4230.9 / 3975.5 / 4604.7 | 3970.9 / 3905.8 / 3800.6 / 4372.2 |
| revoke | 1435.3 / 1369.9 / 1281.4 / 2204.7 | 1380.5 / 1374.0 / 1303.7 / 1493.3 | 1410.4 / 1392.8 / 1300.4 / 1555.5 |

## Paired deltas

Negative = faster. Pair same size and round index, not pooled samples. All times in ms. Mean and range summarize pairwise differences, not differences of independent extrema.

### 65,536 bytes: V1 − BASE

| Round | warm | checkName | upload | share | warm publish | cold publish | revoke |
|---|---|---|---|---|---|---|---|
| 1 | -235.2 | -11.5 | +10.1 | -27.3 | -28.8 | -264.0 | +97.1 |
| 2 | -148.2 | +8.4 | +29.0 | -56.5 | -19.0 | -167.2 | +57.9 |
| 3 | -123.7 | +16.9 | +4.1 | -27.3 | -6.4 | -130.1 | -1.0 |
| 4 | -177.0 | +11.5 | -123.7 | +98.5 | -13.8 | -190.7 | -52.4 |
| 5 | -188.3 | +5.0 | -46.0 | -12.7 | -53.5 | -241.9 | +84.1 |
| 6 | -148.6 | -6.9 | +86.7 | +27.2 | +107.0 | -41.6 | +24.3 |
| 7 | -278.8 | -7.8 | +35.2 | -18.1 | +9.1 | -269.7 | -17.3 |
| 8 | -115.0 | +15.6 | -3.7 | -140.4 | -128.5 | -243.6 | -83.1 |
| 9 | -134.1 | -10.0 | -16.2 | -106.2 | -132.4 | -266.5 | -78.0 |
| 10 | -257.9 | -1.8 | -144.1 | -25.1 | -171.0 | -428.9 | -65.4 |
| 11 | -704.8 | +30.5 | +46.5 | -24.9 | +52.0 | -652.8 | +113.1 |
| 12 | -560.0 | +60.3 | +187.3 | +384.7 | +632.4 | +72.5 | +705.4 |
| Mean / median / min / max | -256.0 / -182.7 / -704.8 / -115.0 | 9.2 / 6.7 / -11.5 / 60.3 | 5.4 / 7.1 / -144.1 / 187.3 | 6.0 / -25.0 / -140.4 / 384.7 | 20.6 / -16.4 / -171.0 / 632.4 | -235.4 / -242.7 / -652.8 / 72.5 | 65.4 / 11.6 / -83.1 / 705.4 |

### 65,536 bytes: V2 − V1

| Round | warm | checkName | upload | share | warm publish | cold publish | revoke |
|---|---|---|---|---|---|---|---|
| 1 | +54.8 | -11.2 | -16.4 | -242.5 | -270.2 | -215.4 | -149.9 |
| 2 | +8.0 | +12.1 | -72.8 | -34.3 | -95.0 | -87.1 | -22.6 |
| 3 | -77.6 | -25.2 | +106.3 | -271.7 | -190.6 | -268.1 | -52.9 |
| 4 | +99.5 | +6.9 | +145.9 | -320.2 | -167.3 | -67.8 | +37.5 |
| 5 | -39.4 | +3.2 | +13.4 | -246.4 | -229.7 | -269.1 | -54.9 |
| 6 | +82.2 | +67.3 | -100.4 | -324.0 | -357.0 | -274.8 | +18.2 |
| 7 | +26.0 | +22.5 | -27.8 | -230.7 | -235.9 | -209.9 | +5.8 |
| 8 | -26.4 | -11.8 | -11.1 | -159.5 | -182.3 | -208.7 | -20.8 |
| 9 | +16.6 | +13.1 | +41.4 | -173.9 | -119.4 | -102.8 | +8.6 |
| 10 | +52.0 | +18.7 | +12.4 | -296.2 | -265.1 | -213.1 | -55.0 |
| 11 | -15.2 | -17.3 | -38.1 | -233.8 | -289.1 | -304.3 | -135.2 |
| 12 | -235.4 | -55.1 | +89.9 | -714.7 | -680.0 | -915.4 | -708.1 |
| Mean / median / min / max | -4.6 / 12.3 / -235.4 / 99.5 | 2.0 / 5.1 / -55.1 / 67.3 | 11.9 / 0.7 / -100.4 / 145.9 | -270.7 / -244.4 / -714.7 / -34.3 | -256.8 / -232.8 / -680.0 / -95.0 | -261.4 / -214.3 / -915.4 / -67.8 | -94.1 / -37.8 / -708.1 / 37.5 |

### 360,000 bytes: V1 − BASE

| Round | warm | checkName | upload | share | warm publish | cold publish | revoke |
|---|---|---|---|---|---|---|---|
| 1 | -238.7 | -14.6 | -617.6 | -183.7 | -815.8 | -1054.6 | +112.4 |
| 2 | -35.4 | +37.7 | +37.1 | -59.6 | +15.2 | -20.2 | -112.8 |
| 3 | -159.9 | -8.3 | -62.5 | +102.9 | +32.0 | -127.9 | -66.1 |
| 4 | -753.7 | -93.0 | -630.8 | -548.3 | -1272.1 | -2025.8 | -790.0 |
| 5 | -332.8 | +55.1 | -54.8 | -39.6 | -39.3 | -372.1 | +105.3 |
| 6 | -717.1 | -8.3 | -358.1 | -43.6 | -409.9 | -1127.0 | +12.1 |
| 7 | -132.6 | +19.4 | -92.7 | +53.0 | -20.3 | -152.8 | -103.9 |
| 8 | -225.1 | +11.6 | +30.2 | -91.0 | -49.2 | -274.3 | +75.3 |
| 9 | -271.1 | +11.6 | -288.6 | -112.9 | -389.9 | -661.0 | +37.6 |
| 10 | -138.5 | +29.8 | +21.0 | +58.4 | +109.1 | -29.3 | -109.6 |
| 11 | -107.1 | +5.8 | -38.8 | -176.8 | -209.8 | -316.9 | +79.5 |
| 12 | -205.0 | -1.9 | -206.1 | -55.9 | -264.1 | -469.1 | +102.0 |
| Mean / median / min / max | -276.4 / -215.1 / -753.7 / -35.4 | 3.7 / 8.7 / -93.0 / 55.1 | -188.5 / -77.6 / -630.8 / 37.1 | -91.4 / -57.7 / -548.3 / 102.9 | -276.2 / -129.5 / -1272.1 / 109.1 | -552.6 / -344.5 / -2025.8 / -20.2 | -54.8 / 24.9 / -790.0 / 112.4 |

### 360,000 bytes: V2 − V1

| Round | warm | checkName | upload | share | warm publish | cold publish | revoke |
|---|---|---|---|---|---|---|---|
| 1 | -107.4 | +5.8 | -47.5 | -170.7 | -212.4 | -319.8 | -84.2 |
| 2 | -107.0 | -33.3 | -218.0 | -205.0 | -456.3 | -563.3 | +100.1 |
| 3 | -41.0 | -1.2 | -105.9 | -308.6 | -415.6 | -456.6 | +57.3 |
| 4 | -23.0 | -2.5 | -404.8 | -300.2 | -707.5 | -730.5 | -46.7 |
| 5 | -45.9 | +16.4 | +91.7 | -251.5 | -143.4 | -189.4 | -150.6 |
| 6 | +3.6 | -3.6 | -63.0 | -237.2 | -303.9 | -300.3 | +191.4 |
| 7 | -18.9 | +8.0 | +62.9 | -275.8 | -205.1 | -224.0 | +110.6 |
| 8 | +5.2 | +5.7 | -128.1 | -170.4 | -292.8 | -287.5 | +43.9 |
| 9 | -27.7 | -5.3 | +140.6 | -173.8 | -38.5 | -66.2 | -4.0 |
| 10 | +1.3 | -35.1 | -46.4 | -280.2 | -361.5 | -360.2 | +231.9 |
| 11 | +299.8 | +89.8 | +43.7 | -191.6 | -58.0 | +241.8 | -90.2 |
| 12 | -12.6 | -4.8 | -13.7 | -165.2 | -183.7 | -196.3 | -0.9 |
| Mean / median / min / max | -6.1 / -21.0 / -107.4 / 299.8 | 3.3 / -1.8 / -35.1 / 89.8 | -57.4 / -46.9 / -404.8 / 140.6 | -227.5 / -221.1 / -308.6 / -165.2 | -281.5 / -252.6 / -707.5 / -38.5 | -287.7 / -293.9 / -730.5 / 241.8 | 29.9 / 21.5 / -150.6 / 231.9 |

## Metadata trace checks

Offsets in ms: mean / median / min / max. Addresses is first candidate dispatch, users/my-files are first dispatches (not necessarily the eventual winning connection). Pre-link reads are ownership-read POSTs before share creation; post-link reads follow share creation and may begin before the URL POST. End-boundary uses completion before share answer to exclude the next revoke read. Same-millisecond ordering resolved by monotonically incremented request IDs. Second race inferred from >6 addresses dispatches; pauses inferred from successive ownership-read stream end → next dispatch gaps ≥249 ms (250 ms nominal, millisecond rounding). Rereads without a pause are separately visible in counts.

### 65,536 bytes

| Offset | BASE | V1 | V2 |
|---|---|---|---|
| users - addresses | 516.3 / 493.0 / 462.0 / 685.0 | 5.0 / 5.0 / 4.0 / 7.0 | 5.1 / 5.0 / 4.0 / 7.0 |
| my-files - addresses | 516.5 / 493.0 / 462.0 / 685.0 | 9.1 / 9.0 / 8.0 / 11.0 | 9.4 / 9.0 / 8.0 / 12.0 |
| pre-read - share request | 2.6 / 1.9 / 1.1 / 5.9 | -43.0 / -42.9 / -43.6 / -42.2 | -43.3 / -43.2 / -44.9 / -42.6 |
| pre-read - upload answer | 52.8 / 52.0 / 51.3 / 56.0 | 7.2 / 7.3 / 6.5 / 7.9 | 6.9 / 6.9 / 5.2 / 7.5 |
| post-read - link POST start | 238.4 / 241.0 / 195.0 / 286.0 | 269.9 / 237.0 / 195.0 / 468.0 | 0.6 / 1.0 / 0.0 / 1.0 |
| post-read - link POST end | 1.1 / 1.0 / 1.0 / 2.0 | 1.3 / 1.0 / 1.0 / 2.0 | -224.2 / -209.0 / -300.0 / -198.0 |
| share_gap | 50.2 / 50.2 / 50.1 / 50.3 | 50.2 / 50.2 / 50.1 / 50.2 | 50.2 / 50.1 / 50.1 / 50.2 |

| Variant | n | Second race | Users candidates (count: samples) | My-files candidates | Ownership reads (count: samples) | Pre/post counts | Pause ≥250 ms nominal | Post-read before URL POST |
|---|---|---|---|---|---|---|---|---|
| BASE | 12 | 2 | {1: 12} | {1: 12} | {2: 12} | {'1/1': 12} | 0 | 0 |
| V1 | 12 | 1 | {6: 12} | {6: 12} | {2: 12} | {'1/1': 12} | 0 | 0 |
| V2 | 12 | 0 | {6: 12} | {6: 12} | {2: 12} | {'1/1': 12} | 0 | 0 |

### 360,000 bytes

| Offset | BASE | V1 | V2 |
|---|---|---|---|
| users - addresses | 549.1 / 486.0 / 459.0 / 713.0 | 4.8 / 5.0 / 4.0 / 8.0 | 4.3 / 4.0 / 4.0 / 5.0 |
| my-files - addresses | 549.6 / 486.5 / 460.0 / 714.0 | 9.2 / 9.0 / 8.0 / 13.0 | 8.4 / 8.0 / 8.0 / 9.0 |
| pre-read - share request | 1.5 / 1.6 / 1.1 / 1.9 | -43.1 / -43.1 / -43.9 / -41.9 | -43.1 / -43.2 / -43.7 / -41.9 |
| pre-read - upload answer | 51.7 / 51.8 / 51.3 / 52.1 | 7.1 / 7.1 / 6.3 / 8.2 | 7.1 / 7.0 / 6.5 / 8.3 |
| post-read - link POST start | 262.3 / 235.0 / 202.0 / 481.0 | 246.7 / 228.5 / 177.0 / 350.0 | 0.9 / 1.0 / 0.0 / 1.0 |
| post-read - link POST end | 1.3 / 1.0 / 1.0 / 2.0 | 1.3 / 1.0 / 1.0 / 2.0 | -231.7 / -224.5 / -286.0 / -197.0 |
| share_gap | 50.2 / 50.2 / 50.1 / 50.2 | 50.2 / 50.2 / 50.1 / 50.2 | 50.2 / 50.2 / 50.1 / 50.3 |

| Variant | n | Second race | Users candidates (count: samples) | My-files candidates | Ownership reads (count: samples) | Pre/post counts | Pause ≥250 ms nominal | Post-read before URL POST |
|---|---|---|---|---|---|---|---|---|
| BASE | 12 | 3 | {1: 12} | {1: 12} | {2: 12} | {'1/1': 12} | 0 | 0 |
| V1 | 12 | 1 | {6: 12} | {6: 12} | {2: 12} | {'1/1': 12} | 0 | 0 |
| V2 | 12 | 2 | {6: 12} | {6: 12} | {2: 12} | {'1/1': 12} | 0 | 0 |

### Per-publish measurement and trace flags

| Variant | Bytes | Round | warm | checkName | upload | share | warm publish | cold publish | revoke | Race | Pre/post reads | Reread gaps (ms) | Pause ≥250ms | Pre-read offset | Post-read offset | Before URL POST | Statuses |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BASE | 65536 | 1 | 1140.7 | 209.7 | 588.0 | 947.0 | 1795.2 | 2936.0 | 1316.3 | 0 | 1/1 | — | 0 | 1.1 | 250.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 2 | 1074.2 | 189.6 | 658.0 | 920.8 | 1818.9 | 2893.2 | 1312.5 | 0 | 1/1 | — | 0 | 1.9 | 195.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 3 | 1130.6 | 195.5 | 595.1 | 997.0 | 1838.0 | 2968.6 | 1396.5 | 0 | 1/1 | — | 0 | 1.6 | 286.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 4 | 1106.3 | 189.7 | 702.1 | 900.0 | 1842.4 | 2948.8 | 1411.0 | 0 | 1/1 | — | 0 | 5.5 | 201.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 5 | 1155.4 | 192.6 | 646.7 | 929.8 | 1819.6 | 2975.1 | 1279.2 | 0 | 1/1 | — | 0 | 5.9 | 240.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 6 | 1054.3 | 206.4 | 589.2 | 953.4 | 1799.5 | 2853.9 | 1334.0 | 0 | 1/1 | — | 0 | 2.1 | 253.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 7 | 1182.3 | 196.8 | 589.4 | 918.0 | 1754.6 | 2937.0 | 1384.2 | 0 | 1/1 | — | 0 | 5.0 | 205.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 8 | 1065.6 | 189.6 | 586.9 | 1033.2 | 1860.1 | 2925.8 | 1439.6 | 0 | 1/1 | — | 0 | 1.7 | 205.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 9 | 1042.8 | 204.8 | 608.5 | 1004.9 | 1868.6 | 2911.5 | 1372.2 | 0 | 1/1 | — | 0 | 1.9 | 281.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 10 | 1164.8 | 198.5 | 713.1 | 994.3 | 1956.3 | 3121.2 | 1419.8 | 0 | 1/1 | — | 0 | 1.4 | 280.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 11 | 1675.4 | 190.8 | 580.8 | 919.8 | 1742.0 | 3417.5 | 1341.7 | 1 | 1/1 | — | 0 | 1.2 | 223.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 65536 | 12 | 1721.1 | 197.1 | 575.6 | 1026.0 | 1849.1 | 3570.3 | 1345.5 | 1 | 1/1 | — | 0 | 1.8 | 242.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 1 | 1265.7 | 208.0 | 2675.0 | 1044.5 | 3979.0 | 5244.8 | 1310.1 | 0 | 1/1 | — | 0 | 1.8 | 300.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 2 | 1070.1 | 197.9 | 2182.9 | 930.3 | 3362.5 | 4432.7 | 1418.4 | 0 | 1/1 | — | 0 | 1.6 | 223.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 3 | 1106.9 | 210.9 | 2160.1 | 957.4 | 3379.7 | 4486.7 | 1387.8 | 0 | 1/1 | — | 0 | 1.2 | 241.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 4 | 1708.0 | 294.5 | 3038.4 | 1538.1 | 4922.4 | 6630.4 | 2204.7 | 1 | 1/1 | — | 0 | 1.3 | 481.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 5 | 1669.9 | 202.8 | 2071.7 | 937.9 | 3263.7 | 4933.6 | 1345.7 | 1 | 1/1 | — | 0 | 1.5 | 232.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 6 | 1631.0 | 201.0 | 2394.8 | 949.7 | 3596.8 | 5227.9 | 1352.0 | 1 | 1/1 | — | 0 | 1.8 | 223.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 7 | 1087.2 | 187.2 | 2072.2 | 897.9 | 3208.6 | 4295.9 | 1422.8 | 0 | 1/1 | — | 0 | 1.2 | 202.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 8 | 1140.3 | 192.2 | 2234.8 | 927.3 | 3405.5 | 4545.9 | 1347.2 | 0 | 1/1 | — | 0 | 1.7 | 204.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 9 | 1195.7 | 201.8 | 2207.4 | 980.4 | 3440.7 | 4636.5 | 1326.9 | 0 | 1/1 | — | 0 | 1.9 | 270.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 10 | 1078.2 | 202.8 | 2049.1 | 932.6 | 3235.8 | 4314.1 | 1413.3 | 0 | 1/1 | — | 0 | 1.1 | 238.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 11 | 1081.7 | 193.8 | 2060.5 | 1059.6 | 3365.1 | 4447.0 | 1413.8 | 0 | 1/1 | — | 0 | 1.8 | 305.0 | 0 | absent / uploaded / shared / revoked |
| BASE | 360000 | 12 | 1135.3 | 201.7 | 2209.9 | 939.6 | 3402.7 | 4538.1 | 1281.4 | 0 | 1/1 | — | 0 | 1.2 | 229.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 1 | 905.5 | 198.3 | 598.1 | 919.6 | 1766.4 | 2672.1 | 1413.4 | 0 | 1/1 | — | 0 | -42.9 | 240.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 2 | 926.1 | 198.1 | 687.0 | 864.3 | 1799.9 | 2726.0 | 1370.4 | 0 | 1/1 | — | 0 | -42.5 | 195.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 3 | 1006.9 | 212.3 | 599.3 | 969.6 | 1831.6 | 2838.6 | 1395.5 | 0 | 1/1 | — | 0 | -43.6 | 291.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 4 | 929.3 | 201.1 | 578.4 | 998.6 | 1828.6 | 2758.0 | 1358.7 | 0 | 1/1 | — | 0 | -43.5 | 299.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 5 | 967.0 | 197.7 | 600.8 | 917.1 | 1766.0 | 2733.1 | 1363.3 | 0 | 1/1 | — | 0 | -42.9 | 234.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 6 | 905.7 | 199.4 | 676.0 | 980.6 | 1906.5 | 2812.3 | 1358.3 | 0 | 1/1 | — | 0 | -43.2 | 328.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 7 | 903.5 | 189.0 | 624.5 | 899.9 | 1763.8 | 2667.4 | 1366.9 | 0 | 1/1 | — | 0 | -42.7 | 201.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 8 | 950.6 | 205.2 | 583.1 | 892.8 | 1731.6 | 2682.3 | 1356.5 | 0 | 1/1 | — | 0 | -42.8 | 219.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 9 | 908.7 | 194.7 | 592.3 | 898.8 | 1736.2 | 2645.1 | 1294.2 | 0 | 1/1 | — | 0 | -43.2 | 229.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 10 | 906.9 | 196.7 | 569.1 | 969.2 | 1785.4 | 2692.3 | 1354.4 | 0 | 1/1 | — | 0 | -42.5 | 310.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 11 | 970.6 | 221.3 | 627.3 | 894.9 | 1794.0 | 2764.7 | 1454.8 | 0 | 1/1 | — | 0 | -42.2 | 225.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 65536 | 12 | 1161.1 | 257.4 | 762.9 | 1410.7 | 2481.5 | 3642.7 | 2051.0 | 1 | 1/1 | — | 0 | -43.5 | 468.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 1 | 1027.0 | 193.5 | 2057.4 | 860.8 | 3163.1 | 4190.2 | 1422.5 | 0 | 1/1 | — | 0 | -43.2 | 191.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 2 | 1034.6 | 235.6 | 2220.0 | 870.8 | 3377.7 | 4412.5 | 1305.6 | 0 | 1/1 | — | 0 | -43.6 | 219.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 3 | 947.0 | 202.6 | 2097.6 | 1060.2 | 3411.7 | 4358.8 | 1321.7 | 0 | 1/1 | — | 0 | -42.9 | 350.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 4 | 954.3 | 201.5 | 2407.6 | 989.8 | 3650.3 | 4604.7 | 1414.7 | 0 | 1/1 | — | 0 | -43.9 | 321.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 5 | 1337.1 | 257.9 | 2016.8 | 898.3 | 3224.4 | 4561.5 | 1451.0 | 1 | 1/1 | — | 0 | -43.2 | 249.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 6 | 913.9 | 192.7 | 2036.7 | 906.1 | 3186.9 | 4100.9 | 1364.1 | 0 | 1/1 | — | 0 | -43.7 | 234.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 7 | 954.6 | 206.6 | 1979.4 | 950.9 | 3188.4 | 4143.1 | 1318.9 | 0 | 1/1 | — | 0 | -43.4 | 288.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 8 | 915.1 | 203.8 | 2265.0 | 836.3 | 3356.3 | 4271.5 | 1422.5 | 0 | 1/1 | — | 0 | -43.0 | 177.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 9 | 924.6 | 213.3 | 1918.7 | 867.5 | 3050.8 | 3975.5 | 1364.5 | 0 | 1/1 | — | 0 | -41.9 | 196.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 10 | 939.8 | 232.6 | 2070.2 | 991.0 | 3345.0 | 4284.8 | 1303.7 | 0 | 1/1 | — | 0 | -42.6 | 301.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 11 | 974.6 | 199.6 | 2021.7 | 882.8 | 3155.4 | 4130.1 | 1493.3 | 0 | 1/1 | — | 0 | -42.8 | 223.0 | 0 | absent / uploaded / shared / revoked |
| V1 | 360000 | 12 | 930.3 | 199.8 | 2003.8 | 883.7 | 3138.6 | 4069.0 | 1383.4 | 0 | 1/1 | — | 0 | -43.1 | 211.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 1 | 960.4 | 187.1 | 581.6 | 677.1 | 1496.2 | 2456.7 | 1263.5 | 0 | 1/1 | — | 0 | -43.2 | 0.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 2 | 934.1 | 210.2 | 614.3 | 829.9 | 1704.8 | 2639.0 | 1347.8 | 0 | 1/1 | — | 0 | -42.6 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 3 | 929.3 | 187.1 | 705.6 | 697.9 | 1641.1 | 2570.5 | 1342.5 | 0 | 1/1 | — | 0 | -43.0 | 0.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 4 | 1028.9 | 208.1 | 724.3 | 678.4 | 1661.3 | 2690.2 | 1396.1 | 0 | 1/1 | — | 0 | -43.0 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 5 | 927.6 | 200.9 | 614.2 | 670.7 | 1536.3 | 2464.0 | 1308.4 | 0 | 1/1 | — | 0 | -43.4 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 6 | 987.9 | 266.7 | 575.6 | 656.6 | 1549.5 | 2537.5 | 1376.5 | 0 | 1/1 | — | 0 | -43.4 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 7 | 929.5 | 211.5 | 596.8 | 669.2 | 1527.9 | 2457.4 | 1372.7 | 0 | 1/1 | — | 0 | -43.0 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 8 | 924.2 | 193.4 | 572.1 | 733.3 | 1549.3 | 2473.5 | 1335.8 | 0 | 1/1 | — | 0 | -42.8 | 0.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 9 | 925.4 | 207.8 | 633.7 | 724.8 | 1616.8 | 2542.2 | 1302.8 | 0 | 1/1 | — | 0 | -44.9 | 0.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 10 | 958.8 | 215.5 | 581.4 | 672.9 | 1520.3 | 2479.2 | 1299.4 | 0 | 1/1 | — | 0 | -43.2 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 11 | 955.4 | 204.0 | 589.2 | 661.1 | 1504.9 | 2460.4 | 1319.5 | 0 | 1/1 | — | 0 | -43.8 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 65536 | 12 | 925.7 | 202.4 | 852.8 | 696.0 | 1801.5 | 2727.3 | 1342.8 | 0 | 1/1 | — | 0 | -43.2 | 0.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 1 | 919.6 | 199.2 | 2009.9 | 690.1 | 2950.7 | 3870.4 | 1338.3 | 0 | 1/1 | — | 0 | -43.7 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 2 | 927.7 | 202.3 | 2002.0 | 665.8 | 2921.4 | 3849.2 | 1405.7 | 0 | 1/1 | — | 0 | -43.6 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 3 | 906.1 | 201.4 | 1991.7 | 751.6 | 2996.1 | 3902.2 | 1379.0 | 0 | 1/1 | — | 0 | -43.6 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 4 | 931.2 | 199.1 | 2002.8 | 689.6 | 2942.8 | 3874.2 | 1368.0 | 0 | 1/1 | — | 0 | -43.6 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 5 | 1291.2 | 274.4 | 2108.6 | 646.7 | 3081.0 | 4372.2 | 1300.4 | 1 | 1/1 | — | 0 | -43.6 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 6 | 917.5 | 189.2 | 1973.6 | 668.9 | 2883.0 | 3800.6 | 1555.5 | 0 | 1/1 | — | 0 | -41.9 | 0.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 7 | 935.7 | 214.6 | 2042.4 | 675.1 | 2983.3 | 3919.1 | 1429.5 | 0 | 1/1 | — | 0 | -43.5 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 8 | 920.4 | 209.5 | 2136.9 | 665.9 | 3063.5 | 3984.0 | 1466.4 | 0 | 1/1 | — | 0 | -42.6 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 9 | 896.9 | 208.1 | 2059.4 | 693.7 | 3012.4 | 3909.3 | 1360.6 | 0 | 1/1 | — | 0 | -42.8 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 10 | 941.1 | 197.5 | 2023.8 | 710.8 | 2983.5 | 3924.6 | 1535.6 | 0 | 1/1 | — | 0 | -43.0 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 11 | 1274.4 | 289.4 | 2065.4 | 691.2 | 3097.4 | 4371.8 | 1403.2 | 1 | 1/1 | — | 0 | -42.8 | 1.0 | 0 | absent / uploaded / shared / revoked |
| V2 | 360000 | 12 | 917.7 | 195.1 | 1990.1 | 718.5 | 2954.9 | 3872.7 | 1382.5 | 0 | 1/1 | — | 0 | -42.8 | 1.0 | 0 | absent / uploaded / shared / revoked |

## Findings and evidence

- No failed publishes; all links revoked.
- 6827 trace records validated against strict metadata field and path allowlists. No response bodies or headers are retained.
- Initial SSH without the pinned identity was refused; corrected to documented pinned BatchMode SSH. Offline source version invocation initially failed (missing tsconfig path aliases); copied the existing tsconfig and confirmed all three version invocations succeed with no HTTP trace. No live request was made in either failed attempt.

- d69 quiet lease waited for the preceding corpus/sanitizer worker; no concurrent measurement was started. Quiet acquired 05:54:55 UTC (load 0.91 / 1.23 / 1.49), Proton acquired 05:54:56. Both heartbeat at 05:58:11; both released with `--verified-clean` at 06:01:08 UTC, and both statuses subsequently showed free. No desktop lock needed for helper-only work. Initial block load (at launch) 1.47 / 1.35 / 1.53; mean over 72 publishes 1.19 / 1.27 / 1.46 (ranges 0.77–2.10 / 1.08–1.48 / 1.36–1.57). End load 1.31 / 1.22 / 1.40. Four CPUs. Load was higher than the prior baseline but below CPU count.
- Actual resolved session D-Bus socket `/run/user/1000/bus` is 18 UTF-8 bytes, verified as a socket before source launch. No put.gd resident or put.gd session socket in this helper-only experiment.
- Cleanup verified every publish's name/upload/share/revoke status and absence of owned processes. Local synthetic payload files and the isolated helper-data directory were removed. The 72 synthetic uploaded files remain in the isolated lab destination by design, with all 72 links revoked. No existing objects or account settings changed.
- Evidence remains in private d69 scratch directory `/home/patrick/work/hb.LpbDmJ`: the three source copies, symlinks to the common pre-provisioned dependencies (read-only use), `benchmark.py`, `trace.ts`, `summary.jsonl`, 72 sanitized per-publish trace files, `compiled-hashes.txt`, `source-hashes.txt` and the report parser. No session data, capability URLs, account identities, actual remote file names or local synthetic payloads retained there. Lease release receipts are under `~/putgd-lab/locks/history/2026-12-08T06-01-08Z-{proton,quiet}-release.json`.

## Interpretation

- **V1's connection change is supported by the trace and timing.** The first users/my-files GETs now start roughly 5/9 ms after addresses instead of 516–550 ms; all 48 V1/V2 warm-ups sent those GETs on six connections versus one per BASE warm-up. Spawn-to-warm paired V1−BASE means are −256.0 ms (all 12 negative, −704.8 to −115.0) at 64 KiB and −276.4 ms (all 12 negative, −753.7 to −35.4) at 360 KB. The second race occurred 5/24 BASE, 2/24 V1 and 2/24 V2; this variation contributes to the cold timing spread.
- **V1's pre-link read overlaps approximately 44–46 ms of the 50 ms gap.** It starts ~7 ms after the upload answer (~43 ms before the share dispatch), versus ~52 ms after upload answer on BASE (~2 ms after share dispatch). For the 64 KiB share RPC, paired mean +6.0 ms, median −25.0 ms (−140.4 to +384.7): the final V1 pair has a slow share and revoke, so a mean share saving is not established in that cell. For 360 KB the paired share mean −91.4 ms, median −57.7 ms (−548.3 to +102.9); observed variation is larger than the intended overlap. No reread or added pause in any cell.
- **V2's post-link overlap is supported directly by the trace.** The second ownership read starts 0–1 ms after the create-link POST starts, in no case earlier by request order, rather than waiting for the response (BASE/V1 ~238–270 ms after POST dispatch). V2−V1 share RPC is faster in every one of 24 same-round pairs: 64 KiB mean −270.7 ms (−714.7 to −34.3), 360 KB mean −227.5 ms (−308.6 to −165.2). Exactly two ownership reads (one pre-link, one post-link) per publish in all variants; no 250 ms reread pause observed. This sample validates observed timing/order and statuses, not the absence of rare ownership races.
- **End-to-end source publish:** V1−BASE cold means −235.4 ms at 64 KiB and −552.6 ms at 360 KB; V2−V1 means −261.4 ms and −287.7 ms respectively. V2−BASE observed cold means −496.7 ms and −840.2 ms. V2's warm publish is faster than V1 in every pair, averaging −256.8/−281.5 ms. V1's 360 KB upload mean also happened to be 188.5 ms lower than BASE; this is not a demonstrated causal effect of ownership overlap. BASE round 4 at 360 KB had a slow service path across multiple stages; all samples are included. Do not treat the total differences as isolated estimates of the code changes alone. This benchmark does not measure packaged runtime startup or graphical acceptance.
