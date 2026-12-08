# Slow-mode analysis of existing Proton traces

Analysis performed 2026-12-08. No new upload, service request, lab lease, repository edit or GitHub action was performed. The only network measurement was the explicitly permitted single address lookup for each storage hostname from d69.

## Storage-host answer

The retained kept-helper campaign has **208 storage POSTs across 160 publishes**, including every X and Y: **Frankfurt address group 55/204 slow (27.0%); Zurich address group 1/4 slow (25.0%)**. Both fast and slow requests use the Frankfurt address, so host identity does not explain the bimodality in this sample. The two-sided Fisher exact host test gives **p = 1.000**. Four Zurich requests are far too few to establish equal host performance; this does not disprove a host effect in other campaigns.

The premise of over 300 storage requests is not borne out by these files: 112 one-block publishes plus 48 two-block publishes give 112 + 96 = 208 POSTs. The earlier kept-helper report already counted 208, but its statement that every storage IP was 185.205.70.10 omitted three Zurich connects. This analysis reread all HTTP, TCP and socket files and mapped all 208 requests.

## Sources and reconstruction

Read the workstation reports `kept-helper-upload.md`, `realistic-sizes.md`, and `baseline.md`; the kept campaign scripts `run.py`, `trace.ts`, `report.py`, and `flows.py`; raw `.http`, `.tcp`, `.ss`, `rows.jsonl`, `analysis.json`, and `flows.json` in `kept-evidence/` (copies of d69 `~/work/tmp/kh.dQdWLp`). On d69, read the resident parsers/harness and evidence in `~/work/tmp/pr.EZhJjz` and `~/work/tmp/pf.KPsmHV`, and sanitized request traces in `~/work/hb.LpbDmJ`, `~/work/h2live`, `~/work/tmp/pbs.AEDdDe`. Remote analysis used `nice -n 15`; resident traces were streamed without emitting payload or account data. No account names, account file names, tokens or share links were encountered in the inspected material or retained extracts.

HTTP fetch duration is dispatch to response headers, not full operation or exact payload transfer time. Starts and ends match by per-helper request ID. Only storage POSTs inside each upload RPC are counted. Socket identity uses peer IP plus local port; connect time/fd establishes new versus reused. A flow must grow by more than 120 KiB acknowledged during the upload. For two blocks, the approximately 4.20 MB and 0.81 MB acknowledgement increments assign the large and small flows, respectively; request order assigns the 4 MiB block first. This assignment is inference from timing and volume, not an explicit fetch-to-socket identifier. Each upload used one observed storage IP, so host assignment does not depend on the two-flow ordering. Bytes below are plaintext block bytes inferred from the known payload size and 4 MiB split, not TLS wire bytes.

| Address group | Current DNS label | POSTs | Slow ≥5 s | Connects |
|---|---|---|---|---|
| 185.205.70.10 | fra-storage.proton.me | 204 | 55 | 173 |
| 176.119.200.8 | zrh-storage.proton.me | 4 | 1 | 3 |

One `socket.getaddrinfo` call per hostname from d69 returned these IPv4 addresses. Those are labels at analysis time, not proof of historic DNS state. No hostname or full upload answer was retained by the HTTP tracer: `hostHintMatched` is only a boolean. The earlier 70/30 hostname split therefore must not be substituted for this campaign’s observed 204/4 request split.

## Duration split and histogram

Use **slow ≥5,000 ms** throughout the kept and HTTP-level data. The dominant fast mass is 1–4 s and a broad slow tail extends to 28 s. There is a local low-density transition, not a clean empty gap: six requests occupy 4–5 s, six 5–6 s, and three 6–7 s. Thus 5 s is an operational cut through the valley, not proof of two discrete physical states. The adjacent observed durations are 4,818 and 5,149 ms. At cuts 4/5/6/7 s the slow counts are 62/56/50/47; the single slow Zurich request remains the same.

![Duration histogram](slow-mode-assets/histogram.png)

| Seconds [lo,hi) | Requests |
|---|---|
| 0–1 | 0 |
| 1–2 | 31 |
| 2–3 | 95 |
| 3–4 | 20 |
| 4–5 | 6 |
| 5–6 | 6 |
| 6–7 | 3 |
| 7–8 | 3 |
| 8–9 | 3 |
| 9–10 | 7 |
| 10–11 | 7 |
| 11–12 | 1 |
| 12–13 | 4 |
| 13–14 | 4 |
| 14–15 | 2 |
| 15–16 | 3 |
| 16–17 | 4 |
| 17–18 | 1 |
| 18–19 | 2 |
| 19–20 | 0 |
| 20–21 | 2 |
| 21–22 | 0 |
| 22–23 | 0 |
| 23–24 | 1 |
| 24–25 | 1 |
| 25–26 | 1 |
| 26–27 | 0 |
| 27–28 | 1 |
| 28–29 | 0 |

## Associations in kept-helper traces

| connection | Slow / requests |
|---|---|
| new | 45/176 (25.6%) |
| reused | 11/32 (34.4%) |

| blocks | Slow / requests |
|---|---|
| 1 | 28/112 (25.0%) |
| 2 | 28/96 (29.2%) |

| bytes | Slow / requests |
|---|---|
| 805696 | 7/48 (14.6%) |
| 3000000 | 28/112 (25.0%) |
| 4194304 | 21/48 (43.8%) |

Two-sided Fisher exact tests: new/reused p=0.386; one/two blocks p=0.533. These are descriptive request-level tests: paired X/Y and concurrent blocks are not statistically independent. No strong association is established by either comparison.

| Early retransmission increment | Slow | Fast | Slow / total |
|---|---|---|---|
| zero | 13 | 106 | 13/119 (10.9%) |
| positive | 43 | 46 | 43/89 (48.3%) |

An early positive retransmission increment aligns with slow requests (two-sided Fisher p=1.97e-09, exploratory). The increment runs from the last socket sample at/before dispatch to the first at/after dispatch+1 s; its upper boundary is sampled, typically up to about 0.3 s late. It is not an exact count in the first second of payload transmission and can include handshake/control bytes. When no pre-dispatch sample exists, the first post-dispatch sample is the baseline, so retransmissions before it are unobserved. Absent `ss` retrans fields are treated as zero. Early median increments are 0 fast and 1 slow. Exactly one early retransmission appears in 38 slow and 5 fast requests. Total sampled retransmissions have the opposite median: 155 fast versus 6 slow. Total loss count alone is therefore not a slow-mode explanation; high-throughput fast flows can retransmit many more segments.

| First sampled cwnd after dispatch | Slow | Fast |
|---|---|---|
| 7.0 | 1 | 0 |
| 8.0 | 3 | 0 |
| 10.0 | 47 | 136 |
| 20.0 | 4 | 14 |
| 21.0 | 1 | 0 |
| 23.0 | 0 | 1 |
| 32.0 | 0 | 1 |

These are first observed cwnds, not exact cwnds at request dispatch; the per-request sample offset is retained in the companion JSON. Most fast (136/152) and slow (47/56) requests first sample cwnd 10. A cold initial window alone does not separate the modes. Maximum sampled cwnd during a request has median 578 fast versus 48.5 slow; 28/56 slow and 3/152 fast never exceed 50. That aligns with sustained congestion-window limitation, but is measured during the outcome and is not an independent causal predictor.

Another upload in the same kept-helper run was in flight for **0/160** publishes: 0 slow/0 exposed POSTs versus 56 slow/208 unexposed POSTs. X and Y were serial. The 48 two-block uploads have concurrent/overlapping block requests; they are not another upload. These files cannot determine traffic from another device, host-wide uplink occupancy, queue occupancy, shaper state, packet-drop location, exact retransmission causes or per-server backend load. No such observation is claimed.

## Wall time across campaigns

![13 to 19 UTC](slow-mode-assets/time-13-19.png)

![All recorded campaigns](slow-mode-assets/time-day.png)

The requested 13:00–19:00 view contains the realistic resident campaign (17:02–17:40) and kept helper campaign (17:47–18:43). The small resident campaign actually ran 09:19–11:13 UTC, while the named earlier helper traces ran 04:20–08:44. Blank intervals are missing observations, not fast transfers. All named campaigns appear in the full-day companion plot. Small resident plots include 183 validated upload-RPC intervals; six successful operations have no uniquely validated pipe interval and are absent. Resident orange points are **upload RPC ≥6 s**, a latency proxy with roughly a second of API/local work; they must not be counted as directly measured slow storage POSTs.

Five-minute kept-helper bins below use request start time. Slow and fast coexist through the run rather than forming one isolated slow episode. Size, pauses, arm and time are confounded, and sparse bins cannot establish a periodic network fault.

| UTC start minute | Slow / POSTs |
|---|---|
| 17:45 | 2/10 (20.0%) |
| 17:50 | 3/22 (13.6%) |
| 17:55 | 6/21 (28.6%) |
| 18:00 | 9/20 (45.0%) |
| 18:05 | 8/25 (32.0%) |
| 18:10 | 9/26 (34.6%) |
| 18:15 | 4/34 (11.8%) |
| 18:20 | 2/9 (22.2%) |
| 18:25 | 3/12 (25.0%) |
| 18:30 | 5/9 (55.6%) |
| 18:35 | 4/11 (36.4%) |
| 18:40 | 1/9 (11.1%) |

## Shape of slow flows

The three representative flows show prolonged low acknowledgement rates rather than only a long silence followed by a normal-speed burst. The longest also has an initial plateau around 24 KiB for several seconds with cwnd falling to 1 and retransmission increments, compatible with timeout/backoff, followed by sustained slow transfer. This supports a mixed mechanism of early loss/recovery and continued small congestion window. It does not identify where the loss or limiting condition occurs. Samples include TLS/control bytes, are approximately 0.28 s apart, and cannot resolve brief stalls between samples.

### Example 1: 3000000-10-1-F-Y, block 1

185.205.70.10; new connection; 3,000,000 plaintext bytes; POST 15.969 s; start 17:47:30.749 UTC.

![Acknowledgement progression](slow-mode-assets/flow-1.png)

| Seconds from dispatch | Acknowledged bytes Δ | cwnd segments | Retransmissions Δ |
|---|---|---|---|
| 0.109 | 235 | 7 | 0 |
| 0.957 | 74283 | 10 | 0 |
| 1.803 | 165419 | 13 | 0 |
| 2.65 | 277915 | 16 | 0 |
| 3.498 | 410347 | 19 | 0 |
| 4.346 | 532811 | 17 | 1 |
| 5.192 | 689451 | 19 | 1 |
| 6.038 | 853211 | 21 | 1 |
| 6.885 | 1015547 | 17 | 2 |
| 7.733 | 1176459 | 22 | 2 |
| 8.579 | 1331675 | 22 | 2 |
| 9.426 | 1519643 | 24 | 2 |
| 10.274 | 1730395 | 27 | 2 |
| 11.122 | 1878491 | 22 | 12 |
| 11.968 | 2082123 | 26 | 12 |
| 12.816 | 2307115 | 27 | 12 |
| 13.662 | 2530683 | 28 | 12 |
| 14.511 | 2774187 | 32 | 12 |
| 15.357 | 3005749 | 34 | 12 |

### Example 2: 5000000-10-4-F-Y, block 1

185.205.70.10; new connection; 4,194,304 plaintext bytes; POST 27.962 s; start 18:08:12.562 UTC.

![Acknowledgement progression](slow-mode-assets/flow-2.png)

| Seconds from dispatch | Acknowledged bytes Δ | cwnd segments | Retransmissions Δ |
|---|---|---|---|
| 0.186 | 0 | 10 | 0 |
| 1.88 | 24297 | 10 | 1 |
| 3.573 | 24297 | 1 | 2 |
| 5.266 | 24297 | 1 | 2 |
| 6.959 | 193753 | 19 | 7 |
| 8.653 | 485673 | 18 | 8 |
| 10.347 | 821737 | 24 | 8 |
| 12.044 | 1250361 | 20 | 9 |
| 13.737 | 1683257 | 29 | 9 |
| 15.431 | 2178809 | 32 | 9 |
| 17.128 | 2560441 | 14 | 14 |
| 18.822 | 2829577 | 17 | 16 |
| 20.515 | 3067385 | 9 | 19 |
| 22.21 | 3263897 | 15 | 19 |
| 23.903 | 3555817 | 21 | 19 |
| 25.596 | 3869097 | 22 | 20 |
| 27.292 | 4198041 | 22 | 21 |

### Example 3: 3000000-10-5-K-Y, block 1

185.205.70.10; reused connection; 3,000,000 plaintext bytes; POST 16.111 s; start 17:52:17.496 UTC.

![Acknowledgement progression](slow-mode-assets/flow-3.png)

| Seconds from dispatch | Acknowledged bytes Δ | cwnd segments | Retransmissions Δ |
|---|---|---|---|
| 0.099 | 0 | 10 | 0 |
| 0.947 | 133856 | 19 | 0 |
| 1.794 | 309008 | 22 | 0 |
| 2.642 | 481312 | 20 | 1 |
| 3.489 | 656464 | 22 | 1 |
| 4.336 | 850128 | 23 | 1 |
| 5.183 | 1043792 | 19 | 3 |
| 6.03 | 1228912 | 24 | 3 |
| 6.876 | 1391248 | 19 | 4 |
| 7.723 | 1556432 | 15 | 5 |
| 8.569 | 1704528 | 19 | 5 |
| 9.417 | 1842656 | 17 | 7 |
| 10.264 | 2009264 | 20 | 7 |
| 11.113 | 2187264 | 22 | 7 |
| 11.96 | 2338208 | 12 | 9 |
| 12.806 | 2459248 | 15 | 9 |
| 13.654 | 2598800 | 18 | 9 |
| 14.502 | 2769680 | 21 | 9 |
| 15.349 | 2969040 | 24 | 9 |

## Resident-level and earlier helper evidence

Neither resident campaign records `connect`: direct streaming inspection found zero connect syscall records in 48 realistic and 111 small resident `app.strace` files. The trace selector includes read/write/fsync/fdatasync/pipe/clone/exec, not connect; TCP peers do not appear on the resident-helper pipes. Neither has HTTP storage request traces or socket samples. Therefore **host breakdown, new/reused TCP connection, per-block duration and retransmission/cwnd comparisons are unavailable**, even when helper-process reuse is known. No host is assigned from an earlier campaign or from DNS alone.

| Campaign | Operations / validated upload RPCs | Bytes | RPC ≥6 s / validated | Time UTC |
|---|---|---|---|---|
| realistic | 96 / 96 | 3000000, 4665128, 4666595, 4669067, 4673194, 4673605, 4677619, 4679089, 4682201, 4682353, 4686483, 4689332, 4692007, 4692296, 4693579, 4693755, 4694008, 4697138, 4697702, 4699429, 4702760, 4703549, 4704288, 4705313, 4708829, 5000000 | 31/96 | 17:02:45.558–17:40:47.902 |
| small | 189 / 183 | 10793, 65536, 360000 | 0/183 | 09:19:58.833–11:13:01.107 |

Small resident retained final evidence contains 189 successful operations (141 at 65,536 bytes, 24 at 360,000, 24 at 10,793). The pipe parser uniquely validates 183; the six unvalidated ones are retained as unknown, not failures or fast transfers. Pilots, failed startup attempts and explicitly contaminated reruns outside the final `evidence/` tree are not silently pooled into the campaign.

| Resident campaign / payload bytes | RPC ≥6 s / validated | Min / median / max RPC ms |
|---|---|---|
| realistic / 3000000 | 11/48 | 2981.7 / 3692.3 / 20524.0 |
| realistic / 4665128 | 1/1 | 16318.1 / 16318.1 / 16318.1 |
| realistic / 4666595 | 0/1 | 3663.1 / 3663.1 / 3663.1 |
| realistic / 4669067 | 0/1 | 5303.6 / 5303.6 / 5303.6 |
| realistic / 4673194 | 1/1 | 12628.5 / 12628.5 / 12628.5 |
| realistic / 4673605 | 0/1 | 3679.2 / 3679.2 / 3679.2 |
| realistic / 4677619 | 0/1 | 4847.0 / 4847.0 / 4847.0 |
| realistic / 4679089 | 0/1 | 3843.4 / 3843.4 / 3843.4 |
| realistic / 4682201 | 0/1 | 3744.3 / 3744.3 / 3744.3 |
| realistic / 4682353 | 0/1 | 4586.1 / 4586.1 / 4586.1 |
| realistic / 4686483 | 1/1 | 6720.2 / 6720.2 / 6720.2 |
| realistic / 4689332 | 1/1 | 18708.2 / 18708.2 / 18708.2 |
| realistic / 4692007 | 0/1 | 3829.0 / 3829.0 / 3829.0 |
| realistic / 4692296 | 0/1 | 3845.2 / 3845.2 / 3845.2 |
| realistic / 4693579 | 0/1 | 4725.6 / 4725.6 / 4725.6 |
| realistic / 4693755 | 0/1 | 4192.2 / 4192.2 / 4192.2 |
| realistic / 4694008 | 1/1 | 20908.5 / 20908.5 / 20908.5 |
| realistic / 4697138 | 0/1 | 3968.9 / 3968.9 / 3968.9 |
| realistic / 4697702 | 1/1 | 6778.1 / 6778.1 / 6778.1 |
| realistic / 4699429 | 0/1 | 3636.0 / 3636.0 / 3636.0 |
| realistic / 4702760 | 0/1 | 3726.9 / 3726.9 / 3726.9 |
| realistic / 4703549 | 1/1 | 6221.9 / 6221.9 / 6221.9 |
| realistic / 4704288 | 0/1 | 4345.8 / 4345.8 / 4345.8 |
| realistic / 4705313 | 1/1 | 11768.0 / 11768.0 / 11768.0 |
| realistic / 4708829 | 0/1 | 4714.7 / 4714.7 / 4714.7 |
| realistic / 5000000 | 12/24 | 3696.5 / 6110.4 / 31370.0 |
| small / 10793 | 0/24 | 443.5 / 481.2 / 796.8 |
| small / 65536 | 0/135 | 555.0 / 619.8 / 1314.0 |
| small / 360000 | 0/24 | 2228.5 / 2464.5 / 5850.0 |

The earlier helper campaigns retain only API/storage classes in their sanitized HTTP starts. Their storage POST counts and wall times are recoverable, but no request-to-IP mapping is available from these HTTP-only files. The baseline resident timings precede 13:00 and lack the storage/socket observability needed here.

| Earlier helper campaign | Storage POSTs | POST ≥5 s | UTC extent |
|---|---|---|---|
| baseline-helper | 16 | 0 | 04:20:03.855–04:22:10.393 |
| earlier-helper | 36 | 0 | 05:55:03.582–06:00:52.629 |
| h2 | 16 | 0 | 06:55:22.558–08:44:16.448 |

### Resident wall-time breakdown
These five-minute bins use upload-RPC dispatch time. Slow proxy means RPC ≥6 s; host is unknown in every row. These are separate from the measured storage POST rates.
| Campaign | UTC bin start | RPC ≥6 s / validated |
|---|---|---|
| realistic | 17:00 | 1/7 |
| realistic | 17:05 | 4/13 |
| realistic | 17:10 | 5/13 |
| realistic | 17:15 | 5/12 |
| realistic | 17:20 | 4/12 |
| realistic | 17:25 | 4/13 |
| realistic | 17:30 | 5/10 |
| realistic | 17:35 | 2/15 |
| realistic | 17:40 | 1/1 |
| small | 09:15 | 0/1 |
| small | 09:20 | 0/16 |
| small | 09:25 | 0/17 |
| small | 09:30 | 0/16 |
| small | 09:35 | 0/15 |
| small | 09:40 | 0/18 |
| small | 09:45 | 0/16 |
| small | 09:50 | 0/17 |
| small | 09:55 | 0/6 |
| small | 10:00 | 0/3 |
| small | 10:05 | 0/7 |
| small | 10:10 | 0/20 |
| small | 10:15 | 0/4 |
| small | 10:55 | 0/7 |
| small | 11:00 | 0/12 |
| small | 11:05 | 0/4 |
| small | 11:10 | 0/4 |

## Complete kept-helper request table

Every upload exceeds 120 KiB. X is always 3,000,000 bytes; Y is 3,000,000 or 5,000,000 bytes. Trace tags below are synthetic campaign coordinates, not account file names. F/K denote fresh/kept helper arms; the connection column describes the actual inferred TCP connection. F=Frankfurt address group 185.205.70.10; Z=Zurich address group 176.119.200.8.

| Synthetic trace tag | Block | UTC POST start | Host group | Plaintext bytes | Connection | Duration ms | Mode |
|---|---|---|---|---|---|---|---|
| 3000000-10-1-F-X | 1 | 17:47:14.747 | F | 3000000 | new | 2458 | fast |
| 3000000-10-1-F-Y | 1 | 17:47:30.749 | F | 3000000 | new | 15969 | slow |
| 3000000-10-1-K-X | 1 | 17:47:52.784 | F | 3000000 | new | 2790 | fast |
| 3000000-10-1-K-Y | 1 | 17:48:08.056 | F | 3000000 | reused | 2102 | fast |
| 3000000-10-2-K-X | 1 | 17:48:15.011 | F | 3000000 | new | 2819 | fast |
| 3000000-10-2-K-Y | 1 | 17:48:30.162 | F | 3000000 | reused | 2027 | fast |
| 3000000-10-2-F-X | 1 | 17:48:37.511 | F | 3000000 | new | 3059 | fast |
| 3000000-10-2-F-Y | 1 | 17:48:54.650 | F | 3000000 | new | 12480 | slow |
| 3000000-10-3-F-X | 1 | 17:49:12.474 | F | 3000000 | new | 2404 | fast |
| 3000000-10-3-F-Y | 1 | 17:49:29.869 | F | 3000000 | new | 2033 | fast |
| 3000000-10-3-K-X | 1 | 17:50:16.968 | F | 3000000 | new | 2402 | fast |
| 3000000-10-3-K-Y | 1 | 17:50:31.853 | F | 3000000 | reused | 1917 | fast |
| 3000000-10-4-K-X | 1 | 17:50:38.492 | F | 3000000 | new | 2975 | fast |
| 3000000-10-4-K-Y | 1 | 17:50:53.944 | F | 3000000 | reused | 2456 | fast |
| 3000000-10-4-F-X | 1 | 17:51:01.640 | F | 3000000 | new | 2666 | fast |
| 3000000-10-4-F-Y | 1 | 17:51:17.494 | F | 3000000 | new | 1908 | fast |
| 3000000-10-5-F-X | 1 | 17:51:24.228 | F | 3000000 | new | 2388 | fast |
| 3000000-10-5-F-Y | 1 | 17:51:40.115 | F | 3000000 | new | 1937 | fast |
| 3000000-10-5-K-X | 1 | 17:51:46.908 | F | 3000000 | new | 17447 | slow |
| 3000000-10-5-K-Y | 1 | 17:52:17.496 | F | 3000000 | reused | 16111 | slow |
| 3000000-10-6-K-X | 1 | 17:52:38.942 | F | 3000000 | new | 2434 | fast |
| 3000000-10-6-K-Y | 1 | 17:52:53.903 | F | 3000000 | reused | 2044 | fast |
| 3000000-10-6-F-X | 1 | 17:53:01.303 | F | 3000000 | new | 2489 | fast |
| 3000000-10-6-F-Y | 1 | 17:53:17.241 | F | 3000000 | new | 2104 | fast |
| 3000000-10-7-F-X | 1 | 17:53:24.158 | F | 3000000 | new | 2497 | fast |
| 3000000-10-7-F-Y | 1 | 17:53:40.042 | F | 3000000 | new | 1984 | fast |
| 3000000-10-7-K-X | 1 | 17:53:46.669 | F | 3000000 | new | 2405 | fast |
| 3000000-10-7-K-Y | 1 | 17:54:01.590 | F | 3000000 | reused | 2079 | fast |
| 3000000-10-8-K-X | 1 | 17:54:08.473 | F | 3000000 | new | 2348 | fast |
| 3000000-10-8-K-Y | 1 | 17:54:23.162 | F | 3000000 | reused | 1915 | fast |
| 3000000-10-8-F-X | 1 | 17:54:30.596 | F | 3000000 | new | 2295 | fast |
| 3000000-10-8-F-Y | 1 | 17:54:46.771 | F | 3000000 | new | 9235 | slow |
| 3000000-10-9-F-X | 1 | 17:55:01.501 | F | 3000000 | new | 2460 | fast |
| 3000000-10-9-F-Y | 1 | 17:55:17.195 | F | 3000000 | new | 2076 | fast |
| 3000000-10-9-K-X | 1 | 17:55:24.193 | F | 3000000 | new | 10576 | slow |
| 3000000-10-9-K-Y | 1 | 17:55:47.858 | F | 3000000 | reused | 10965 | slow |
| 3000000-10-10-K-X | 1 | 17:56:04.778 | F | 3000000 | new | 2347 | fast |
| 3000000-10-10-K-Y | 1 | 17:56:19.612 | F | 3000000 | reused | 2711 | fast |
| 3000000-10-10-F-X | 1 | 17:56:27.848 | F | 3000000 | new | 4122 | fast |
| 3000000-10-10-F-Y | 1 | 17:56:45.508 | F | 3000000 | new | 9084 | slow |
| 3000000-10-11-F-X | 1 | 17:56:59.678 | F | 3000000 | new | 2348 | fast |
| 3000000-10-11-F-Y | 1 | 17:57:15.593 | F | 3000000 | new | 2188 | fast |
| 3000000-10-11-K-X | 1 | 17:57:23.590 | F | 3000000 | new | 9775 | slow |
| 3000000-10-11-K-Y | 1 | 17:57:46.548 | F | 3000000 | reused | 2653 | fast |
| 3000000-10-12-K-X | 1 | 17:57:55.052 | Z | 3000000 | new | 2444 | fast |
| 3000000-10-12-K-Y | 1 | 17:58:11.270 | Z | 3000000 | reused | 2111 | fast |
| 3000000-10-12-F-X | 1 | 17:58:19.564 | F | 3000000 | new | 2468 | fast |
| 3000000-10-12-F-Y | 1 | 17:58:35.478 | F | 3000000 | new | 1946 | fast |
| 3000000-10-13-F-X | 1 | 17:58:42.438 | F | 3000000 | new | 9191 | slow |
| 3000000-10-13-F-Y | 1 | 17:59:05.116 | F | 3000000 | new | 2032 | fast |
| 3000000-10-13-K-X | 1 | 17:59:12.268 | F | 3000000 | new | 2285 | fast |
| 3000000-10-13-K-Y | 1 | 17:59:27.040 | F | 3000000 | reused | 2789 | fast |
| 3000000-10-14-K-X | 1 | 17:59:34.492 | F | 3000000 | new | 15177 | slow |
| 3000000-10-14-K-Y | 1 | 18:00:02.885 | F | 3000000 | reused | 8959 | slow |
| 3000000-10-14-F-X | 1 | 18:00:16.451 | F | 3000000 | new | 3490 | fast |
| 3000000-10-14-F-Y | 1 | 18:00:33.233 | F | 3000000 | new | 1987 | fast |
| 3000000-10-15-F-X | 1 | 18:00:39.998 | F | 3000000 | new | 2669 | fast |
| 3000000-10-15-F-Y | 1 | 18:00:55.999 | F | 3000000 | new | 1940 | fast |
| 3000000-10-15-K-X | 1 | 18:01:02.618 | F | 3000000 | new | 4686 | fast |
| 3000000-10-15-K-Y | 1 | 18:01:20.043 | F | 3000000 | reused | 7010 | slow |
| 3000000-10-16-K-X | 1 | 18:01:31.849 | F | 3000000 | new | 5828 | slow |
| 3000000-10-16-K-Y | 1 | 18:01:50.053 | F | 3000000 | reused | 8307 | slow |
| 3000000-10-16-F-X | 1 | 18:02:03.026 | F | 3000000 | new | 2679 | fast |
| 3000000-10-16-F-Y | 1 | 18:02:18.919 | F | 3000000 | new | 2446 | fast |
| 5000000-10-1-F-X | 1 | 18:02:54.534 | F | 3000000 | new | 2545 | fast |
| 5000000-10-1-F-Y | 1 | 18:03:10.421 | F | 4194304 | new | 3278 | fast |
| 5000000-10-1-F-Y | 2 | 18:03:10.613 | F | 805696 | new | 2069 | fast |
| 5000000-10-1-K-X | 1 | 18:03:18.666 | F | 3000000 | new | 15362 | slow |
| 5000000-10-1-K-Y | 1 | 18:03:47.094 | F | 4194304 | reused | 25524 | slow |
| 5000000-10-1-K-Y | 2 | 18:03:47.094 | F | 805696 | new | 1856 | fast |
| 5000000-10-2-K-X | 1 | 18:04:17.927 | F | 3000000 | new | 9889 | slow |
| 5000000-10-2-K-Y | 1 | 18:04:40.799 | F | 4194304 | reused | 16763 | slow |
| 5000000-10-2-K-Y | 2 | 18:04:40.799 | F | 805696 | new | 5880 | slow |
| 5000000-10-2-F-X | 1 | 18:05:03.271 | F | 3000000 | new | 2309 | fast |
| 5000000-10-2-F-Y | 1 | 18:05:18.889 | F | 4194304 | new | 10465 | slow |
| 5000000-10-2-F-Y | 2 | 18:05:19.082 | F | 805696 | new | 1752 | fast |
| 5000000-10-3-F-X | 1 | 18:05:34.566 | F | 3000000 | new | 24139 | slow |
| 5000000-10-3-F-Y | 1 | 18:06:12.795 | F | 4194304 | new | 18511 | slow |
| 5000000-10-3-F-Y | 2 | 18:06:12.988 | F | 805696 | new | 1860 | fast |
| 5000000-10-3-K-X | 1 | 18:06:36.507 | F | 3000000 | new | 2322 | fast |
| 5000000-10-3-K-Y | 1 | 18:06:51.250 | F | 4194304 | reused | 2222 | fast |
| 5000000-10-3-K-Y | 2 | 18:06:51.430 | F | 805696 | new | 6443 | slow |
| 5000000-10-4-K-X | 1 | 18:07:03.360 | F | 3000000 | new | 10324 | slow |
| 5000000-10-4-K-Y | 1 | 18:07:26.788 | F | 4194304 | reused | 23010 | slow |
| 5000000-10-4-K-Y | 2 | 18:07:26.789 | F | 805696 | new | 1634 | fast |
| 5000000-10-4-F-X | 1 | 18:07:55.380 | F | 3000000 | new | 3530 | fast |
| 5000000-10-4-F-Y | 1 | 18:08:12.562 | F | 4194304 | new | 27962 | slow |
| 5000000-10-4-F-Y | 2 | 18:08:12.751 | F | 805696 | new | 1803 | fast |
| 5000000-10-5-F-X | 1 | 18:08:46.208 | F | 3000000 | new | 2684 | fast |
| 5000000-10-5-F-Y | 1 | 18:09:02.441 | F | 4194304 | new | 2581 | fast |
| 5000000-10-5-F-Y | 2 | 18:09:02.644 | F | 805696 | new | 2038 | fast |
| 5000000-10-5-K-X | 1 | 18:09:10.037 | F | 3000000 | new | 2275 | fast |
| 5000000-10-5-K-Y | 1 | 18:09:24.820 | F | 4194304 | reused | 2581 | fast |
| 5000000-10-5-K-Y | 2 | 18:09:24.820 | F | 805696 | new | 2014 | fast |
| 5000000-10-6-K-X | 1 | 18:09:32.584 | F | 3000000 | new | 2510 | fast |
| 5000000-10-6-K-Y | 1 | 18:09:47.819 | F | 4194304 | reused | 5499 | slow |
| 5000000-10-6-K-Y | 2 | 18:09:48.031 | F | 805696 | new | 1995 | fast |
| 5000000-10-6-F-X | 1 | 18:09:58.467 | F | 3000000 | new | 2336 | fast |
| 5000000-10-6-F-Y | 1 | 18:10:14.391 | F | 4194304 | new | 18940 | slow |
| 5000000-10-6-F-Y | 2 | 18:10:14.392 | F | 805696 | new | 5960 | slow |
| 5000000-10-7-F-X | 1 | 18:10:41.093 | F | 3000000 | new | 2541 | fast |
| 5000000-10-7-F-Y | 1 | 18:10:58.052 | Z | 4194304 | new | 8407 | slow |
| 5000000-10-7-F-Y | 2 | 18:10:58.053 | Z | 805696 | new | 3618 | fast |
| 5000000-10-7-K-X | 1 | 18:11:13.552 | F | 3000000 | new | 2298 | fast |
| 5000000-10-7-K-Y | 1 | 18:11:28.166 | F | 4194304 | reused | 2330 | fast |
| 5000000-10-7-K-Y | 2 | 18:11:28.349 | F | 805696 | new | 2197 | fast |
| 5000000-10-8-K-X | 1 | 18:11:36.015 | F | 3000000 | new | 2522 | fast |
| 5000000-10-8-K-Y | 1 | 18:11:51.210 | F | 4194304 | reused | 3373 | fast |
| 5000000-10-8-K-Y | 2 | 18:11:51.210 | F | 805696 | new | 5796 | slow |
| 5000000-10-8-F-X | 1 | 18:12:02.294 | F | 3000000 | new | 2354 | fast |
| 5000000-10-8-F-Y | 1 | 18:12:17.998 | F | 4194304 | new | 3188 | fast |
| 5000000-10-8-F-Y | 2 | 18:12:18.181 | F | 805696 | new | 1945 | fast |
| 5000000-10-9-F-X | 1 | 18:12:26.523 | F | 3000000 | new | 2385 | fast |
| 5000000-10-9-F-Y | 1 | 18:12:42.581 | F | 4194304 | new | 3325 | fast |
| 5000000-10-9-F-Y | 2 | 18:12:42.582 | F | 805696 | new | 1612 | fast |
| 5000000-10-9-K-X | 1 | 18:12:51.042 | F | 3000000 | new | 14209 | slow |
| 5000000-10-9-K-Y | 1 | 18:13:21.915 | F | 4194304 | reused | 13445 | slow |
| 5000000-10-9-K-Y | 2 | 18:13:22.114 | F | 805696 | new | 1873 | fast |
| 5000000-10-10-K-X | 1 | 18:13:40.921 | F | 3000000 | new | 13395 | slow |
| 5000000-10-10-K-Y | 1 | 18:14:07.144 | F | 4194304 | reused | 12297 | slow |
| 5000000-10-10-K-Y | 2 | 18:14:07.305 | F | 805696 | new | 1685 | fast |
| 5000000-10-10-F-X | 1 | 18:14:24.601 | F | 3000000 | new | 13588 | slow |
| 5000000-10-10-F-Y | 1 | 18:14:52.070 | F | 4194304 | new | 3312 | fast |
| 5000000-10-10-F-Y | 2 | 18:14:52.270 | F | 805696 | new | 2026 | fast |
| 5000000-10-11-F-X | 1 | 18:15:00.486 | F | 3000000 | new | 2453 | fast |
| 5000000-10-11-F-Y | 1 | 18:15:16.458 | F | 4194304 | new | 2644 | fast |
| 5000000-10-11-F-Y | 2 | 18:15:16.625 | F | 805696 | new | 1700 | fast |
| 5000000-10-11-K-X | 1 | 18:15:24.333 | F | 3000000 | new | 2452 | fast |
| 5000000-10-11-K-Y | 1 | 18:15:39.085 | F | 4194304 | reused | 3321 | fast |
| 5000000-10-11-K-Y | 2 | 18:15:39.085 | F | 805696 | new | 1947 | fast |
| 5000000-10-12-K-X | 1 | 18:15:47.479 | F | 3000000 | new | 2287 | fast |
| 5000000-10-12-K-Y | 1 | 18:16:02.285 | F | 4194304 | reused | 2399 | fast |
| 5000000-10-12-K-Y | 2 | 18:16:02.477 | F | 805696 | new | 2569 | fast |
| 5000000-10-12-F-X | 1 | 18:16:10.502 | F | 3000000 | new | 2783 | fast |
| 5000000-10-12-F-Y | 1 | 18:16:27.254 | F | 4194304 | new | 2749 | fast |
| 5000000-10-12-F-Y | 2 | 18:16:27.254 | F | 805696 | new | 2064 | fast |
| 5000000-10-13-F-X | 1 | 18:16:36.997 | F | 3000000 | new | 9710 | slow |
| 5000000-10-13-F-Y | 1 | 18:17:00.970 | F | 4194304 | new | 2952 | fast |
| 5000000-10-13-F-Y | 2 | 18:17:01.151 | F | 805696 | new | 2054 | fast |
| 5000000-10-13-K-X | 1 | 18:17:09.156 | F | 3000000 | new | 2588 | fast |
| 5000000-10-13-K-Y | 1 | 18:17:24.135 | F | 4194304 | reused | 3682 | fast |
| 5000000-10-13-K-Y | 2 | 18:17:24.136 | F | 805696 | new | 6416 | slow |
| 5000000-10-14-K-X | 1 | 18:17:35.878 | F | 3000000 | new | 2466 | fast |
| 5000000-10-14-K-Y | 1 | 18:17:50.873 | F | 4194304 | reused | 2620 | fast |
| 5000000-10-14-K-Y | 2 | 18:17:50.873 | F | 805696 | new | 2460 | fast |
| 5000000-10-14-F-X | 1 | 18:17:58.559 | F | 3000000 | new | 2367 | fast |
| 5000000-10-14-F-Y | 1 | 18:18:14.250 | F | 4194304 | new | 14337 | slow |
| 5000000-10-14-F-Y | 2 | 18:18:14.471 | F | 805696 | new | 3122 | fast |
| 5000000-10-15-F-X | 1 | 18:18:33.924 | F | 3000000 | new | 2877 | fast |
| 5000000-10-15-F-Y | 1 | 18:18:50.260 | F | 4194304 | new | 10496 | slow |
| 5000000-10-15-F-Y | 2 | 18:18:50.456 | F | 805696 | new | 1640 | fast |
| 5000000-10-15-K-X | 1 | 18:19:05.929 | F | 3000000 | new | 2694 | fast |
| 5000000-10-15-K-Y | 1 | 18:19:21.178 | F | 4194304 | reused | 3037 | fast |
| 5000000-10-15-K-Y | 2 | 18:19:21.381 | F | 805696 | new | 3207 | fast |
| 5000000-10-16-K-X | 1 | 18:19:29.664 | F | 3000000 | new | 2446 | fast |
| 5000000-10-16-K-Y | 1 | 18:19:44.685 | F | 4194304 | reused | 2253 | fast |
| 5000000-10-16-K-Y | 2 | 18:19:44.686 | F | 805696 | new | 4221 | fast |
| 5000000-10-16-F-X | 1 | 18:19:55.707 | F | 3000000 | new | 3282 | fast |
| 5000000-10-16-F-Y | 1 | 18:20:12.397 | F | 4194304 | new | 2717 | fast |
| 5000000-10-16-F-Y | 2 | 18:20:12.597 | F | 805696 | new | 6967 | slow |
| 5000000-60-1-F-X | 1 | 18:21:31.097 | F | 3000000 | new | 2799 | fast |
| 5000000-60-1-F-Y | 1 | 18:22:37.397 | F | 4194304 | new | 2776 | fast |
| 5000000-60-1-F-Y | 2 | 18:22:37.553 | F | 805696 | new | 2263 | fast |
| 5000000-60-1-K-X | 1 | 18:22:45.318 | F | 3000000 | new | 2412 | fast |
| 5000000-60-1-K-Y | 1 | 18:23:56.833 | F | 4194304 | new | 16825 | slow |
| 5000000-60-1-K-Y | 2 | 18:23:57.028 | F | 805696 | new | 1822 | fast |
| 5000000-60-2-K-X | 1 | 18:24:19.306 | F | 3000000 | new | 2974 | fast |
| 5000000-60-2-K-Y | 1 | 18:25:24.861 | F | 4194304 | new | 4135 | fast |
| 5000000-60-2-K-Y | 2 | 18:25:24.861 | F | 805696 | new | 1762 | fast |
| 5000000-60-2-F-X | 1 | 18:25:36.049 | F | 3000000 | new | 2324 | fast |
| 5000000-60-2-F-Y | 1 | 18:26:41.712 | F | 4194304 | new | 12692 | slow |
| 5000000-60-2-F-Y | 2 | 18:26:41.913 | F | 805696 | new | 1892 | fast |
| 5000000-60-3-F-X | 1 | 18:26:59.437 | F | 3000000 | new | 2350 | fast |
| 5000000-60-3-F-Y | 1 | 18:28:05.256 | F | 4194304 | new | 10589 | slow |
| 5000000-60-3-F-Y | 2 | 18:28:05.257 | F | 805696 | new | 1790 | fast |
| 5000000-60-3-K-X | 1 | 18:28:27.837 | F | 3000000 | new | 2558 | fast |
| 5000000-60-3-K-Y | 1 | 18:29:32.981 | F | 4194304 | new | 11828 | slow |
| 5000000-60-3-K-Y | 2 | 18:29:32.981 | F | 805696 | new | 1961 | fast |
| 5000000-60-4-K-X | 1 | 18:29:49.984 | F | 3000000 | new | 3418 | fast |
| 5000000-60-4-K-Y | 1 | 18:30:55.868 | F | 4194304 | new | 20178 | slow |
| 5000000-60-4-K-Y | 2 | 18:30:56.250 | F | 805696 | new | 7468 | slow |
| 5000000-60-4-F-X | 1 | 18:31:21.265 | F | 3000000 | new | 2518 | fast |
| 5000000-60-4-F-Y | 1 | 18:32:28.086 | F | 4194304 | new | 10725 | slow |
| 5000000-60-4-F-Y | 2 | 18:32:28.688 | F | 805696 | new | 1647 | fast |
| 5000000-60-5-F-X | 1 | 18:32:44.536 | F | 3000000 | new | 13867 | slow |
| 5000000-60-5-F-Y | 1 | 18:34:03.167 | F | 4194304 | new | 2565 | fast |
| 5000000-60-5-F-Y | 2 | 18:34:03.168 | F | 805696 | new | 3129 | fast |
| 5000000-60-5-K-X | 1 | 18:34:11.304 | F | 3000000 | new | 12856 | slow |
| 5000000-60-5-K-Y | 1 | 18:35:27.360 | F | 4194304 | new | 3262 | fast |
| 5000000-60-5-K-Y | 2 | 18:35:27.524 | F | 805696 | new | 2720 | fast |
| 5000000-60-6-K-X | 1 | 18:35:35.558 | F | 3000000 | new | 9789 | slow |
| 5000000-60-6-K-Y | 1 | 18:36:48.371 | F | 4194304 | new | 3116 | fast |
| 5000000-60-6-K-Y | 2 | 18:36:48.371 | F | 805696 | new | 2500 | fast |
| 5000000-60-6-F-X | 1 | 18:36:56.740 | F | 3000000 | new | 7974 | slow |
| 5000000-60-6-F-Y | 1 | 18:38:08.118 | F | 4194304 | new | 16414 | slow |
| 5000000-60-6-F-Y | 2 | 18:38:08.312 | F | 805696 | new | 3276 | fast |
| 5000000-60-7-F-X | 1 | 18:38:30.682 | F | 3000000 | new | 4571 | fast |
| 5000000-60-7-F-Y | 1 | 18:39:38.968 | F | 4194304 | new | 20694 | slow |
| 5000000-60-7-F-Y | 2 | 18:39:39.186 | F | 805696 | new | 1763 | fast |
| 5000000-60-7-K-X | 1 | 18:40:05.067 | F | 3000000 | new | 5149 | slow |
| 5000000-60-7-K-Y | 1 | 18:41:12.977 | F | 4194304 | new | 2805 | fast |
| 5000000-60-7-K-Y | 2 | 18:41:12.977 | F | 805696 | new | 1926 | fast |
| 5000000-60-8-K-X | 1 | 18:41:26.137 | F | 3000000 | new | 2642 | fast |
| 5000000-60-8-K-Y | 1 | 18:42:31.467 | F | 4194304 | new | 4818 | fast |
| 5000000-60-8-K-Y | 2 | 18:42:31.652 | F | 805696 | new | 1848 | fast |
| 5000000-60-8-F-X | 1 | 18:42:42.127 | F | 3000000 | new | 2349 | fast |
| 5000000-60-8-F-Y | 1 | 18:43:47.998 | F | 4194304 | new | 2785 | fast |
| 5000000-60-8-F-Y | 2 | 18:43:48.208 | F | 805696 | new | 1708 | fast |

## What this says and what it does not

**Storage host does not explain slow mode within these observations:** Frankfurt alone supplies 149 fast and 55 slow requests, while Zurich supplies 3 fast and 1 slow. The host comparison is underpowered because Zurich is rare, but moving between the two hosts is not required for the delay.

Leading candidates, ordered by observed support:

1. **Loss/recovery near transfer startup followed by a small congestion window.** Early positive retransmission increments align with slow mode (43/56 slow versus 46/152 fast), and slow samples grow much smaller windows. Representative bytes advance slowly for many seconds. This is TCP behavior consistent with a path/uplink problem, not evidence locating it.
2. **A shared uplink, queue, shaper or path-specific condition.** Both storage addresses and both connection modes can be slow, and the effect lives in bulk transfer. The traces have no uplink, router, competing-traffic or independent-destination measurements, so they cannot rank lab uplink against the route/ingress to Proton. Sustained low rate could also reflect a remote receive-side limit; receiver/window and backend instrumentation were not sufficient to establish that.
3. **Server-side request/backend variance.** Still possible, including within the same public host. Pure processing delay after all bytes are acknowledged is a weaker fit to these examples because acknowledgement progression itself is slow. No server timings were retained.

Stale idle sockets, two-block concurrency and initial cwnd 10 are not established explanations: both new/reused and one/two-block groups contain fast and slow requests, and cwnd 10 is common to both outcomes.

**Cheapest next discriminating measurement (proposal only; not run):** In one agreed hour, use existing lab credentials through their protected references and a new isolated synthetic destination. From d69 interleave at least 30 single-block 3,000,000-byte Proton uploads with 30 same-size S3 uploads, alternating destination order. During that same hour run the same Proton set from a second builder, staggered so the two builders do not upload simultaneously and compete for the shared uplink. Record UTC dispatch/headers/answer, actual hostname and peer IP, request-to-socket identifier, bytes acknowledged, cwnd, retransmission counters and their startup timing; also collect interface/router queue/drop counters if available. Preserve the same helper reuse policy and random payload class. Define ≥5 s before inspecting the result. Revoke synthetic shares and retain exact operation IDs; do not change existing objects or bucket configuration.

If both d69 destinations slow in corresponding periods, the d69/shared-uplink side gains support. If S3 stays fast while Proton is slow from both builders, the Proton path/ingress/service side gains support. If only d69 Proton is slow, investigate d69 transport/NIC or source-specific routing. A second builder on the same LAN shares the uplink, so this design distinguishes destination/path effects better than it isolates that common uplink; a different egress network would be the next step if needed. None of these outcomes alone proves a cause.

Companion evidence: `slow-mode-assets/requests.json` retains the sanitized derived per-request socket samples; `ancillary.json` and `resident-small.json` retain derived timing rows. `analyze.py`, `report.py`, and `finish.py` preserve the calculations and report generation; their `/tmp/slow-*.json` inputs are copies of the retained extracts. The remote extraction scripts preserve the read-only derivation of those extracts. A SHA-256 manifest covers the final report and assets. No payload or account content is included.
