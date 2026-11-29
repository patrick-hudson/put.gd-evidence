# #2158 follow-up: m74 three-arm A/B and the paused bar on KDE (2026-11-29)

Follow-up to [README.md](../README.md) of this record. Same builds (BEFORE `d1101e4b8`, tree `2583147c…`; AFTER
`fe89577ed`, tree `1c1cca66…`, the packages already in the record's `builds/`). **The PR head has moved on since:**
`origin/fix/2158-smooth-recording-timer` is now `552aa5a19` (two source commits after `fe89577ed`: `c06896c8d` "stop the
bar's count when frames stop, and end on the clip's time" and a test change). Nothing here tests that head; a candidate
build of it would need the same runs.

Lock session `i2158-sonnet-fd0f7fd0`, owner `i2158-lab`. m74: desktop lock 2026-11-29T20:25:10Z to 21:29:29Z and quiet
lease 20:25:09Z to 21:29:28Z (held for the whole run). k72: desktop lock 20:26:27Z to 20:38:36Z.

## Short result

1. **On m74 the visible, ticking bar does cost frame rate when the CPU runs slow, and hiding it gives the rate back.**
   With the default governor, 36 interleaved runs (12 rounds, three arms, rotating order):

   | Arm | distinctPerSecond (mean ± sd, min–max) | Recorder CPU (cores) | cinnamon CPU (cores) | Host busy | dropped / fallback |
   | --- | --- | --- | --- | --- | --- |
   | B (BEFORE) | 58.71 ± 1.24 (55.23–59.87) | 1.11 ± 0.29 | 0.16 ± 0.03 | 0.51 | 0 / none |
   | AV (AFTER, bar visible) | **53.94 ± 4.81 (42.17–59.87)** | 1.21 ± 0.24 | 0.17 ± 0.03 | 0.54 | 0 / none |
   | AH (AFTER, bar hidden) | 59.10 ± 0.47 (58.38–59.94) | 1.14 ± 0.25 | 0.16 ± 0.03 | 0.53 | 0 / none |

   Paired per round: **AV − B = −4.77 fps (sd 5.20, SE 1.50), AV lower in 10 of 12 rounds. AV − AH = −5.17 (sd 5.01, SE
   1.45), lower in 10 of 12.** AH − B = +0.39 (SE 0.38). So the loss follows the bar being visible and ticking; the
   AFTER build with the bar hidden is as good as BEFORE. No run dropped a frame or set `frameRateReduced`.
2. **The loss only shows when the m74 CPU runs slow (the "two states" of the earlier run).** Run to run the CPU
   either sits near 1.1 GHz (recorder at about 1.3 cores, host busy 0.58; 27 of 36 runs) or near 1.9 to 2.1 GHz
   (recorder at about 0.7 core, host busy 0.36; 9 of 36). It is not the build: it flips in all three arms. In the fast
   state B 59.58, AV 59.84, AH 59.46 distinct fps (n=4, 2, 3). In the slow state **B 58.28 ± 1.31 (n=8), AV 52.76 ±
   4.41 (n=10, min 42.17), AH 58.99 ± 0.38 (n=9)**, and the fixture's own late-frame fraction is 0.03, 0.127 and 0.021.
3. **With the CPU pinned to full speed the difference is gone.** governor and energy_performance_preference set to
   `performance` for 10 rounds (30 runs, all at 2.87 GHz, recorder about 0.5 core, host busy 0.28): B 59.84 ± 0.11, AV
   58.93 ± 2.38, AH 58.12 ± 2.49. Paired AV − B = −0.91 (SE 0.80), AV − AH = +0.81 (SE 1.13), AH − B = −1.72 (SE
   0.81). One AV run dipped (51.81) and three AH runs dipped (52.86, 56.75, 54.36); the hidden-bar arm dips as often, so
   those dips are not the bar.
4. **The AFTER bar does not repaint while paused on KDE** (k72, KWin 6.6.6): `strace` on the exact helper PID shows
   0 Wayland `sendmsg` calls in a 5 s pause in 5 of 6 runs and 1 in the sixth, against 136 to 165 in 3 s of counting
   (AFTER) and 3 to 9 (BEFORE). I could not get lossless frames: KWin's ScreenShot2 refused a script (`NoAuthorized`) in
   three attempts with a restricted desktop entry for the interpreter.

What I did not find: what makes the CPU pick the slow state (below).

## 1. m74 controlled A/B

Method: `scripts/run_arm.py` wraps `tools/lab/fluidity_run.py record` (60 fps, 15 s, region 0,0,1920,920, fixture, primed
private config, `--no-notifications`, mid-recording VNC frame per run) and adds, per run: the exact `putgd-record` PID's
utime+stime over the window, the exact `cinnamon` PID's and the `Xorg` PID's over the same window, the machine's busy
share, CPU frequency (mean of all cores, once a second), maximum temperature, and for arm AH
`recording.overlay {visible: false}` right after `recording.start` (the reply says the session is still `recording`). `scripts/arms.sh`
rotates the three arms per round (BVH, VHB, HBV, …), one run directory each. Before starting I took a frame: no
window, dialog or banner on screen.

* **AH really is hidden:** the bar strip of every AH mid-recording frame (22 of 22) has 0.000 dark pixels; AV frames
  0.609 and B frames 0.594 (`m74-arms/frames/ah-bar-strips.png`, `av-bar-strips.png`, and each run's frame
  `m74-arms/frames/<run>-mid-recording.png`).
* No run had a popup or window on the fixture: I looked at the montage of all 69 mid-recording frames (`m74-arms/frames/all-69-mid-recording-frames-montage.png`); the fixture is uncovered in each.
* Runs: `m74-arms/results/*.json` (`a-rN-ARM` default governor, `a-idle-ARM` idle test, `p-rN-ARM` pinned CPU),
  `m74-arms/all-runs.csv`, `summary-a.txt` and `summary-p.txt` (per arm, per round, paired differences, per-state
  tables), logs in `m74-arms/logs/`.
* Muffin/cinnamon CPU did not move with the arm (0.16, 0.17, 0.16 cores; paired AV − B +0.01, SE 0.01), nor did Xorg's
  (0.31, 0.33, 0.32). The cost is not visible as CPU in the recorder, Muffin or X; the display pipeline gets later (the
  fixture's late-frame fraction in the slow state: B 0.030, AV 0.127, AH 0.021).

### What flips the CPU state (not settled)

Checked in the 36 default-governor runs, nothing separates the two states except the clock itself:

* frequency: slow state 1.10 GHz mean (floor 0.80), fast state 1.96 GHz; package power 13.7 W against a 35 W limit
  (`m74-arms/logs/rapl-package-energy-uj.log.gz`, 1 Hz package energy counter), no thermal or power throttle counters (`thermal_throttle/*` all 0), temperature 61.4 vs 61.1 C
  (the same);
* not the arm (slow in 8 of 12 B, 10 of 12 AV, 9 of 12 AH), not the position in the round (9 of 12 in each of the
  three positions), not the gap since the previous run (46.7 s vs 46.3 s), not the first run after idle: after a 380 s
  idle the first run was slow (947 MHz), as were the next (1.2 GHz) and then fast (1.82 GHz) (`a-idle-*`);
* sequence (l = fast, H = slow): `llHHHHllHHHllHlHHHHHlHHHHHHHHHHHHHlH`. The host drifted into the slow state and mostly
  stayed there; `intel_pstate` is active with HWP (powersave, preference `balance_performance`), so the clock is the
  CPU's own choice and was not logged beyond the mean.
* Setting governor and preference to `performance` removed the state completely (30 of 30 runs fast). Pinning is the
  control; it was set and restored by `scripts/cpupin.sh` (I restored by hand because its "off" wrote the preference
  before the governor and was refused: bug in the script, final values identical to the saved ones).

## 2. k72: does the AFTER bar repaint while paused?

Lossless frames were not available. A restricted desktop entry for `python3` (the form put.gd's own entries use, with
and without `NoDisplay`, KSycoca rebuilt with the session's real environment) did not authorise a script to call
`org.kde.KWin.ScreenShot2` (`NoAuthorized`, `scripts/pause_probe.py`), and put.gd's recorder has no lossless setting.
So I counted the cause instead of the pixels: `scripts/pause_strace.py` runs the subject (region 200,120,1200,600),
attaches `sudo -n strace -f -e trace=sendmsg` to the exact `putgd-record` PID, counts `sendmsg` calls on the helper's
Wayland socket (fd 5) for 3 s of counting, then Pause, a 1 s settle and a 5 s pause. A surface commit is a request on
that socket, so a bar that repaints while paused shows up here, and nothing else in the helper talks to the compositor.

| Round | Build | sendmsg in 3 s counting | sendmsg in 5 s paused |
| ---: | --- | ---: | ---: |
| 1 | before | 8 | 0 |
| 1 | after | 165 | 0 |
| 2 | after | 136 | 0 |
| 2 | before | 3 | 0 |
| 3 | before | 9 | 0 |
| 3 | after | 150 | 1 |

All six sessions were `paused` at the end of the window (`k72-paused/data/*-strace.json`, raw `*-strace.txt`). So the
AFTER bar commits no more while paused than the BEFORE one. The 16x1 pixel row seen at 54 frames a second in the
earlier AFTER pause clip is therefore not a repaint by the bar: it is the capture's encoder, on frames KWin keeps
delivering. (Counting with strace attached runs slower than 60 a second, about 45 to 55 a second, which is expected.)

`scripts/pause_wl.py` (`WAYLAND_DEBUG=1`) is kept as the first attempt: the resident reads the helper's stderr
separately, so it saw 0 requests.

## Limits

* One host and one CPU model (i5-6500T, Cinnamon X11, `vah264lpenc`); the slow-clock state was 27 of 36 runs under the
  default governor, so it is the host's normal condition, not a rare one.
* The paired standard errors treat the 12 (or 10) rounds as independent.
* This is the `fe89577ed` build; the PR head is `552aa5a19`.
* The AH arm's overlay hide also hides what the overlay draws (dim strips, ring) outside the area, not only the bar.
