# #2158 follow-up 4: 100 ms on X11, 16 ms on Wayland, on the real PR head (2026-11-30)

AFTER is candidate run 46325757491 (branch `candidate/2158-smooth-timer`), commit
`e4d7f04f0c62f9a49c61dac66324d36fdc44a2ba`, tree `ec6fe196dd4886b82624b02b1aa59a6a3a25e08c`, no knob: while recording the bar ticks
every 16 ms on Wayland and 100 ms on X11 (the diff to `be7a1b20e` is the platform test in `ControlBar::updateTicker`). The
ubuntu24.04 and ubuntu26.04 debs both report that commit and tree with `dirty: false` (`builds/a100-e4d7f04f0-build-info.json`,
`builds/sha256.txt`: ubuntu24.04 `a07e5774d1f0…`, ubuntu26.04 `561ac55836e3…`). BEFORE is nightly run 46301090080, commit `d1101e4b8`,
tree `2583147c…`. Debs unpacked with `dpkg-deb -x`; nothing installed or compiled. Earlier follow-ups in this record:
[1](../followup-2026-11-29-controlled-ab-and-paused-bar/FOLLOWUP.md), [2](../followup-2026-11-29-tick-sweep-m74/FOLLOWUP.md),
[3](../followup-2026-11-29-tick33-confirmation/FOLLOWUP.md).

## 1. m74 (Cinnamon X11), default governor, 36 runs

Arms B, A100 (this build, bar visible), AH (this build, bar hidden with `recording.overlay {visible:false}`), 12 rounds, rotating
order, region 0,0,1920,920, 15 s (`scripts/sweep100.sh`, `scripts/run_arm.py`). Slow-clock = mean CPU clock under 1500 MHz (20 of 36
runs; the recorder at least 1 core agrees in 36 of 36). The CPU was not pinned. Quiet lease and desktop lock held for the whole run
(quiet 2026-11-30T00:07:22Z to 00:38:28Z, desktop 00:07:23Z to 00:38:29Z). The screen was clear before the run. No run dropped a frame or set `frameRateReduced`.

distinctPerSecond mean ± sd (min), fixture late-frame fraction (mean):

| Arm | All runs: n, dps | late | Slow-clock: n, dps | late | Fast-clock: n, dps |
| --- | --- | ---: | --- | ---: | --- |
| B (200 ms) | 12, 58.59 ± 1.36 (56.21) | 0.025 | 6, 57.59 ± 1.25 (56.21) | 0.044 | 6, 59.58 ± 0.45 (58.77) |
| A100 (100 ms) | 12, **57.95 ± 2.30 (52.99)** | 0.036 | 8, **57.12 ± 2.41 (52.99)** | 0.050 | 4, 59.61 ± 0.35 (59.03) |
| AH (hidden) | 12, 57.70 ± 2.88 (51.11) | 0.035 | 6, 57.29 ± 2.50 (53.69) | 0.048 | 6, 58.11 ± 3.16 (51.11) |

| Comparison | Paired, all 12 rounds | Both runs slow-clock | Slow-clock runs, unpaired |
| --- | --- | --- | --- |
| A100 − B | −0.64 (SE 0.88), A100 lower in 6 of 12 | +0.09 (SE 1.38, n=6) | −0.48 (SE 1.07) |
| A100 − AH | +0.25 (SE 1.13), lower in 5 of 12 | +0.76 (SE 2.11, n=5) | −0.18 (SE 1.44) |
| AH − B | −0.89 (SE 0.91) | −0.37 (SE 1.40, n=5) | −0.30 (SE 1.25) |

Fixture late-frame fraction, paired: A100 − B +0.01 (SE 0.01; slow-both −0.00, SE 0.02), A100 − AH +0.00 (SE 0.02), AH − B +0.01 (SE 0.01).

Clock state per arm (slow-clock runs of 12, mean clock): **B 6 (1514 MHz), A100 8 (1331 MHz), AH 6 (1483 MHz).**

Reading it: **100 ms is level with BEFORE and with the hidden bar on m74.** The differences are inside the noise (all within about 1 SE of zero,
A100 lower than B in 6 of 12 pairs, not 10 or 12 as at 16 ms and 33 ms), and A100 is level with B in fast-clock runs (+0.03) and
slow-clock runs (−0.48, SE 1.07; paired +0.09). The hidden-bar arm had the worst single run this time (51.11, a fast-clock
run), so isolated bad runs happen in any arm. This matches the sweep's T100 arm (−0.27 overall, +0.5 slow).
Frames: all 36 mid-recording fixtures are uncovered (`m74/frames/all-36-mid-recording-frames-montage.png`); the bar strip is
the visible bar in all 12 B and 12 A100 frames (dark fraction 0.594 and 0.609) and empty in all 12 AH frames (0.000);
`m74/frames/arm-bar-strips.png` shows one per arm (B, A100, AH hidden). `m74/summary.txt`, `m74/all-runs.csv`, `m74/results/`.

**The bar's update rate:** X Damage on the bar window ("put.gd recording controls", 848x52) for 5 s mid-recording in two runs of this
build: **10.2 updates a second** both times, each of about 3,700 pixels (the time label), against 62.6 a second at 16 ms and 5.2 for
BEFORE earlier (`m74/damage/*.json`). So it ticks 10 a second.

## 2. k72 (Plasma Wayland): the bar commits about 60 a second

`strace -f -e trace=sendmsg` on the exact `putgd-record` PID, 3 s of counting then Pause, a 1 s settle and a 5 s pause, three
alternating rounds, region 200,120,1200,600 (`scripts/pause_strace.py`; raw files kept this time in `k72/strace/`: `*-strace.txt`
are the traces, `*-strace.json` the counts):

| Round | Build | Wayland requests in 3 s counting | in 5 s paused |
| ---: | --- | ---: | ---: |
| 1 | before | 5 | 0 |
| 1 | after | 174 | 0 |
| 2 | after | 173 | 0 |
| 2 | before | 3 | 0 |
| 3 | before | 6 | 0 |
| 3 | after | 164 | 0 |

So the bar commits 55 to 58 times a second while counting (with strace attached, which slows the helper; 16 ms is about 60), against 1 to 2
a second for BEFORE, and nothing while paused. All sessions were `paused` at the end of the window.

## 3. Clips

Same sequence as before (counting 4 s, Pause, 4 s paused, Resume, 4 s counting, Stop; `putgd-cli`
`recording.start/pause/resume/stop`; region 200,120,1200,600). MP4 (H.264, 60 fps), WebP (60 fps) and GIF (25 fps), 13.7 s each, 900x90 around
the bar (`clips/`, `stills/`).

* **k72 (Plasma, KWin 6.6.6), `clips/k72-a60-bar.*`:** the capture tool is a second put.gd resident (the BEFORE build's recorder,
  60 fps, whole monitor), as before. Still `stills/k72-a60-bar.png` (`0:03.750`) and
  `stills/k72-a60-full.png`. Frames of the bar crop that change by more than 40 pixels while counting: 59.7 a second in both counting
  phases. While paused the crop also reads 59.7 changed frames a second in this clip, in a band y 8 to 24 above the bar
  (the region's frame and the bar's top edge), not in the bar's text; the strace above shows the bar commits nothing in the pause, so
  this is the capture, not a bar repaint (the 33 ms clip had 5.3 changed plus about 54 small-difference frames a second in the pause).
* **m74 (Cinnamon X11), `clips/m74-a100-bar.*`:** GStreamer `ximagesrc` (`use-damage=false`, 60 fps, cropped to 900x90 at 180,712)
  to x264, run by `scripts/bar_clip_x11.py` (m74 has no ffmpeg; this is the same capture path as x11grab). The recorded region
  is 200,120,1200,600 and its bar sits just below it. Still `stills/m74-a100-bar.png` (`0:02.332`). Frames of the 900x90 crop that change by more than 40
  pixels a second: 12.3 in both counting phases (10 ticks a second plus capture jitter; another 1.7 to 3.7 a second differ by fewer than 41 pixels), 2.0 in the pause.
  The clip has 916 frames at 60 fps; the bar's dot is red from 1.6 s to 13.6 s.
* `stills/two-a-bars.png` stacks the k72 and m74 bars.

## Limits

* One m74, clock state left as found (A100 landed slow in 8 of 12, B and AH in 6 of 12), 12 rounds per arm; at this size the test can only
  rule out a drop of about 2 fps or more (SE about 0.9 to 1.1), not a drop under 1.
* The k72 strace counts are with strace attached; the clip's 60 a second is the capture's.
