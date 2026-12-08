# Scrolling capture colour votes: physical before and after PR 2440

Physical Aurora desktop evidence for PR 2440. Outcomes are judged in the moving page columns, including the page pixels beside each pane. The static panes themselves are outside this change's scope.

- **Synthetic-wide: improved in the matched page columns.** BEFORE has grey streaks and bar-colour patches in blank page stretches and beside the panes; AFTER restores the page fill in those places. The primary pair has 503,517 versus 719 topic/input-colour pixels and 5,892 versus zero field-colour pixels in the measured moving-page area. The top edge of the input field is straight in the AFTER pair; small footer errors remain. Nothing worse was established in this scene's requested three AFTER runs.
- **Slow end crawl: the selected pair improves, while the existing first-join and footer faults remain.** The primary pair has 538,510 versus 39 topic/input-colour pixels and 19,751 versus zero field-colour pixels. The expanded sample reproduces a piece of the first screen over page text on both builds: BEFORE 6/16 (37.5%), AFTER 7/16 (43.75%). The higher observed AFTER rate is reported without hiding or retaking affected images. Striped and displaced footer pieces also occur on both; none of the 37 synthetic footers exactly matches its live witness.
- **Public Zulip: the reported dark-fill defect was not reproduced in either BEFORE capture.** At 2x, the blank page fills, input bar at the image end and page columns beside both panes look substantially unchanged across the two BEFORE and three AFTER captures. No demonstrated colour-vote improvement or dark-fill regression. Faded hover icons and gaps in thin blue hover outlines vary in both builds; they are visible in the all-run sheets and are not treated as a dark-fill fix.


## First-screen fragment at the first join (existing fault, both builds)

The first screen's input field, bar, window edge and wallpaper can remain over the moving page at its first join. Nightly reproduced it, so this fault predates PR 2440. The observed crawl rates are **BEFORE 6/16 (37.5%)** and **AFTER 7/16 (43.75%)**. The alternating captures 9–16 have BEFORE 4/8 and AFTER 3/8. Those are the actual sample counts; AFTER crawl 4 also includes the requested startup screenshot probe, with extra stationary time before wheel input.

[First-screen fragments on both builds, side by side at 2x](existing-fragment-both-builds-2x.png): BEFORE crawl 5 and AFTER crawl 3. Their affected columns differ; both crops show the same page rows y810..929, each centred on its own fragment. The main wide and crawl comparisons use BEFORE 1 and AFTER 1, which do **not** have this combined fragment. Their bar-colour patches remain the subject of the colour-vote comparison.

[first-join-detector.py](first-join-detector.py) counts capture-local page columns x219..1396 and rows y840..902 inclusive. The initial bar is at y845..896, field y854..887, window edge y897 and wallpaper y898..902. Field and bar RGB values are fixed by the HTML; edge and wallpaper colours come from that capture's clean start witness. These colours are not the page fill there. The combined signature requires at least 32 field-colour pixels plus edge or wallpaper pixels. Bar-only colour residue is reported separately, not silently counted as the complete bottom fragment. Every nonzero residue has a 2x crop; exact connected-component positions are in [the detector JSON](first-join-detector.json). Small components under eight pixels remain in totals but are omitted from its component lists.

| Capture | Field | Bar | Edge | Wallpaper | Combined fragment | 2x residue crop |
|---|---:|---:|---:|---:|---|---|
| before-wide-1 | 0 | 1471 | 0 | 0 | no | [PNG](first-join-before-wide-1-2x.png) |
| before-wide-2 | 0 | 1343 | 0 | 0 | no | [PNG](first-join-before-wide-2-2x.png) |
| before-crawl-1 | 0 | 1471 | 0 | 0 | no | [PNG](first-join-before-crawl-1-2x.png) |
| before-crawl-2 | 0 | 1471 | 0 | 0 | no | [PNG](first-join-before-crawl-2-2x.png) |
| before-crawl-3 | 0 | 39 | 0 | 0 | no | [PNG](first-join-before-crawl-3-2x.png) |
| before-crawl-4 | 0 | 879 | 0 | 0 | no | [PNG](first-join-before-crawl-4-2x.png) |
| before-crawl-5 | 5333 | 4956 | 181 | 905 | yes | [PNG](first-join-before-crawl-5-2x.png) |
| before-crawl-6 | 5333 | 4516 | 181 | 905 | yes | [PNG](first-join-before-crawl-6-2x.png) |
| before-crawl-7 | 0 | 1327 | 0 | 0 | no | [PNG](first-join-before-crawl-7-2x.png) |
| before-crawl-8 | 0 | 1327 | 0 | 0 | no | [PNG](first-join-before-crawl-8-2x.png) |
| before-crawl-9 | 0 | 879 | 0 | 0 | no | [PNG](first-join-before-crawl-9-2x.png) |
| before-crawl-10 | 0 | 1327 | 0 | 0 | no | [PNG](first-join-before-crawl-10-2x.png) |
| before-crawl-11 | 5333 | 5100 | 181 | 905 | yes | [PNG](first-join-before-crawl-11-2x.png) |
| before-crawl-12 | 16213 | 10692 | 501 | 2505 | yes | [PNG](first-join-before-crawl-12-2x.png) |
| before-crawl-13 | 0 | 1471 | 0 | 0 | no | [PNG](first-join-before-crawl-13-2x.png) |
| before-crawl-14 | 13516 | 8750 | 328 | 1640 | yes | [PNG](first-join-before-crawl-14-2x.png) |
| before-crawl-15 | 0 | 1327 | 0 | 0 | no | [PNG](first-join-before-crawl-15-2x.png) |
| before-crawl-16 | 13516 | 8886 | 328 | 1640 | yes | [PNG](first-join-before-crawl-16-2x.png) |
| after-wide-1 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-wide-1-2x.png) |
| after-wide-2 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-wide-2-2x.png) |
| after-wide-3 | 0 | 0 | 0 | 0 | no | none |
| after-crawl-1 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-1-2x.png) |
| after-crawl-2 | 0 | 0 | 0 | 0 | no | none |
| after-crawl-3 | 8384 | 3639 | 112 | 560 | yes | [PNG](first-join-after-crawl-3-2x.png) |
| after-crawl-4 | 5333 | 3668 | 181 | 905 | yes | [PNG](first-join-after-crawl-4-2x.png) |
| after-crawl-5 | 5333 | 3668 | 181 | 905 | yes | [PNG](first-join-after-crawl-5-2x.png) |
| after-crawl-6 | 16213 | 9428 | 501 | 2505 | yes | [PNG](first-join-after-crawl-6-2x.png) |
| after-crawl-7 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-7-2x.png) |
| after-crawl-8 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-8-2x.png) |
| after-crawl-9 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-9-2x.png) |
| after-crawl-10 | 5333 | 3668 | 181 | 905 | yes | [PNG](first-join-after-crawl-10-2x.png) |
| after-crawl-11 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-11-2x.png) |
| after-crawl-12 | 13516 | 7486 | 328 | 1640 | yes | [PNG](first-join-after-crawl-12-2x.png) |
| after-crawl-13 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-13-2x.png) |
| after-crawl-14 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-14-2x.png) |
| after-crawl-15 | 0 | 39 | 0 | 0 | no | [PNG](first-join-after-crawl-15-2x.png) |
| after-crawl-16 | 13516 | 7486 | 328 | 1640 | yes | [PNG](first-join-after-crawl-16-2x.png) |

For AFTER crawl 3, the full capture is [PNG](after-crawl-3.png) and the complete session result is [JSON](after-crawl-3-inspect.json). Its upper fragment is x432..719,y845..879; three lower pieces are x432..479, x616..647 and x688..719,y880..902. In colour layers: top bar y845..853; field full width y854..879 then those three strips y880..887; lower bar in the three strips y888..896; edge y897; wallpaper y898..902. Their exact field row rectangles are in [JSON](after-crawl-3-field-rectangles.json). The combined pieces contain 8,384 field, 3,600 bar, 112 edge and 560 wallpaper pixels; a separate 39-pixel bar-colour residue at x219..231,y845..847 brings the detector's bar total to 3,639.

That session reports 8,130 frames seen, 1,533 placed, zero skipped, pinnedRegions 22, elapsedMs 179547, framesPerSecond 45.3; foundAgain, recovered, lowConfidenceSteps, steps, pixelsPerNotch and rowsAtDone are zero; done, no loss, no truncation. Still, pinned-parts and hidden-cell counts are not present in this result. The production result and retained journal do not report placement positions for individual frames, so the number of the first ten placements at the same position or within three pixels cannot be calculated. Aggregate counts cannot supply that number.

The field-colour scan of the moving page, excluding the true final input bar, finds only the first-join field fragment in AFTER crawl 3. At one frame-height lower, y1743..1805, it finds none. Its actual image footer is also imperfect: 2,816 pixels differ from its live end witness, including the striped x728..743 column and lower pieces. Those are shown and measured in the footer section, separately from a second moving-page copy.

## Desktop and packages

Aurora Fedora 45 testing-45.20261101.2, native Plasma/KWin 6.8.2 Wayland, 1920×1080 physical display; Firefox 161.0.1 Flatpak, isolated profile, 100% zoom. The live wall remained enabled. No builds, destination credentials, uploads or package installation were used. The acquire receipt reported no installed putgd package; both builds ran as isolated official CI AppImages. The normal package state was preserved.

| | BEFORE | AFTER |
|---|---|---|
| CI run | 48083908874 | 48117789022 (success) |
| File | putgd-26.1208.8297-nightly-x86_64.AppImage | putgd-26.1208.8301-dev+g070f0e07da98-x86_64.AppImage |
| Version | 26.1208.8297-nightly | 26.1208.8301-dev+g070f0e07da98 |
| SHA-256 | e366dbddd43a0b39848379474deb9c407435e69664d699d6b77d5a4553c55214 | eb631207583ca05e7038e13fbdfa77964c48c3ff53e563176b461a8861422fc8 |
| Live diagnostics.build.gitCommit | e44eaef0a044774ab4e4d26ecc3bc72acbb35645 | 070f0e07da98e3fb2f24458dae1874719202c55e |
| Live diagnostics.build.gitTree | 2759d801bc7ecbad56945449b1d71d4de4569a34 | d1a2d2d001597d238364a7336ec7b593152de15b |

Live build dictionaries are in [before-build.json](before-build.json) and [after-build.json](after-build.json). AFTER's required tree was asserted before any AFTER capture.

## Procedure and geometry

This follows [Variant A's procedure](https://github.com/patrick-hudson/put.gd-evidence/blob/4cbe8ca581419a23d50859032473a96097e2498d/records/2026-12-08-scroll-static-panes/README.md). Firefox frame geometry is x160,y26,w1600,h982. Synthetic-wide and crawl use x160,y111,w1604,h903; Zulip uses x160,y111,w1600,h897. Thus the synthetic rectangle includes the fixed page topic/title bar and input bar, 4 pixels beyond the window's right edge and 6 beyond its bottom. Browser tabs and toolbar are above the rectangle, as in Variant A's synthetic-wide geometry. Synthetic page columns are local x219..1396; pane pixels are excluded from its colour counts.

[three-pane-chat.html](three-pane-chat.html) retains Variant A's seeded 220 messages. The crawl query adds a wheel handler only in the final 600 pixels: each real downward wheel event moves 1, 2, then 3 pixels, repeating until the page stops. It changes no content or colours. The synthetic captures reach the fixture's final message 220; their end witnesses are retained. Ordinary and crawl runs use the exact same respective input files across builds, with the timing exception below.

The public page is https://chat.zulip.org/#narrow/channel/2-general/topic//near/2285804, dark spectator view, general > general chat. Start witnesses show the October 2025 anchor and the same lower left entries (automated testing, backend, commits). The pointer is at 1200,550, away from links; synthetic pointer is 960,550. Public site icons can change live. No login was performed.

[driver.py](driver.py) starts a private resident with separate XDG folders. Its resolved session socket paths are checked as UTF-8 bytes before launch (48 bytes or fewer, below 107). `scroll.prepare` uses driver:user and maxHeight 60000, then `scroll.start`. After the first frame, [browser-control.py](browser-control.py) sends actual wheel input over the physical VNC session at the owned Firefox window. `scroll.stop` finishes each capture, then `scroll.inspect` records it and the archive PNG is copied. **done means driver-finished, not automatic end_of_content.** No capture hit the cap. PNG SHA-256 is checked against inspect. [campaign.py](campaign.py) closes the owned browser window between runs and launches the next URL as an argument, then [position-browser.py](position-browser.py) sets its geometry.

Ordinary input [wheel-events.txt](wheel-events.txt): 570 events with 0.18 s delay, 30 with 0.60 s, 400 with 0.02 s; every press held 0.02 s. Crawl input [crawl-wheel-events.txt](crawl-wheel-events.txt): same first 600, then 800 at 0.035 s. BEFORE wide repeat 2 used 1000 events (970 at 0.18 s, 30 at 0.60 s), retained in [before-wide-2-wheel-events.txt](before-wide-2-wheel-events.txt); this has the same 1000 notches and reaches the same page end, with longer dwell. The primary synthetic BEFORE/AFTER pairs use identical input lists. The end crawl is at most 3 pixels per event, with unchanged frames between events; it is real wheel input to the test window.

The old 600-event list stopped around message 197, even though the manual stop returned done. That attempt was retained privately and retaken with the longer list. Earlier setup attempts captured first-launch Settings, did not scroll after VNC URL typing left modifier state wrong, or included an extra setup browser at the edge. They are excluded from acceptance and retained privately with their inspect receipts. Restarting only the owned test browser with URL arguments, closing its window and stopping the residual launcher unit resolved these traps. No skipped-frame capture was accepted; none of the 42 completed runs required a retake for skips. The requested docs/testing/recorded-acceptance.md was absent from this checkout and fetched nightly; available lab README, remote-builder rules and the earlier procedure were used.

Captures 9–16 of each build alternated BEFORE, AFTER. Between them the resident was quit and the other build resumed from its cached extraction and private settings. Only one resident ran at a time. The same browser profile, region and wheel list were used, without new startup probes. Both detectors ran after each capture without producing crops; each PNG and JSON was fetched and hash-checked. Cleanup and desktop-lock release followed the final fetch immediately; subsequent record preparation was off the builder.

## Per-capture results

All times on 2026-12-08; US Central is CST (UTC−6). Run start precedes browser launch and capture preparation.

| Capture | Run start UTC / US Central (CST) | Height | Placed | Skipped | Lost | End |
|---|---|---:|---:|---:|---|---|
| [before-wide-1](before-wide-1.png) | 17:52:57 / 11:52:57 | 16,297 | 1,325 | 0 | false | done |
| [before-wide-2](before-wide-2.png) | 17:35:51 / 11:35:51 | 16,297 | 1,330 | 0 | false | done |
| [before-crawl-1](before-crawl-1.png) | 17:39:52 / 11:39:52 | 16,297 | 1,540 | 0 | false | done |
| [before-crawl-2](before-crawl-2.png) | 17:43:17 / 11:43:17 | 16,297 | 1,567 | 0 | false | done |
| [before-crawl-3](before-crawl-3.png) | 18:26:23 / 12:26:23 | 16,343 | 1,567 | 0 | false | done |
| [before-crawl-4](before-crawl-4.png) | 18:29:49 / 12:29:49 | 16,297 | 1,560 | 0 | false | done |
| [before-crawl-5](before-crawl-5.png) | 18:33:14 / 12:33:14 | 16,297 | 1,560 | 0 | false | done |
| [before-crawl-6](before-crawl-6.png) | 18:36:39 / 12:36:39 | 16,297 | 1,554 | 0 | false | done |
| [before-crawl-7](before-crawl-7.png) | 18:40:05 / 12:40:05 | 16,297 | 1,566 | 0 | false | done |
| [before-crawl-8](before-crawl-8.png) | 18:43:32 / 12:43:32 | 16,297 | 1,569 | 0 | false | done |
| [before-crawl-9](before-crawl-9.png) | 19:14:30 / 13:14:30 | 16,297 | 1,577 | 0 | false | done |
| [before-crawl-10](before-crawl-10.png) | 19:21:29 / 13:21:29 | 16,297 | 1,556 | 0 | false | done |
| [before-crawl-11](before-crawl-11.png) | 19:28:27 / 13:28:27 | 16,297 | 1,565 | 0 | false | done |
| [before-crawl-12](before-crawl-12.png) | 19:35:27 / 13:35:27 | 16,297 | 1,549 | 0 | false | done |
| [before-crawl-13](before-crawl-13.png) | 19:42:25 / 13:42:25 | 16,297 | 1,575 | 0 | false | done |
| [before-crawl-14](before-crawl-14.png) | 19:49:25 / 13:49:25 | 16,297 | 1,554 | 0 | false | done |
| [before-crawl-15](before-crawl-15.png) | 19:56:26 / 13:56:26 | 16,297 | 1,570 | 0 | false | done |
| [before-crawl-16](before-crawl-16.png) | 20:03:25 / 14:03:25 | 16,297 | 1,565 | 0 | false | done |
| [before-zulip-1](before-zulip-1.png) | 17:46:42 / 11:46:42 | 9,649 | 755 | 0 | false | done |
| [before-zulip-2](before-zulip-2.png) | 17:49:39 / 11:49:39 | 9,649 | 747 | 0 | false | done |
| [after-wide-1](after-wide-1.png) | 17:57:37 / 11:57:37 | 16,297 | 1,332 | 0 | false | done |
| [after-wide-2](after-wide-2.png) | 18:00:33 / 12:00:33 | 16,297 | 1,316 | 0 | false | done |
| [after-wide-3](after-wide-3.png) | 18:03:30 / 12:03:30 | 16,297 | 1,286 | 0 | false | done |
| [after-crawl-1](after-crawl-1.png) | 18:06:27 / 12:06:27 | 16,297 | 1,526 | 0 | false | done |
| [after-crawl-2](after-crawl-2.png) | 18:09:53 / 12:09:53 | 16,297 | 1,523 | 0 | false | done |
| [after-crawl-3](after-crawl-3.png) | 18:13:19 / 12:13:19 | 16,297 | 1,533 | 0 | false | done |
| [after-crawl-4](after-crawl-4.png) | 18:47:44 / 12:47:44 | 16,297 | 1,568 | 0 | false | done |
| [after-crawl-5](after-crawl-5.png) | 18:51:15 / 12:51:15 | 16,297 | 1,554 | 0 | false | done |
| [after-crawl-6](after-crawl-6.png) | 18:54:42 / 12:54:42 | 16,297 | 1,547 | 0 | false | done |
| [after-crawl-7](after-crawl-7.png) | 18:58:09 / 12:58:09 | 16,297 | 1,568 | 0 | false | done |
| [after-crawl-8](after-crawl-8.png) | 19:01:35 / 13:01:35 | 16,297 | 1,562 | 0 | false | done |
| [after-crawl-9](after-crawl-9.png) | 19:18:00 / 13:18:00 | 16,297 | 1,569 | 0 | false | done |
| [after-crawl-10](after-crawl-10.png) | 19:24:58 / 13:24:58 | 16,297 | 1,554 | 0 | false | done |
| [after-crawl-11](after-crawl-11.png) | 19:31:57 / 13:31:57 | 16,297 | 1,566 | 0 | false | done |
| [after-crawl-12](after-crawl-12.png) | 19:38:56 / 13:38:56 | 16,297 | 1,552 | 0 | false | done |
| [after-crawl-13](after-crawl-13.png) | 19:45:55 / 13:45:55 | 16,297 | 1,555 | 0 | false | done |
| [after-crawl-14](after-crawl-14.png) | 19:52:55 / 13:52:55 | 16,297 | 1,562 | 0 | false | done |
| [after-crawl-15](after-crawl-15.png) | 19:59:55 / 13:59:55 | 16,297 | 1,542 | 0 | false | done |
| [after-crawl-16](after-crawl-16.png) | 20:06:55 / 14:06:55 | 16,297 | 1,573 | 0 | false | done |
| [after-zulip-1](after-zulip-1.png) | 18:16:46 / 12:16:46 | 9,649 | 725 | 0 | false | done |
| [after-zulip-2](after-zulip-2.png) | 18:19:45 / 12:19:45 | 9,649 | 734 | 0 | false | done |
| [after-zulip-3](after-zulip-3.png) | 18:22:43 / 12:22:43 | 9,649 | 722 | 0 | false | done |


## Pixel counts and pictures

[Topic/input-colour counts across the initial synthetic runs (first eight crawls per build)](colour-count-chart.png).

The full-page colour table below covers the initial eight crawls per build and the wide captures. The 16-crawl first-join table above covers the full expanded sample. Synthetic counts examine x219..1396 and y35..height−59 inclusive, excluding the actual topic/input areas. Topic/input RGB38,42,48 and field RGB44,48,56 are not the page fill (31,34,40) or message highlight (40,44,51). The counts include residual pixels and give their exact row/column runs and bounding boxes in [pixel-counts.json](pixel-counts.json). Small isolated colour matches alone do not prove a visible defect; the paired pictures establish the coherent wrong-colour patches. Side-pane colour candidates are also retained there for transparency; the day separators legitimately use the left-pane colour, so those are not counted as defects. Desktop comparisons use the actual wallpaper edge palette, both in a blank page gutter and excluding known first-screen page colours across the whole page; palette coincidence is not itself proof of contamination.

| Capture | Topic/input RGB 38,42,48 | Field RGB 44,48,56 | Desktop in blank gutter |
|---|---:|---:|---:|
| before-wide-1 | 503,517 | 5,892 | 0 |
| before-wide-2 | 441,397 | 5,929 | 0 |
| before-crawl-1 | 538,510 | 19,751 | 0 |
| before-crawl-2 | 541,608 | 18,249 | 0 |
| before-crawl-3 | 285,336 | 20,555 | 0 |
| before-crawl-4 | 663,559 | 22,543 | 0 |
| before-crawl-5 | 618,853 | 27,383 | 58 |
| before-crawl-6 | 605,834 | 26,390 | 58 |
| before-crawl-7 | 627,634 | 22,090 | 0 |
| before-crawl-8 | 649,137 | 21,069 | 0 |
| after-wide-1 | 719 | 0 | 0 |
| after-wide-2 | 39 | 0 | 0 |
| after-wide-3 | 0 | 0 | 0 |
| after-crawl-1 | 39 | 0 | 0 |
| after-crawl-2 | 32 | 0 | 0 |
| after-crawl-3 | 4,303 | 8,384 | 0 |
| after-crawl-4 | 4,348 | 5,333 | 55 |
| after-crawl-5 | 4,348 | 5,333 | 55 |
| after-crawl-6 | 10,100 | 16,213 | 55 |
| after-crawl-7 | 719 | 0 | 0 |
| after-crawl-8 | 719 | 0 | 0 |


[analyze.py](analyze.py) generates pairs from original PNGs. End and blank crops retain 1× pixels; narrow edge crops and the Zulip crops use 2× nearest-neighbour. Each pair shows BEFORE left and AFTER right, with a box and short label. All pairs use the same composed page rows; coordinates are in [crop-coordinates.json](crop-coordinates.json). Blank crops mark coherent bar-colour pixels replaced by page fill; original full images and start/end desktop witnesses are linked in the capture table and available beside them. The foot crops include the input bar; nothing is rescaled with interpolation.

| Scene | Image end / input | Blank page | Beside left pane | Beside right pane |
|---|---|---|---|---|
| Wide | [PNG](wide-end-comparison.png) | [PNG](wide-blank-comparison.png) | [PNG](wide-left-edge-comparison.png) | [PNG](wide-right-edge-comparison.png) |
| Crawl | [PNG](crawl-end-comparison.png) | [PNG](crawl-blank-comparison.png) | [PNG](crawl-left-edge-comparison.png) | [PNG](crawl-right-edge-comparison.png) |
| Zulip | [PNG](zulip-end-comparison.png) | [PNG](zulip-blank-comparison.png) | [PNG](zulip-left-edge-comparison.png) | [PNG](zulip-right-edge-comparison.png) |

## Final footer comparison

Every synthetic wide and crawl capture is compared against its own full-desktop end witness, after the capture UI closed. The comparison covers page columns x219..1396 and the final 58 image rows (the last screen's local y845..902), with expected desktop pixels x379..1556,y956..1013. It includes the real input bar, window edge and wallpaper strip. A nonzero value means exact RGB pixels differ; the table also says whether that capture has the combined first-join fragment. All component positions are in [footer-comparison.json](footer-comparison.json), generated by [compare-footers.py](compare-footers.py).

| Capture | Footer pixels differing from live witness | First-join combined fragment too |
|---|---:|---|
| before-wide-1 | 7782 | no |
| before-wide-2 | 7782 | no |
| before-crawl-1 | 8281 | no |
| before-crawl-2 | 8686 | no |
| before-crawl-3 | 13660 | no |
| before-crawl-4 | 17032 | no |
| before-crawl-5 | 24390 | yes |
| before-crawl-6 | 24425 | yes |
| before-crawl-7 | 17275 | no |
| before-crawl-8 | 17310 | no |
| before-crawl-9 | 18948 | no |
| before-crawl-10 | 16966 | no |
| before-crawl-11 | 24390 | yes |
| before-crawl-12 | 24001 | yes |
| before-crawl-13 | 17275 | no |
| before-crawl-14 | 16957 | yes |
| before-crawl-15 | 18646 | no |
| before-crawl-16 | 17464 | yes |
| after-wide-1 | 640 | no |
| after-wide-2 | 640 | no |
| after-wide-3 | 640 | no |
| after-crawl-1 | 1384 | no |
| after-crawl-2 | 5456 | no |
| after-crawl-3 | 2816 | yes |
| after-crawl-4 | 20208 | yes |
| after-crawl-5 | 17168 | yes |
| after-crawl-6 | 15184 | yes |
| after-crawl-7 | 8160 | no |
| after-crawl-8 | 8160 | no |
| after-crawl-9 | 7600 | no |
| after-crawl-10 | 16552 | yes |
| after-crawl-11 | 9120 | no |
| after-crawl-12 | 7912 | yes |
| after-crawl-13 | 7800 | no |
| after-crawl-14 | 12448 | no |
| after-crawl-15 | 8160 | no |
| after-crawl-16 | 8336 | yes |

The largest measured BEFORE footer difference is **before-crawl-6 (24,425 pixels)**: [2x PNG](footer-worst-before-2x.png). The largest AFTER difference is **after-crawl-4 (20,208 pixels)**: [2x PNG](footer-worst-after-2x.png). These images show the actual exported footer at 2x nearest-neighbour; their witnesses and full outputs remain available for checking. No bad capture was replaced because of this visual fault.

## Startup screen probe

AFTER crawl 4 took three desktop screenshots before its first wheel event. Requests were at 0.500, 1.557 and 3.000 seconds after the start acknowledgement; PNG saves completed at 1.269, 2.329 and 3.764 seconds. The start call took 0.316 seconds to acknowledge. [Timing and live inspect replies](after-crawl-4-probe-timings.json) retain those request/save bounds.

[0.5-second request](after-crawl-4-probe-0.5s.png), [1.5-second request](after-crawl-4-probe-1.5s.png), [3-second request](after-crawl-4-probe-3.0s.png). At all sampled times the patch x432..719,y845..902 (desktop x592..879,y956..1013) shows only the page's real input bar, window edge and wallpaper. The selection outline and put.gd controls are outside it. No hint, tooltip, notification or pointer is drawn there. The patch's RGB bytes are identical in all three screenshots; the entire fixed footer across the page is also identical. [Hashes and observations](startup-probe-observations.json) record this. Each live inspect reply says height 903, placed 1, skipped 0, activity waiting. This observation covers the sampled times and does not provide unreported per-frame positions.

## Zulip at 2x

All five composed Zulip captures were inspected using nearest-neighbour 2x contact sheets: [page beside left pane](zulip-all-left-2x.png), [page beside right pane](zulip-all-right-2x.png), [blank page stretches](zulip-all-blank-2x.png), [input bars at image end](zulip-all-footer-2x.png). Their full PNGs and source witnesses are in the capture table.

## Lease and cleanup

The physical desktop lease was acquired at **17:26:51 UTC / 11:26:51 CST** on 2026-12-08. The last capture was fetched and hash-checked at **20:10:25 UTC / 14:10:25 CST**. The builder was restored and the lease released at **20:10:27 UTC / 14:10:27 CST**, before any subsequent record preparation. [Native release receipt](desktop-release.json), [cleanup result](desktop-cleanup.json).

The cleanup check passed with no owned work left. The private residents, test Firefox, runtime folders, extracted builds, both temporary AppImages, scratch directory and temporary builder-side evidence archive were removed. There was no putgd package installed at acquisition and none at release; system packages and the native desktop session were preserved. The wall remained enabled. Only the desktop lease was used, with regular heartbeats and extensions; no quiet lease was taken. Other sessions' shared SSH processes and projects were left untouched.

Every accepted capture PNG was verified against its inspect SHA-256 before cleanup. Failed setup and partial attempts, their JSON, the original run metadata and the new raw outputs remain in private workstation evidence. All 42 accepted capture IDs are distinct, and all 42 ended done with zero skipped frames and no loss. No retake for skipped frames was needed. The alternating controller restored the builder and released it immediately after its final fetch; pictures and publication were completed off the builder.


No product code, PR branch, installed package or GitHub comment was changed by this worker. Only this evidence record was published, from a fetched nightly checkout with the repository's evidence.py tool.
