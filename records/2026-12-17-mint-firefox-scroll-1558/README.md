# Firefox scrolling over a rescaled diagram on Mint Cinnamon

December 17, 2026. Scoped check for [#1558](https://github.com/patrick-hudson/put.gd-desktop/issues/1558)
and [#2681](https://github.com/patrick-hudson/put.gd-desktop/pull/2681).
The candidate follows the measured 595-row step when a paragraph above the
redrawn diagram stays visible. It still loses the page over a rescaled
picture without enough stable landmarks. This is an open limit.

## Setup

Physical m74, Linux Mint 22.3, Cinnamon 6.6.9 on X11, Firefox 162.0.1 in a
fresh kiosk profile per trial. The desktop remained on the display wall.
Each trial used an owned local page, verified window title and PID, real
XTest wheel events and the production recording helper in manual mode
through test_scroll_capture_driver. No upload. The first launch lacked a
display session type and stopped before capture. The rerun set
XDG_SESSION_TYPE=x11 and XDG_CURRENT_DESKTOP=X-Cinnamon.

CMake dev preset, nightly dc56793365bc48b13859f584e6b003e22501b224 and
candidate 28d0b2cd269d03f54deb84da61b5e89348817e24. The default X11 source
requests 60 fps. For the separate live 30 fps trials the lab copy set
source.fps to 30 when assigning the X11 rectangle in ScrollCapture.cpp.
This setting is absent from the PR. The 30 fps candidate used the revised
tracker and retained the base build label. The native candidate was rebuilt
with its own commit and tree. The dev scroll_tracker_contract passed.

## Reading the results

The 704-pixel-wide selection was 840 rows high except for the 342-row
image-only controls. A binary row counter outside the selection gave the
page position independently. A second X11 reader sampled the counter and
the selected pixels together. The helper logged timestamps, positions
and a reduced checksum every sixteenth row. Checked counts non-skipped
frames whose checksum corresponded to one observed position. This is
partial coverage. The readers can see different frames and a reduced
checksum can collide. No checked position was wrong. Each saved RGB pixel
was compared with the renderings observed at that page coordinate. Expected
height is the largest measured advance plus selection height. It describes
the wheel sequence, not the whole web page.

Source fps is the reported delivery rate at the requested rate. Read fps is
the rate the session processed. Lost frames count tracker results in the lost
state. Recoveries count times the session found the page again. The baseline
native fast run fell back to 30 fps after missing frames.

- a and y are native nightly and candidate runs. b and e are their live
  30 fps counterparts. Mix used 17 groups of one to five notches with
  0.22 to 0.50 seconds between groups. Image crossed tall scaled rulers
  with three notches every 480 ms. Fast used five every 190 ms. Reverse
  included three groups of three upward notches before continuing down.
  The extra brecover trial reversed five fast groups and resumed, with
  no loss to recover from.
- c and d are controlled live 30 fps nightly and candidate runs. z repeats
  the two anchored cases on the native candidate. Wheel events stepped
  through captured synthetic Firefox renderings, switching pictures at
  the measured redraw. These pages reproduce the pixel transition on
  demand. Firefox itself chose when to redraw on the other pages.
  Fast crossed 595 rows with 245 rows in common. Anchor crossed 20 rows
  with unchanged text. Image used the lower 342 rows of that same scene.
  Back traversed the fast transition in both directions before returning.

| Run | Source fps | Read fps | Frames | Checked | Skips | Lost frames | Recoveries | Saved / expected | Unmatched pixels |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| amix | 60.1 | 54.2 | 404 | 392 | 0 | 0 | 0 | 7602 / 7602 | 0 |
| aimage | 60 | 55.4 | 509 | 498 | 0 | 0 | 0 | 7464 / 7464 | 0 |
| afast | 53.6 | 39.3 | 145 | 123 | 17 | 15 | 0 | 6414 / 7740 | 0 |
| areverse | 60.1 | 55.6 | 494 | 490 | 0 | 0 | 0 | 5808 / 5808 | 0 |
| bmix | 30.1 | 29.5 | 223 | 214 | 0 | 0 | 0 | 7602 / 7602 | 0 |
| bimage | 30 | 29.6 | 273 | 270 | 0 | 0 | 0 | 7464 / 7464 | 0 |
| bfast | 30.1 | 27.9 | 103 | 101 | 0 | 0 | 0 | 7740 / 7740 | 0 |
| breverse | 30 | 29.6 | 265 | 259 | 0 | 0 | 0 | 5808 / 5808 | 0 |
| brecover | 30.1 | 29.3 | 185 | 176 | 0 | 0 | 0 | 8016 / 8016 | 0 |
| cfast | 30.1 | 27.1 | 128 | 72 | 55 | 54 | 0 | 1200 / 2095 | 0 |
| canchor | 30.1 | 28.8 | 137 | 137 | 0 | 0 | 0 | 1520 / 1520 | 0 |
| cimage | 30 | 24.8 | 119 | 76 | 43 | 42 | 0 | 702 / 1022 | 0 |
| cback | 30.1 | 26 | 189 | 110 | 79 | 77 | 1 | 1200 / 2095 | 0 |
| dfast | 30.1 | 29.5 | 141 | 140 | 0 | 0 | 0 | 2095 / 2095 | 0 |
| danchor | 30.1 | 29 | 136 | 135 | 0 | 0 | 0 | 1520 / 1520 | 0 |
| dimage | 30 | 25.1 | 117 | 71 | 45 | 44 | 0 | 702 / 1022 | 0 |
| dback | 30 | 28.1 | 206 | 198 | 7 | 6 | 1 | 2095 / 2095 | 0 |
| emix | 30.1 | 26.9 | 205 | 187 | 11 | 10 | 0 | 7051 / 7602 | 0 |
| eimage | 30 | 29.7 | 272 | 258 | 0 | 0 | 0 | 7464 / 7464 | 0 |
| efast | 30.1 | 24.4 | 90 | 74 | 11 | 10 | 0 | 7059 / 7740 | 0 |
| ereverse | 30.1 | 29.6 | 264 | 259 | 0 | 0 | 0 | 5808 / 5808 | 0 |
| zfast | 60.1 | 56.4 | 267 | 267 | 0 | 0 | 0 | 2095 / 2095 | 0 |
| zanchor | 60.3 | 57.5 | 265 | 264 | 0 | 0 | 0 | 1520 / 1520 | 0 |
| ymix | 60.1 | 45.8 | 346 | 325 | 10 | 9 | 0 | 7086 / 7602 | 0 |
| yimage | 60.1 | 55.8 | 505 | 499 | 0 | 0 | 0 | 7464 / 7464 | 0 |
| yfast | 60.2 | 51.5 | 188 | 182 | 0 | 0 | 0 | 7740 / 7740 | 0 |
| yreverse | 60 | 54.6 | 486 | 479 | 0 | 0 | 0 | 5808 / 5808 | 0 |

## Replays and limits

The 122 retained f9 samples passed their SHA-256 checks. Nightly placed
the sequence correctly with zero skips or losses. Two replays sampled
the last available picture on 30 Hz clocks staggered by 1/60 second,
212 samples each including repeats. Both passed. All three outputs
matched observed pixels at 704 × 7,602. These are offline checks.

In afast the session advanced from 5,574 to 6,169, missing the separately
sampled frame at 6,010. Keeping that intermediate frame in a replay hides
the loss. With that frame omitted, the revised tracker followed all 60
samples to 6,900 with no skips or wrong placements. The live cfast and
dfast pair reproduces the same change of 35,774 pixels in 115 overlapping
rows. The controlled backtracking case recovered once on each build.
Only the candidate completed it.

The unforced runs do not switch filters at the same positions every time.
The five b runs had no overlap changes. In emix, the independent reader
observed an intermediate frame at 6,224 while the helper saw 6,211 to
6,478. Replaying the gap on nightly reproduced the loss. The ordinary
search proposed 268 instead of 267. A diagnostic check of the correct
position found only 90 of 527 saved tiles agreeing, below the 40% veto
threshold. Nightly also stopped at 6,219 on the efast samples and 6,246
on ymix. The ymix run first crossed an anchored redraw at 5,801 to 5,844
before losing the page on a second redraw. These results establish a
specific fix and do not establish a general 30 fps solution.

The native helper SHA-256 values were
`9a2d5c9dcb8d6a4501d0e67ec10575f11442eba4bc9c7e7f860229f0196cd80e`
on nightly and
`16a67522cd6b18080b90322d02de82fe6668c910752b1651d3a3cf6c52450e54`
on the candidate. Raw synthetic inputs, outputs, timings, commands and
saved-image hashes remain private on m74 under `work/tmp/q.8Bgg`.
The final desktop cleanup check released the lock at 01:38:45 UTC
and the scoring lease ended at 01:39:14 UTC. The installed package
was unchanged.
