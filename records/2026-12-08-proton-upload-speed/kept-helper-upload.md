# Kept-helper upload measurement

Measured 2026-12-08 on d69. All durations in milliseconds; summaries are **mean / median / min / max**. F starts a fresh helper for Y; K keeps X’s helper. Every arm first uploads X=3,000,000 bytes. Rounds alternate F,K then K,F. Y starts with warm after the specified pause from X’s share answer, followed by checkName, upload with linkFollows and X’s transferHostHint, share, revoke. Helpers receive EOF and exit themselves.


## Verdict

**The run cannot tell whether a modest kept-helper penalty exists.** It does not reproduce a consistent slowdown: with the required 10-second pause, paired median K−F is **+483.2 ms at 3 MB** and **−24.6 ms at 5 MB**, with K slower in 10/16 and 8/16 rounds. Both arms have large transfer outliers. The descriptive paired-median intervals span −2.90 to +5.21 s and −6.73 to +3.43 s respectively; these data cannot exclude the earlier apparent penalties of approximately 0.7 s and 2.1 s. Calling those penalties established, or claiming this run proves zero penalty, would go beyond the measurements.

The uncertainty is overwhelmingly in the **storage POST**, not draft creation, verification, allocation or commit. At 3 MB its paired median difference is +315 ms (individual paired differences −13.867 to +14.174 s). At 5 MB POST #1 has paired median −175 ms and POST #2 +111.5 ms. Their duration differences have ranges −16.289 to +22.246 s and −3.965 to +4.583 s. A reused helper alone therefore does not explain the long uploads: fresh Y also reaches 29.05 s, while kept Y reaches 26.49 s. The 60-second block likewise splits 4/8 on which arm is slower; paired median +521 ms, with much wider uncertainty.

### Suspected mechanisms

1. **Stale socket requiring detection and reconnect: not observed.** In every 10-second K sample, Y really uses the storage connection opened for X: zero new storage connects for the one-block Y, one for the two-block Y. There are no additional storage POST attempts or failed storage fetches. At 3 MB the speculative GET itself is faster on K (median 211.5 versus 539 ms; paired median −329 ms), not stalled waiting for a dead socket. At 60 seconds the old storage connection is already closed before Y in **8/8 K samples**: close occurs **29,999.96–30,001.49 ms after X’s storage POST response headers**. Y opens two new sockets in both F and K. This excludes the proposed stale-detection/reconnect sequence in these samples. It does not exclude transient packet loss or service stalls on an otherwise live connection.

   **Cold congestion window: present, without an established penalty.** In 10-second K samples the first socket sample at/after storage POST dispatch has cwnd 10 in 9/16 one-block samples and 24/32 two-block flows; the other sampled values are 20 or 21, already growing within a sampling interval. Fresh two-block flows all initially sample cwnd 10. Thus an idle old socket does not retain its previous large window, but a newly opened socket starts small too. This does not demonstrate that discarding the old socket would improve the upload.

2. **Mixed old/new flows at two blocks: confirmed; harmful effect not established.** In every 10-second K sample, acknowledgement growth shows the old socket carrying about 4.19–4.20 MB of encrypted wire data during Y and the newly opened socket about 0.81 MB. This identifies the full 4 MiB block on the old socket and the remainder on the new one, by byte volume rather than an exposed fetch-to-fd identifier. F opens both sockets during Y. The two storage POSTs are concurrent or close together; there is no early GET at 5 MB. The mixed pattern sometimes accompanies a slower small POST, but the full-block paired median and the complete upload paired median are slightly faster for K. The earlier deliberately early-opened 8 MiB result is therefore not reproduced as a consistent kept-helper regression here.

### What would settle the remaining question

A larger, fixed-size interleaved campaign needs enough precision to exclude the original 0.7 s / 2.1 s effects; this run’s intervals are too broad. A more discriminating helper experiment would keep the same signed-in account and API connection and change **only** the storage pool for Y: existing pool versus connections opened together for that upload, with no speculative early connection for a multi-block file. That would separate storage reuse from API backend selection and process-local cache differences. Request-to-socket identity and payload-free packet/TCP timing would distinguish handshake, idle restart and unequal block progression. This is a hypothesis for another implementer to test, **not a demonstrated fix or a source change made here**.

## TCP observations and limits

ss samples include genuine retransmissions in both arms. At 10 seconds the sampled per-flow retransmission growth (min / median / max) was 1 / 364 / 454 for 3 MB F and 0 / 6.5 / 525 for K; at 5 MB it was 0 / 10 / 282 for F and 0 / 6 / 263 for K. At 60 seconds it was 0 / 6.5 / 732 for F and 0 / 9.5 / 646 for K. For an old socket these are differences between its first sample at/after POST dispatch and last sample before upload answer; for a new socket they include its sampled lifetime from open, including TLS. They are sampled counter changes, not exact per-request retransmission counts. Fast uploads can also have many retransmits, so no causal packet-loss explanation is claimed. Per-flow samples and derived summaries are retained in `flows.json` and `analysis.json`.

All 208 storage POSTs and 32 speculative GETs reached response headers; no storage fetch promise rejected, and no extra storage POST attempt occurred in any X or Y. API HTTP/2 fallback occurred in the 60-second block’s round 1 K helper during X’s share (7.30 s); that helper’s Y API requests therefore used ordinary fetch. This sample is retained. No direct-fetch API fallback appears during Y in either required 10-second block. HTTP status codes and on-wire resets were not added to the unchanged trace; “no failed fetch” means no rejected fetch promise, not a claim that every response code or TCP packet was inspected.

Exact first-file-byte acknowledgement time was not measured: the sampler includes TLS bytes and concurrent requests. No such timing is estimated in this report.

## Upload stage


## 3,000,000 bytes, 10 s pause

| Y bytes | Pause s | Arm | n | Dispatch → answer |
|---:|---:|---|---:|---|
| 3000000 | 10 | F | 16 | 5481.3 / 3095.0 / 2926.8 / 17015.4 |
| 3000000 | 10 | K | 16 | 5772.2 / 3669.8 / 2774.3 / 17070.9 |

**3,000,000 bytes, 10 s:** paired K−F 290.9 / 483.2 / -13994.4 / 14118.9; K slower 10/16. Descriptive 95% percentile bootstrap interval for the paired median: -2901.3 to 5213.6 ms (20,000 paired resamples; seed 1208). This interval does not model changing network conditions.

| Round | F upload | K upload | K−F | F storage POSTs | K storage POSTs |
|---:|---:|---:|---:|---|---|
| 1 | 17015.4 | 3021.0 | -13994.4 | 15969 | 2102 |
| 2 | 13645.0 | 2936.1 | -10709.0 | 12480 | 2027 |
| 3 | 3173.4 | 2931.3 | -242.0 | 2033 | 1917 |
| 4 | 2926.8 | 3387.3 | 460.6 | 1908 | 2456 |
| 5 | 2952.0 | 17070.9 | 14118.9 | 1937 | 16111 |
| 6 | 3183.6 | 3158.3 | -25.4 | 2104 | 2044 |
| 7 | 3026.9 | 3078.6 | 51.6 | 1984 | 2079 |
| 8 | 10200.7 | 2774.3 | -7426.4 | 9235 | 1915 |
| 9 | 3052.2 | 11896.6 | 8844.4 | 2076 | 10965 |
| 10 | 10055.0 | 3791.9 | -6263.1 | 9084 | 2711 |
| 11 | 3137.8 | 3643.7 | 505.9 | 2188 | 2653 |
| 12 | 3027.0 | 3695.8 | 668.7 | 1946 | 2111 |
| 13 | 3037.3 | 3745.1 | 707.9 | 2032 | 2789 |
| 14 | 2945.5 | 9845.8 | 6900.4 | 1987 | 8959 |
| 15 | 2933.2 | 8146.8 | 5213.6 | 1940 | 7010 |
| 16 | 3388.9 | 9232.2 | 5843.4 | 2446 | 8307 |

### Inner requests

Each repeated path is numbered in dispatch order. Concurrent POSTs can start in the same millisecond; their durations must not be added. API stream durations end at response body end; fetch durations end at response headers. Each cell reports mean / median / min / max. Optional second block-allocation requests are paired only where both arms made them.

| Request | F n | F duration | K n | K duration | paired n | K−F duration | K slower |
|---|---:|---|---:|---|---:|---|---:|
| API GET /core/v4/auth/modulus #1 | 16 | 157.9 / 156.5 / 143.0 / 175.0 | 16 | 158.1 / 155.5 / 141.0 / 219.0 | 16 | 0.2 / -0.5 / -32.0 / 44.0 | 6 |
| API GET /drive/v2/volumes/:id/links/:id/revisions/:id/verification #1 | 16 | 184.6 / 165.0 / 144.0 / 357.0 | 16 | 164.9 / 159.5 / 147.0 / 255.0 | 16 | -19.8 / -7.0 / -195.0 / 91.0 | 6 |
| API POST /drive/blocks #1 | 16 | 200.2 / 191.5 / 167.0 / 277.0 | 16 | 219.1 / 189.5 / 157.0 / 424.0 | 16 | 18.8 / -4.5 / -37.0 / 214.0 | 7 |
| API POST /drive/v2/volumes/:id/files #1 | 16 | 205.9 / 201.5 / 177.0 / 264.0 | 16 | 216.1 / 210.5 / 181.0 / 363.0 | 16 | 10.2 / 13.5 / -52.0 / 151.0 | 10 |
| API PUT /drive/v2/volumes/:id/files/:id/revisions/:id #1 | 16 | 244.9 / 242.0 / 198.0 / 323.0 | 16 | 261.3 / 225.5 / 206.0 / 480.0 | 16 | 16.4 / -10.0 / -71.0 / 186.0 | 7 |
| storage GET / #1 | 16 | 575.2 / 539.0 / 480.0 / 772.0 | 16 | 213.3 / 211.5 / 191.0 / 253.0 | 16 | -361.9 / -329.0 / -575.0 / -253.0 | 0 |
| storage POST /storage/blocks #1 | 16 | 4459.3 / 2054.5 / 1908.0 / 15969.0 | 16 | 4759.8 / 2554.5 / 1915.0 / 16111.0 | 16 | 300.4 / 315.0 / -13867.0 / 14174.0 | 10 |

Request dispatch offsets from upload dispatch:

| Request | F start offset | K start offset |
|---|---|---|
| API GET /core/v4/auth/modulus #1 | 891.1 / 874.9 / 815.4 / 1076.1 | 856.1 / 814.3 / 761.5 / 1206.2 |
| API GET /drive/v2/volumes/:id/links/:id/revisions/:id/verification #1 | 261.1 / 257.8 / 230.4 / 320.1 | 245.5 / 239.1 / 215.5 / 392.2 |
| API POST /drive/blocks #1 | 560.9 / 541.9 / 491.4 / 782.1 | 519.0 / 506.4 / 466.5 / 757.2 |
| API POST /drive/v2/volumes/:id/files #1 | 53.4 / 53.6 / 51.4 / 56.5 | 28.2 / 27.5 / 27.0 / 32.5 |
| API PUT /drive/v2/volumes/:id/files/:id/revisions/:id #1 | 5232.9 / 2853.7 / 2613.6 / 16775.0 | 5507.8 / 3285.8 / 2565.5 / 16840.3 |
| storage GET / #1 | 21.7 / 21.6 / 20.6 / 23.1 | 18.3 / 17.7 / 17.0 / 22.5 |
| storage POST /storage/blocks #1 | 766.6 / 751.4 / 686.4 / 955.1 | 743.8 / 701.2 / 645.5 / 1096.2 |

### Connections

| Arm | New storage connects during Y (count: samples) | Existing storage flows during Y | New connect offset from first storage POST |
|---|---|---|---|
| F | {1: 16} | {0: 16} | -688.4 / -668.5 / -865.3 / -607.2 |
| K | {0: 16} | {1: 16} | — |


## 5,000,000 bytes, 10 s pause

| Y bytes | Pause s | Arm | n | Dispatch → answer |
|---:|---:|---|---:|---|
| 5000000 | 10 | F | 16 | 9831.6 / 6262.3 / 3535.0 / 29047.7 |
| 5000000 | 10 | K | 16 | 9533.9 / 6675.2 / 3328.5 / 26485.9 |

**5,000,000 bytes, 10 s:** paired K−F -297.8 / -24.6 / -13640.6 / 22228.9; K slower 8/16. Descriptive 95% percentile bootstrap interval for the paired median: -6727.9 to 3426.3 ms (20,000 paired resamples; seed 1208). This interval does not model changing network conditions.

| Round | F upload | K upload | K−F | F storage POSTs | K storage POSTs |
|---:|---:|---:|---:|---|---|
| 1 | 4257.0 | 26485.9 | 22228.9 | 3278, 2069 | 25524, 1856 |
| 2 | 11415.9 | 17968.8 | 6552.9 | 10465, 1752 | 16763, 5880 |
| 3 | 19548.1 | 7559.0 | -11989.1 | 18511, 1860 | 2222, 6443 |
| 4 | 29047.7 | 23951.1 | -5096.5 | 27962, 1803 | 23010, 1634 |
| 5 | 3535.0 | 3574.3 | 39.3 | 2581, 2038 | 2581, 2014 |
| 6 | 20136.6 | 6496.1 | -13640.6 | 18940, 5960 | 5499, 1995 |
| 7 | 10056.4 | 3328.5 | -6727.9 | 8407, 3618 | 2330, 2197 |
| 8 | 4191.2 | 6854.3 | 2663.0 | 3188, 1945 | 3373, 5796 |
| 9 | 4378.1 | 14407.7 | 10029.6 | 3325, 1612 | 13445, 1873 |
| 10 | 4281.3 | 13222.6 | 8941.4 | 3312, 2026 | 12297, 1685 |
| 11 | 3656.4 | 4266.7 | 610.3 | 2644, 1700 | 3321, 1947 |
| 12 | 3799.0 | 3710.4 | -88.6 | 2749, 2064 | 2399, 2569 |
| 13 | 4012.7 | 7439.0 | 3426.3 | 2952, 2054 | 3682, 6416 |
| 14 | 15278.8 | 3675.6 | -11603.1 | 14337, 3122 | 2620, 2460 |
| 15 | 11565.3 | 4358.6 | -7206.8 | 10496, 1640 | 3037, 3207 |
| 16 | 8146.6 | 5243.2 | -2903.4 | 2717, 6967 | 2253, 4221 |

### Inner requests

Each repeated path is numbered in dispatch order. Concurrent POSTs can start in the same millisecond; their durations must not be added. API stream durations end at response body end; fetch durations end at response headers. Each cell reports mean / median / min / max. Optional second block-allocation requests are paired only where both arms made them.

| Request | F n | F duration | K n | K duration | paired n | K−F duration | K slower |
|---|---:|---|---:|---|---:|---|---:|
| API GET /drive/v2/volumes/:id/links/:id/revisions/:id/verification #1 | 16 | 164.4 / 161.5 / 148.0 / 230.0 | 16 | 161.1 / 159.0 / 148.0 / 199.0 | 16 | -3.2 / 1.0 / -65.0 / 37.0 | 9 |
| API POST /drive/blocks #1 | 16 | 205.6 / 190.5 / 165.0 / 365.0 | 16 | 191.5 / 193.5 / 156.0 / 213.0 | 16 | -14.1 / -0.5 / -186.0 / 44.0 | 7 |
| API POST /drive/blocks #2 | 12 | 189.4 / 189.5 / 164.0 / 217.0 | 7 | 187.0 / 190.0 / 158.0 / 209.0 | 3 | -14.0 / -12.0 / -38.0 / 8.0 | 1 |
| API POST /drive/v2/volumes/:id/files #1 | 16 | 216.8 / 210.0 / 174.0 / 349.0 | 16 | 208.4 / 206.0 / 185.0 / 244.0 | 16 | -8.4 / -6.5 / -127.0 / 41.0 | 6 |
| API PUT /drive/v2/volumes/:id/files/:id/revisions/:id #1 | 16 | 237.8 / 226.5 / 180.0 / 434.0 | 16 | 232.4 / 215.0 / 184.0 / 425.0 | 16 | -5.4 / -22.0 / -234.0 / 241.0 | 5 |
| storage POST /storage/blocks #1 | 16 | 8491.5 / 3318.5 / 2581.0 / 27962.0 | 16 | 7772.2 / 3347.0 / 2222.0 / 25524.0 | 16 | -719.2 / -175.0 / -16289.0 / 22246.0 | 7 |
| storage POST /storage/blocks #2 | 16 | 2639.4 / 2032.0 / 1612.0 / 6967.0 | 16 | 3262.1 / 2328.5 / 1634.0 / 6443.0 | 16 | 622.7 / 111.5 / -3965.0 / 4583.0 | 8 |

Request dispatch offsets from upload dispatch:

| Request | F start offset | K start offset |
|---|---|---|
| API GET /drive/v2/volumes/:id/links/:id/revisions/:id/verification #1 | 282.1 / 274.0 / 240.2 / 423.5 | 247.9 / 244.6 / 223.7 / 282.8 |
| API POST /drive/blocks #1 | 600.0 / 577.2 / 533.4 / 830.5 | 554.1 / 552.6 / 516.6 / 609.8 |
| API POST /drive/blocks #2 | 773.2 / 757.9 / 730.2 / 856.8 | 738.6 / 737.6 / 708.9 / 770.0 |
| API POST /drive/v2/volumes/:id/files #1 | 63.6 / 62.8 / 61.4 / 69.6 | 38.3 / 38.0 / 36.9 / 42.6 |
| API PUT /drive/v2/volumes/:id/files/:id/revisions/:id #1 | 9590.1 / 6032.0 / 3348.4 / 28824.8 | 9298.8 / 6411.0 / 3125.1 / 26280.1 |
| storage POST /storage/blocks #1 | 813.9 / 781.0 / 729.2 / 1205.5 | 752.8 / 747.4 / 707.9 / 817.8 |
| storage POST /storage/blocks #2 | 959.0 / 953.4 / 800.6 / 1206.5 | 836.2 / 806.4 / 721.3 / 982.0 |

### Connections

| Arm | New storage connects during Y (count: samples) | Existing storage flows during Y | New connect offset from first storage POST |
|---|---|---|---|
| F | {2: 16} | {0: 16} | 105.5 / 61.8 / 27.5 / 221.5 |
| K | {1: 16} | {1: 16} | 88.0 / 3.9 / 1.4 / 247.4 |


## 5,000,000 bytes, 60 s pause

| Y bytes | Pause s | Arm | n | Dispatch → answer |
|---:|---:|---|---:|---|
| 5000000 | 60 | F | 8 | 11048.4 / 11724.5 / 3866.7 / 21751.4 |
| 5000000 | 60 | K | 8 | 9482.9 / 5947.2 / 3823.0 / 21187.5 |

**5,000,000 bytes, 60 s:** paired K−F -1565.5 / 521.0 / -17928.4 / 13953.6; K slower 4/8. Descriptive 95% percentile bootstrap interval for the paired median: -13354.4 to 9423.9 ms (20,000 paired resamples; seed 1208). This interval does not model changing network conditions.

| Round | F upload | K upload | K−F | F storage POSTs | K storage POSTs |
|---:|---:|---:|---:|---|---|
| 1 | 3934.2 | 17887.8 | 13953.6 | 2776, 2263 | 16825, 1822 |
| 2 | 13688.1 | 6074.8 | -7613.3 | 12692, 1892 | 4135, 1762 |
| 3 | 11685.4 | 12799.8 | 1114.5 | 10589, 1790 | 11828, 1961 |
| 4 | 11763.6 | 21187.5 | 9423.9 | 10725, 1647 | 20178, 7468 |
| 5 | 4227.4 | 4154.9 | -72.5 | 2565, 3129 | 3262, 2720 |
| 6 | 17470.6 | 4116.2 | -13354.4 | 16414, 3276 | 3116, 2500 |
| 7 | 21751.4 | 3823.0 | -17928.4 | 20694, 1763 | 2805, 1926 |
| 8 | 3866.7 | 5819.5 | 1952.8 | 2785, 1708 | 4818, 1848 |

### Inner requests

Each repeated path is numbered in dispatch order. Concurrent POSTs can start in the same millisecond; their durations must not be added. API stream durations end at response body end; fetch durations end at response headers. Each cell reports mean / median / min / max. Optional second block-allocation requests are paired only where both arms made them.

| Request | F n | F duration | K n | K duration | paired n | K−F duration | K slower |
|---|---:|---|---:|---|---:|---|---:|
| API GET /drive/v2/volumes/:id/links/:id/revisions/:id/verification #1 | 8 | 162.8 / 158.5 / 151.0 / 188.0 | 8 | 164.1 / 162.0 / 147.0 / 180.0 | 8 | 1.4 / 9.5 / -32.0 / 18.0 | 5 |
| API POST /drive/blocks #1 | 8 | 202.5 / 194.5 / 175.0 / 247.0 | 8 | 204.5 / 205.5 / 180.0 / 230.0 | 8 | 2.0 / 4.0 / -67.0 / 45.0 | 5 |
| API POST /drive/blocks #2 | 6 | 259.8 / 202.0 / 153.0 / 598.0 | 4 | 227.5 / 186.0 / 160.0 / 378.0 | 3 | -69.0 / -25.0 / -220.0 / 38.0 | 1 |
| API POST /drive/v2/volumes/:id/files #1 | 8 | 235.9 / 231.0 / 186.0 / 344.0 | 8 | 209.0 / 202.0 / 185.0 / 235.0 | 8 | -26.9 / -29.0 / -109.0 / 46.0 | 1 |
| API PUT /drive/v2/volumes/:id/files/:id/revisions/:id #1 | 8 | 234.0 / 238.0 / 198.0 / 269.0 | 8 | 328.1 / 209.5 / 195.0 / 1139.0 | 8 | 94.1 / -18.5 / -58.0 / 891.0 | 3 |
| storage POST /storage/blocks #1 | 8 | 9905.0 / 10657.0 / 2565.0 / 20694.0 | 8 | 8370.9 / 4476.5 / 2805.0 / 20178.0 | 8 | -1534.1 / 968.0 / -17889.0 / 14049.0 | 5 |
| storage POST /storage/blocks #2 | 8 | 2183.5 / 1841.0 / 1647.0 / 3276.0 | 8 | 2750.9 / 1943.5 / 1762.0 / 7468.0 | 8 | 567.4 / 5.0 / -776.0 / 5821.0 | 4 |

Request dispatch offsets from upload dispatch:

| Request | F start offset | K start offset |
|---|---|---|
| API GET /drive/v2/volumes/:id/links/:id/revisions/:id/verification #1 | 300.6 / 295.0 / 250.7 / 410.0 | 248.3 / 242.1 / 224.8 / 273.4 |
| API POST /drive/blocks #1 | 617.7 / 621.1 / 547.7 / 711.0 | 563.5 / 571.0 / 499.0 / 597.1 |
| API POST /drive/blocks #2 | 815.8 / 817.2 / 739.7 / 906.0 | 767.4 / 781.6 / 687.0 / 819.4 |
| API POST /drive/v2/volumes/:id/files #1 | 62.6 / 62.5 / 61.7 / 64.0 | 38.1 / 37.8 / 37.0 / 39.8 |
| API PUT /drive/v2/volumes/:id/files/:id/revisions/:id #1 | 10810.7 / 11501.3 / 3626.4 / 21508.5 | 9152.1 / 5271.8 / 3612.9 / 20955.8 |
| storage POST /storage/blocks #1 | 828.5 / 830.1 / 738.7 / 905.0 | 777.0 / 785.5 / 686.0 / 818.4 |
| storage POST /storage/blocks #2 | 1026.4 / 998.3 / 850.7 / 1426.9 | 892.7 / 826.9 / 769.8 / 1154.8 |

### Connections

| Arm | New storage connects during Y (count: samples) | Existing storage flows during Y | New connect offset from first storage POST |
|---|---|---|---|
| F | {2: 8} | {0: 8} | 134.8 / 70.1 / 33.9 / 602.9 |
| K | {2: 8} | {0: 8} | 95.6 / 50.2 / 34.3 / 382.3 |

## Evidence and method

The exact sanitized per-Y request start offsets, durations, fetch end results, connect offsets/fds, socket samples, final statuses and helper exit status are in [analysis.json](/home/patrick/work/put.gd-proton-speed/kept-evidence/analysis.json). Raw metadata traces are beside it: `.http` records HTTP starts/ends, `.tcp` records connect/close/shutdown only, `.ss` records TCP_INFO-style counters at approximately 0.25–0.30 s intervals. [rows.jsonl](/home/patrick/work/put.gd-proton-speed/kept-evidence/rows.jsonl) includes every X and Y RPC dispatch/answer and every helper exit. No account identifiers, account file names, session contents, payload bytes or links are recorded.

Read-only source: `/home/patrick/putgd-lab/proton-helper/src/build/dependencies/proton-runtime/build-source` on d69. Its runtime.ts and account.ts SHA-256 match `git show 9a327ea79:tools/proton/<file>`: runtime `9043956179f53cb0fbeea3ae631f55b34c1a0d2ae9327e78898f033c76394fa1`, account `d9c0803de37604c6e1a287a9590ac69fd27dbdcf4a933f2c17c9ff505be05018`. The existing bundled helper is SHA-256 `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b`. No reprovision or source changes were needed. Harness adapted from `/home/patrick/work/tmp/pbs.AEDdDe/helper.py`; trace.ts copied unchanged from there. Bun preload uses sanitized path allowlist and API/storage classes only.

Tracing: `strace -f -ttt -s 0 -e trace=connect,close,shutdown -o <private trace> <bun> --preload <trace.ts> <runtime.ts> --session`; no read/write/send/receive payload tracing. Socket sampling: `ss -tinpH`, filtered in memory to the helper PID before saving. Metadata trace writes and sampler are present in both arms.

The API IP is identified from the initial six HTTP/2 connects; other port-443 connects in each helper are the storage endpoint. All observed IPv4 endpoints were API `185.70.42.43` and storage `185.205.70.10`. Socket fd plus most recent preceding connect distinguishes reuse from fd recycling. A storage flow with connect time before Y and growing bytes_acked during Y proves actual X-connection reuse. With concurrent fetches, request-to-socket assignment is inferred from start times and bytes, not directly supplied by fetch.

First acknowledged file-byte timing was **not measured exactly**. ss is sampled, TLS headers are included in bytes_acked and two POSTs overlap at 5 MB. No packet capture or decrypted body was collected. The retained samples establish acknowledgement progression, cwnd and retransmission counts, not exact per-POST first-byte timestamps or one-way network attribution. connect/close/shutdown tracing cannot detect every on-wire TCP reset; no failed storage fetch or replacement/retry is observed where explicitly stated.

Operations: 160 publishes; clean=160; confirmed shared=160; confirmed revoked=160. Helper exits: 120, zero status=120.

## Failures, recovery and cleanup

- Initial SSH without the documented identity/pin was refused before any live request. All subsequent SSH/SCP used BatchMode, the documented workstation-only key and existing known-host pin. Nothing was provisioned or installed.
- The first workstation controller exited with status 143. The remote runner finished round 3 F, including revocation and normal helper exit, then stopped before the next arm. Resumed with a detached, receipt-bearing controller on d69, skipping only the five fully completed arms. No sample or in-flight mutation was interrupted, repeated or discarded. The amended harness and original controller logs are retained. This was infrastructure interruption, not a measured helper request failure.
- The first cleanup check rejected the assumption that the private helper data directory would be empty. The two payload files had already been removed. Metadata inspection found one owned regular 64-byte JSON file, the SDK-generated client identity (`getOrGenerateClientUid`); no content was printed. The corrected cleanup verified its type/size/owner, removed it and the private data directory, and recorded a receipt. Both cleanup scripts are retained. No helper was killed.
- This helper-only campaign starts no resident, private D-Bus daemon or GUI. Its socket preflight recorded `/run/user/1000/bus` as 18 UTF-8 bytes; observed nscd connects used `/var/run/nscd/socket` (20 bytes, absent). No harness runtime directory or `putgd/session.sock` was created.

Quiet/Proton lease blocks (UTC): 17:47:11/12–18:02:24; 18:02:51–18:20:22; 18:21:28–18:43:53. Every Proton hold was under 45 minutes. The remote controller heartbeated every three minutes and released quiet immediately after measurement, then Proton verified-clean. Release receipts report no leftover or blocking items. Final workstation status checks independently reported both free. No desktop lock was needed or taken, and no GUI was touched.

**Final totals: 160/160 publishes absent → uploaded → shared → revoked; 120/120 helper processes exited themselves with status 0; every recorded helper PID absent.** This comprises 128 publishes in the required two 16-round blocks and 32 publishes in the optional eight-round block. No unknown share, request failure, forced exit, unrevoked confirmed link or pending job remains.

On d69, `/home/patrick/work/tmp/kh.dQdWLp` retains 19,317,580 bytes (18.42 MiB at cleanup), consisting of metadata traces, sanitized RPC rows, harnesses, lease/progress logs, preflight and checksum/cleanup receipts. Local synthetic payloads and helper data are removed. The existing provisioned helper tree was used read-only and remains unchanged. All 160 synthetic uploaded objects remain in the isolated lab folder by design; their links are revoked. No repository edit, commit, push or GitHub activity occurred.

Local evidence is beside this report under `/home/patrick/work/put.gd-proton-speed/kept-evidence`. Verified all 377 entries in the remote SHA-256 restore index against the workstation copy before final handback; additional local analysis scripts/results are outside that raw index. Raw HTTP/TCP/socket files passed checks for URL strings and generated file names. Session contents, account names, account file names, tokens and share links were neither printed nor retained.
