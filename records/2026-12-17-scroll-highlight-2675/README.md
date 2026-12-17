# Highlighted chat messages beside a fixed pane

[Issue #2675](https://github.com/patrick-hudson/put.gd-desktop/issues/2675) concerns a strip 13 pixels wide that sometimes lost its highlight. In the synthetic Firefox chat, the five page pixels in a cell shared with the left pane inherited the colour of the first whole cell. When that cell had no usable observation it took the colour above it. [Code PR #2688](https://github.com/patrick-hudson/put.gd-desktop/pull/2688) repairs this during composition. [Design PR #2689](https://github.com/patrick-hudson/put.gd-desktop/pull/2689) describes the limits.

## Builds and scope

- Baseline [204c00197](https://github.com/patrick-hudson/put.gd-desktop/commit/204c00197f498de2e1e62abfb03aff54eb8ce74e), [CI AppImage build](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/49967810835).
- First attempt [b37fa6a53](https://github.com/patrick-hudson/put.gd-desktop/commit/b37fa6a5375604582febefc71088447468bba763), tracker only. This is r1 in the reconstruction.
- Second attempt [022c9cd40](https://github.com/patrick-hudson/put.gd-desktop/commit/022c9cd403f771be6464d08f61ebcd203d08d793), tracker only.
- Final [f9cf4ea68](https://github.com/patrick-hudson/put.gd-desktop/commit/f9cf4ea68ca8bea272bfdbd4d31898416d92cec9), [CI AppImage build](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/49975144427).

The physical desktop ran Aurora Fedora 45, KWin 6.8.4 Wayland and Firefox 162.0.1 with disposable private profiles. The tracker comparisons ran in Fedora 45 Toolbx on the same host. Scope is the synthetic scene and the saved browser corpus. These results do not certify a release or other desktops.

## Tracker regression

An initial standalone link of the full tracker test lacked ScrollSession. The complete build linked the tracker, ScrollSession, generated catalogue and project string and logging sources. The initial test caught the lost margin between two end screens. Independent Gemini 4 Neon review identified missed overlap rows and incomplete end-screen copies. The extended test checks every moving row including both bar overlaps, a highlight in the upper half of the last screen and separate ink beside the margin, with and without a highlight on the first screen. The baseline and first attempt failed. The second attempt passed the expanded workload. A recheck found that a retained cell could be ignored if its neighbour was missing. The final tracker checks the cells independently. It passed the full scroll_tracker_contract workload. Temporarily removing the colour guard caused the revised ink test to fail at x99, y960, where the orange stroke spread into the margin.

In a separate negative probe, a coloured stroke replaced the only source pixel over a gap where the colour above was already wrong. The fallback retained that earlier colour beside the stroke. The repair only uses known margin colours. It does not try to infer a new background from ink.

All 66 recovered historical three-pane checks from 76ae3c202 passed on both baseline and revision. Of the 19 [scenes with regional counts](historical.csv), four stayed exact and 14 improved to zero differences. The right-edge marker scene retained its original 564 and 704 differing pixels in two regions, within that test's tolerances.

## Replay

The [160 saved corpus3 sequences](replay.csv), including Chrome Stack Overflow, produced identical PNGs and 28,165 identical frame records on the baseline and revised tracker. Both earlier attempts also matched the baseline. Hashes cover each PNG and the sorted-key JSON serialization of its frames after removing only the per-frame duration in ms.

The [combined run](combined-replay.csv) compares [e681b249b](https://github.com/patrick-hudson/put.gd-desktop/commit/e681b249b781f194870f8b2baeba857193873c15), including #2692, with the local merge tree b8fd6cf4ea20a97a4927ca60d6769bb3229efe72 containing #2688 as well. All 160 images and 28,165 frame records were identical. The combined contract passed. One further tracker contract on #2688 plus [#2696](https://github.com/patrick-hudson/put.gd-desktop/commit/47ff87dbcfe3d32854b7a08cde4296666d5bad0e) passed on merge tree 655ea9449bd115bbc38b34136ed8a64b54e0d4c0. These are tracker comparisons separate from native AppImage testing.

## Reconstructed timing cases

The synthetic chat from the [earlier bar tests](https://github.com/patrick-hudson/put.gd-evidence/tree/c80a4576dc287d6745410ca22369ddc0b6e7384c/records/2026-12-17-scroll-bars-2663) supplied page pixels. A harness moved the message area through 4,200 pixels behind fixed panes and bars, using generated steps. All 4,979 margin rows at y60–5038 were cross-checked against fresh overlapping Firefox viewports. One row at y1544 in the old saved page lacked the left end of a divider. The [reconstruction](reconstruction.csv) uses the live margin as input and reference, including that divider.

All eight step sizes gave the expected 5,103 rows and zero misplaced frames. Margin counts cover x219–231 at y903–4199 inclusive. Missing highlight pixels are a subset of that count. Outside-middle counts cover the same columns in the remainder of y60–5038. Detail covers x232–1396 and the border is x218 over the entire measured height. The final tracker had zero middle-margin errors across all eight steps. At steps 11 and 28, both baseline and revision had 39 differing margin pixels outside the middle. Both had 160 differing detail pixels at step 11.

## Live Firefox

The AppImages matched their CI archive digests and clean source commits and trees. [Builds](builds.json) and [image hashes](images.sha256) identify the two executables. All captures used a selected 1604 × 903 region and real wheel input in owned Firefox windows, with the same seeded 220-message chat and the same initial page pixels. Initial preflight comparisons also picked up differences in the desktop shadow and rounded window corners. The check stopped before capture both times. After visual inspection the corrected preflight compared the interior of the window, omitting the outer eight pixels on each side and six shadow rows underneath. The capture region did not change.

The operator finished each run with Done. A result of `done` does not demonstrate automatic end detection. Capture labels use before for the baseline and after for the final revision.

- Run 1 used 570 wheel inputs and stopped partway through the chat. It sampled densely around both originally reported rows.
- Runs 2 and 3 used 1,400 wheel inputs. The first 50 delays were 250 ms and 120 ms respectively, then both followed the same timing sequence with the last 600 pixels advancing one to three pixels at a time.
- Runs 4 and 5 used a separate copy of the same scene. Its wheel handler advanced 23 and 112 pixels per positive wheel event respectively and capped the scroll offset at 4,200. Firefox can deliver multiple events per input. The measured viewport offsets, rather than a predicted count of events, identify the page rows.

### How to read the comparisons

Each sample was aligned to the saved image by exact matches on more than 100 distinct rows of message content from x280–1149. The left edge was excluded from alignment. [Margin counts](margin.csv) compare x219–231 over the union of the rows seen in these samples, counting each row once and requiring overlapping samples to agree. Missing and extended highlights compare against the chat's highlight colour. Rows outside the sampled intervals are untested.

[Individual highlights](highlights.csv) cover messages fully visible in a viewport, with repeat observations retained. [Capture measurements](measurements.json) give the operation IDs, saved PNG hashes, frame counts and pixel comparisons. The detail check covers the rest of each highlighted row at x232–1396. It reports the pointer area at x797–819, y435–466 and the scrollbar area at x1393–1396 separately. Control comparisons use the starting topic, the four rows below it at y44–47, the last 58 rows of the final viewport, and x233–262 across its last 600 scrolling rows. The join check counts four input-bar colours at y840–902.

### Results

All ten runs finished with zero skipped frames and no lost end state. Each pair had identical sampled offsets. Topic, below-topic, footer and square-strip comparisons were exact. On fully visible highlighted messages, there were no differences in the message detail outside the pointer and scrollbar regions.

| Run | Output height | Sampled scrolling rows | Baseline margin errors | Final margin errors |
| --- | ---: | ---: | ---: | ---: |
| 1 | 13,899 | 5,724 | 52 | 52 |
| 2 | 16,297 | 16,204 | 21 | 52 |
| 3 | 16,297 | 16,204 | 13 | 52 |
| 4 | 5,103 | 4,050 | 559 | 0 |
| 5 | 5,103 | 4,666 | 20,904 | 0 |

Both fixed-step runs reproduced highlight errors on the baseline. Run 4 lost 442 highlight pixels and extended the highlight over 117 ordinary pixels. Run 5 lost 91 highlight pixels, extended the colour over 20,800 ordinary pixels and missed 13 divider pixels. Neither fixed-step run showed any of these errors with the final build. In the [lost highlight](fixed-4.png) and [overextended highlight](fixed-5.png) crops, the four strips from top to bottom show baseline viewport, baseline capture, final viewport and final capture.

The three natural-wheel pairs did not reproduce a lost highlight on either build. In each full run all 23,179 margin pixels of the 24 highlighted messages matched the viewport. Two previously saved failures from #2663 did differ from the current viewport, by 845 pixels at [y1697](message-1697.png) and 832 at [y3718](message-3718.png). In each six-strip crop the order is fresh viewport, historical failure, fresh baseline run 2 and final runs 1, 2 and 3.

Other margin differences remain. In run 1 both builds retained 39 pixels of bar colour at x219–231, y845–847. In runs 2 and 3 only the final build showed those 39 pixels, so these runs do not establish identical first joins. The frequency of this intermittent fragment is unknown. At y1544 all six natural-wheel captures missed 13 pixels of a one-row divider. Baseline run 2 also differed by eight pixels at y15649. These comparisons support the highlighted-message repair only.

### Cleanup

The private run directories were exported and checked against SHA-256 manifests before removal on Aurora. The lab desktop was restored, the private Firefox and application processes and runtimes were checked and the display wall remained available. The three desktop sessions released their locks on December 17 at 03:59:42, 04:20:37 and 04:46:24 UTC. The last quiet lease was released at 04:46:24 UTC.
