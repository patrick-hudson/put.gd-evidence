# #2158 follow-up 3: the 33 ms tick on the real PR head (2026-11-29)

Builds. AFTER (A33) is candidate run 46320056851 (branch `candidate/2158-smooth-timer`), commit
`be7a1b20e2ff48b7eec08f05747f0250c15cbcb4`, tree `5cbf94ab5b61a06369ea85fdbaab824526307559`: the recording tick is
fixed at 33 ms (the diff to `552aa5a19` is the interval line in `ControlBar::updateTicker` and two comments). BEFORE is
nightly run 46301090080, commit `d1101e4b8`, tree `2583147c…` as before. The `build-info.json` of the ubuntu24.04 deb is in
`builds/`; the ubuntu26.04 deb and the AppImage report the same commit, tree and `dirty: false`. sha256 in
`builds/sha256.txt` (A33 ubuntu24.04 `c7df908292de…`, ubuntu26.04 `5eaaca48379b…`, AppImage `7c752a35047b…`). Debs unpacked
with `dpkg-deb -x`, AppImages extracted; nothing installed or compiled.

Earlier records: [first follow-up](../followup-2026-11-29-controlled-ab-and-paused-bar/FOLLOWUP.md),
[tick sweep](../followup-2026-11-29-tick-sweep-m74/FOLLOWUP.md).

## 1. m74 confirmation (default governor, 45 runs)

Same setup as the sweep: region 0,0,1920,920 over the fixture, 15 s, three arms B, A33 (bar visible), AH (A33 build, bar
hidden with `recording.overlay {visible:false}`), 15 rounds, rotating order (`scripts/sweep33.sh`, `scripts/run_arm.py`).
Slow-clock = mean CPU clock under 1500 MHz (28 of 45 runs; recorder at least 1 core agrees in 44 of 45). The CPU was not
pinned. Quiet lease and desktop lock held the whole run (quiet 2026-11-29T23:04:35Z to 23:41:51Z, desktop 23:04:37Z to
23:41:52Z). The screen was clear before the run. No run dropped a frame or set `frameRateReduced`.

distinctPerSecond mean ± sd (min), fixture late-frame fraction (mean):

| Arm | All runs: n, dps | late | Slow-clock: n, dps | late | Fast-clock: n, dps |
| --- | --- | ---: | --- | ---: | --- |
| B (200 ms) | 15, 58.50 ± 2.11 (51.71) | 0.025 | 6, 57.53 ± 2.83 (51.71) | 0.045 | 9, 59.14 ± 1.00 (56.88) |
| A33 (33 ms) | 15, **56.69 ± 2.70 (49.08)** | 0.059 | 12, **55.98 ± 2.56 (49.08)** | 0.072 | 3, 59.53 ± 0.41 (58.96) |
| AH (hidden) | 15, 58.55 ± 1.91 (52.66) | 0.026 | 10, 57.98 ± 2.11 (52.66) | 0.036 | 5, 59.69 ± 0.24 (59.29) |

| Comparison | Paired, all 15 rounds | Paired, rounds where both runs were slow-clock | Slow-clock runs, unpaired |
| --- | --- | --- | --- |
| A33 − B | **−1.81 (SE 0.89)**, A33 lower in 12 of 15 | −2.67 (SE 2.15, n=6) | −1.56 (SE 1.48) |
| A33 − AH | **−1.86 (SE 0.89)**, lower in 11 of 15 | −0.94 (SE 0.62, n=8) | −2.00 (SE 1.04) |
| AH − B | +0.05 (SE 0.81) | +0.33 (SE 4.03, n=3) | +0.45 (SE 1.45) |

Fixture late-frame fraction, paired: A33 − B +0.03 (SE 0.02; slow-both +0.05, SE 0.04), A33 − AH +0.03 (SE 0.02; slow-both
+0.01, SE 0.01), AH − B +0.00.

Reading it:

* **33 ms is not free on m74.** The visible bar at 33 ms is still about 1.8 fps below B and AH over all rounds (about
  2 SE, A33 lower in 12 of 15 pairs), and about 1.6 to 2.0 fps below in the slow-clock runs (1.1 to 1.9 SE). The hidden bar
  (AH) matches B again (+0.05), so the loss follows the visible, ticking bar as in the earlier runs, at a smaller size
  than at 16 ms (−3 to −5 fps in the sweep and the first follow-up). It agrees in sign and size with the sweep's T33 arm
  (−0.59, SE 0.70 overall; −0.9 in the slow state, n=4), which could not resolve it with 10 rounds.
* **The clock state mix differs by arm** (this is a caveat on the paired numbers): A33 was slow-clock in 12 of 15 runs,
  AH in 10 of 15 and B in 6 of 15 (mean clock 1238, 1477 and 1546 MHz). Inside the slow state the comparison does not rely
  on the mix (the unpaired slow-state rows above); in the 3 fast-clock A33 runs there is no loss (59.53 vs 59.14 and 59.69). I
  cannot say whether the bar makes the CPU choose the slow clock more often or the draw was uneven: in the first follow-up the slow shares were 8 of 12 (B), 10 of 12 (AV) and 9 of 12 (AH), and in the sweep 5, 6, 4, 8, 5 and 6 of 10 for B, T16, T33, T66, T100 and AH, so it does not hold every time.
* No run fell below 49 distinct fps (A33 minimum 49.08, B 51.71, AH 52.66). Bad single runs happen in every arm.
* Frames: all 45 mid-recording frames have the fixture uncovered (`m74/frames/all-45-mid-recording-frames-montage.png`);
  the bar strip is the visible bar in all 15 B and 15 A33 frames (dark fraction 0.594 and 0.609) and empty in all 15 AH frames
  (0.000); `m74/frames/arm-bar-strips.png` shows one per arm (B, A33, AH hidden).

Files: `m74/summary.txt` (per arm, per state, paired, unpaired, clock sequence), `m74/all-runs.csv`, `m74/results/`.

## 2. aurora-amd sanity (Plasma 6.8 Wayland, hardware `vah264enc`)

Five interleaved pairs, B vs A33, region 0,0,1920,920, 15 s, bar visible, default (fast, 12 core) host; quiet lease
2026-11-29T23:42:11Z to 23:48:54Z. Old popups were cleared first and every mid-recording frame was looked at: fixture
uncovered, full bar with its time below the region (`aurora/frames/aurora-mid-recording-frames-montage.png`).

| Build | distinctPerSecond | dropped | fallback | recorder CPU | host busy |
| --- | --- | ---: | --- | --- | --- |
| BEFORE | 59.95 ± 0.02 (59.94–60.00) | 0 | no | 0.443 core | 0.125 |
| A33 | 59.94 ± 0.00 (59.94–59.94) | 0 | no | 0.453 core | 0.123 |

Per run in `aurora/summary.txt` and `aurora/results/`.

## 3. AFTER clips with the 33 ms build

Same method as the earlier clips (counting 4 s, Pause, 4 s paused, Resume, counting 4 s, Stop; `putgd-cli`
`recording.start/pause/resume/stop`; region 200,120,1200,600; the BEFORE clips of the first record are unchanged and
kept). Each clip is cropped to 900x90 around the bar, 13.7 s: MP4 (H.264, 60 fps), WebP (60 fps) and GIF (25 fps), 110 to 440 KB.

* **Plasma (k72, KWin 6.6.6):** the capture tool is again a second put.gd resident (the BEFORE build's recorder, 60 fps, whole
  monitor); `clips/k72-a33-bar.*`, stills `stills/k72-a33-bar.png` (`0:03.773`) and `stills/k72-a33-full.png`.
* **GNOME (f44, AppIndicator and putgd extensions active, banners off during the clip and restored):** GNOME Shell's screencast
  service, MJPEG pipeline; `clips/f44-a33-bar.*`, stills `stills/f44-a33-bar.png` (`0:03.216`) and `stills/f44-a33-full.png`.
  `stills/two-a33-bars.png` stacks both.

Distinct bar frames per second while counting (`scripts/distinct2b.py`: frames of the 900x90 crop that differ from the previous
one by more than 40 pixels):

| Clip | Counting 1 | Counting 2 | Paused |
| --- | ---: | ---: | --- |
| k72 A33 | 58.9 | 57.4 | 5.3 changed frames a second right after Pause, plus about 54 a second of 16x1 px differences, as before |
| f44 A33 | 26.9 | 24.9 | 0.3 |

Two things to know about those numbers:

* **The clips cannot show the 33 ms rate directly.** On GNOME the capture itself is limited to 30 fps (241 raw frames in 18.4 s,
  median 33 ms between frames), so a 33 ms tick and the earlier 16 ms tick both read about 25 to 27 distinct frames a second
  (the 16 ms clip: 27.1 and 26.3). On KDE the pixel metric reads about 59 a second, the same as the 16 ms clip, although the bar
  is committing about 28 times a second (next point). I do not know why the crop changes in two out of three captured frames;
  I did not chase it.
* **The bar's own commit rate on KDE is 28 a second:** `strace -f -e trace=sendmsg` on the exact `putgd-record` PID (the method of the
  paused-bar test) counted 85 Wayland requests in 3 s of counting in both runs and 0 in a 5 s pause, against 136 to 165 in 3 s at 16 ms
  and 3 to 9 in 3 s for BEFORE earlier. These two runs were read from the command output only; I deleted that scratch before saving
  the strace files, so there is no raw trace for them.

## Limits

* One m74, the clock state left as found; the A33 arm drew more slow-clock runs than B.
* The aurora pairs are a sanity check (5 pairs, host nowhere near its limits).
* The GNOME clips are 30 fps captures upsampled to 60.
