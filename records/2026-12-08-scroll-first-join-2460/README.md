# Scrolling capture: the first screen's input bar at the first join, before and after PR 2460

PR 2460 stops a scrolling capture from drawing the first screen's input bar a second time, right below the first screen and over the page's text (issue 2458). It does not remove the fault entirely; this record shows by how much it reduces it on a real desktop.

## Result

| Build | Captures with the first screen's bar fragment at the first join |
|---|---|
| Nightly `c4652cbba` (26.1208.8361-nightly) | 5 of 8 (and one more with a partial strip of the field and bar) |
| PR 2460 at `606ca6df4` (26.1208.8364-dev+g606ca6df4f3e) | 2 of 8 |

- **What remains with PR 2460:** the input field's own text ("driftwood |", with its caret), drawn over message 12. On this page, the tracker groups the field's text with a list over the page and draws it from the first screen.
- **The other 6 captures with PR 2460:** the first join is clean.
- **Every capture:** reached the page's end (16,297 rows), ended `done`, and skipped no frame.
- **Page body:** exactly equal between the builds in 6 of the 8 pairs. The other 2 differ by 96 pixels, where nightly's bar-colour dots became page pixels with the PR.

[pair-4-join-before-vs-after-2x.png](pair-4-join-before-vs-after-2x.png): a typical pair. Nightly draws the bar again over message 12, and the PR shows the page.

[first-join-before-vs-after-2x.png](first-join-before-vs-after-2x.png): nightly's worst capture beside the PR's capture 7, which still has the field's text.

## Desktop and procedure

- **Desktop:** aurora-amd, Aurora testing-45.20261101.2, Plasma/KWin 6.8.2 Wayland, physical 1920x1080 display.
- **Browser:** Firefox 161.0.1 Flatpak with an isolated profile.
- **Builds:** official CI AppImages, run in isolation. Nothing was installed.
- **Scene:** the three-pane chat fixture and crawl wheel list of record `2026-12-08-scroll-colour-votes`, with the same geometry, region and pointer.
- **Order:** captures alternated between the builds (nightly 1, PR 1, nightly 2, ...). One original pair was excluded because Firefox's restore-session bar moved the page by 46 px, and was retaken.
- **When:** 2026-12-08, 21:05 to 22:17 UTC (15:05 to 16:17 US Central, CST).

[desktop-report.txt](desktop-report.txt) has the per-capture table. It gives each capture's field, bar, edge and wallpaper pixel counts at the first join, and its footer difference against the live end witness. It also records the strip under the topic bar from issue 2461, which shows in nightly 6 of 8 and PR 7 of 8 ([topic-strip-worst-2x.png](topic-strip-worst-2x.png)).

Every capture's crop of its first join at 2x is in `*-crawl-N-join-2x.png`, and its `scroll.inspect` result is in `*-crawl-N-inspect.json`. The AppImage file names, SHA-256 and live build identity are in [appimages.json](appimages.json).
