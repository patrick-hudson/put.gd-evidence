# Scrolling capture around chat bars

[Code PR #2663](https://github.com/patrick-hudson/put.gd-desktop/pull/2663) addresses #2458, #2461 and #2391. These comparisons cover a synthetic chat window and a saved browser corpus. They do not certify a release or other desktops.

## Builds and host

Aurora AMD physical lab desktop, Aurora testing-45.20261215.8, KWin 6.8.4 Wayland, Firefox 162.0.1 in a disposable private profile. The same host ran the tracker comparisons in Fedora Toolbx, single job, C++20 with GCC and Qt 6. The live runs used AppImages from CI. Each artifact archive matched its GitHub SHA-256 digest. The build records matched the commits below and their Git trees. The file hashes are in images.sha256.

- Baseline nightly [ea95a8cf7](https://github.com/patrick-hudson/put.gd-desktop/commit/ea95a8cf75b12a706093218849ded5a75b1a9d5f), CI run 49913887033.
- First attempt [90856d4ac](https://github.com/patrick-hudson/put.gd-desktop/commit/90856d4ace46a7a6ddfe19a0e659ac3402427d12), CI run 49933335727.
- Revised [455f05928](https://github.com/patrick-hudson/put.gd-desktop/commit/455f05928db8a49695a45fcb34e76fa944c68ede), CI run 49937330102.

## Saved corpus and synthetic tracker checks

Replayed the 160 saved corpus3 sequence lists including Chrome Stack Overflow notch, backwards, down-up-down and splice. Each of the two attempts produced the same 160 PNG files as the fresh baseline and the same 28,165 frame records after omitting the per-frame duration. [Replay hashes](replay.csv) compare baseline and revised outputs. Frame hashes cover the JSON frame array serialized with sorted keys after removing ms.

All 66 checks passed on both attempts in the recovered three-pane subset from 76ae3c202. The new compact test caught the first join, the page just below the topic, the final stretch of messages and the input bar on the baseline. A longer initial step failed the topic check on the first attempt and passed on the revision.

## Reconstructed scene

The first live comparison below failed to improve the topic and footer. A separate synthetic replay used the captured page between the starting and ending screenshots, scrolling its central pane with an 11-pixel first step and a final crawl. This reconstruction used generated positions, not a recording of Firefox frames. It reproduced 1,360 wrong pixels under the topic and 464 in the footer on the first attempt. The revision had zero mismatches in the tested topic, join, last message edge and footer regions of the reconstruction.

## Live Firefox comparison

The synthetic three-pane scene and wheel schedule came from [the December 8 record](https://github.com/patrick-hudson/put.gd-evidence/tree/c6f121df1871a066230e1e7b574dcab7f271fea8/records/2026-12-08-scroll-colour-votes). The test used the crawl variant and a unique window title. Window geometry and colours were checked before wheel input. The initial first-run prompt and a window resize delay were resolved before capture using a fresh disposable automation profile and a geometry recheck. No terms were accepted. The crops show synthetic content and the narrow window edge below the page. The first-run prompt remained untouched in a separate window while the test used a new window of the disposable profile.

These were user-driven captures stopped with Done. A result of `done` means the driver finished the capture. It does not establish automatic end detection. [Measurements](measurements.json) include operation IDs and the SHA-256 of each full capture.

Each count is in pixels. At x219–1396 inclusive, compare rows 44–47 with the starting screenshot and the last 58 rows with the ending screenshot. At the first join count pixels matching the bar and field fills in rows 840–902. A colour count alone cannot identify a duplicate. The squares column compares x233–262 in the last 600 message rows with the ending screenshot. The annotated crops show the witness first and the saved image below it for the top and bottom. The middle strip shows the saved first join.

| Sample | Build | Placed frames | Topic differences | Join bar colour | Join field colour | Footer differences | Square strip differences |
|---|---|---:|---:|---:|---:|---:|---:|
| before-crawl-1 | baseline | 1539 | 1360 | 303 | 0 | 440 | 0 |
| after-crawl-1 | first attempt | 1530 | 1360 | 303 | 0 | 440 | 0 |
| before-crawl-2 | baseline | 1544 | 1360 | 303 | 0 | 440 | 0 |
| after-crawl-2 | revised | 1530 | 0 | 0 | 0 | 0 | 0 |
| after-crawl-3 | revised | 1512 | 0 | 0 | 0 | 0 | 0 |

[after-crawl-1.png](after-crawl-1.png)

[after-crawl-2.png](after-crawl-2.png)

[after-crawl-3.png](after-crawl-3.png)

[before-crawl-1.png](before-crawl-1.png)

[before-crawl-2.png](before-crawl-2.png)


## Results and limits

Both baseline captures and the first attempt had a two-row topic strip, a three-row bar-colour fragment at the join and missing pieces in the footer. Both revised captures had zero mismatches on these measures. The square strip matched on all five captures, so this comparison shows preservation of those flat colours. The field text duplication was reproduced in the synthetic tracker test, not in this five-capture series. All five live images were 16,297 pixels high with zero skipped frames and no loss of position. The second session ran revised, baseline, revised.

The full live images are not identical outside the measured regions. One baseline and one revised capture lost a narrow strip of a highlighted message's background in the left margin, x219–231. Against before-crawl-2, before-crawl-1 shows 845 pixels of ordinary page fill at y1697–1761, and after-crawl-3 shows 832 at y3718–3781. The remaining differences in the middle of the page (rows 903–16238) were 6–21 grey scrollbar pixels at x1393–1395 per comparison. No differences in the message text or either side pane were found there.

Both test desktop sessions were restored and checked after the isolated Firefox and put.gd processes stopped. Desktop and quiet leases were released at 23:57:28 UTC on December 16 and 00:22:23 UTC on December 17. The two separate tracker replay leases ended at 23:47:49 UTC and 00:07:49 UTC respectively.
