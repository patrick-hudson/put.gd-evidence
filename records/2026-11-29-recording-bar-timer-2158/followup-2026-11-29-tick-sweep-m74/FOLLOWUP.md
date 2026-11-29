# #2158 follow-up 2: bar tick-rate sweep on m74 (2026-11-29)

Which bar repaint rate costs nothing? Same host, region and method as the earlier follow-up
([../followup-2026-11-29-controlled-ab-and-paused-bar/FOLLOWUP.md](../followup-2026-11-29-controlled-ab-and-paused-bar/FOLLOWUP.md)).

## Builds (identity proven)

| Side | Source | Commit | gitTree | sha256 of the ubuntu24.04 deb |
| --- | --- | --- | --- | --- |
| BEFORE (B) | nightly push run 46301090080 | `d1101e4b89a9b3194d246e608cba6d0dab968940` | `2583147c9448a5cc849316ba52c97f0eaa556fec` | `a73418fb2ae8b9fc…` |
| SWEEP (T16, T33, T66, T100, AH) | candidate run 46312749883, branch `candidate/2158-tick-sweep` | `2244e513604ce4b5444077fc0d6e188a72a2d944` | `6ab3aeff6940322c65a56803cb85c35b4c312f61` | `e988b7f6b65b149f…` |

`builds/*-build-info.json` and `builds/sha256.txt` are the artifacts' own files (`dirty: false`, provenance git). The
SWEEP tree is the tree of `origin/candidate/2158-tick-sweep` (checked with `git rev-parse`), and its `putgd-record` holds the
`PUTGD_RECORD_BAR_TICK_MS` string while BEFORE's does not. The knob works: the bar window's own update rate is 62.6 a second
at 16 ms and 10.2 a second at 100 ms (`mechanism/knob-check-*`). BEFORE ticks at 5 a second (200 ms).

The DEBs were unpacked with `dpkg-deb -x`, not installed.

## Method

m74 (Mint 22.3, Cinnamon X11, i5-6500T, `vah264lpenc`), default governor (`powersave`, preference `balance_performance`:
the CPU was not pinned), region 0,0,1920,920 over the fluidity fixture, 60 fps, 15 s, bar visible except AH. Six arms, 10
rounds, the six runs of a round in a rotating order (`scripts/sweep.sh`), 60 runs, ~46 s each, using `scripts/run_arm.py` as
before (recorder, cinnamon and Xorg CPU over the window, clock frequency, host busy, fixture late-frame fraction).
Knob arms pass `--env PUTGD_RECORD_BAR_TICK_MS=<n>`. AH is the SWEEP build with `recording.overlay {visible:false}` after Record.
**Clock state:** a run is "slow-clock" when its mean CPU clock is under 1500 MHz (34 of 60 runs; the recorder using at
least 1.0 core agrees in 55 of 60). Locks: quiet lease and desktop lock held for the whole run
(quiet 2026-11-29T21:44:53Z to 22:47:36Z, desktop 21:44:55Z to 22:47:37Z).

Before the run I checked the screen (no window, dialog or banner). Every mid-recording frame was checked: all 60 fixtures
are uncovered (`frames/all-60-mid-recording-frames-montage.png`); the bar strip of every B, T16, T33, T66 and T100 frame is
the visible bar (dark fraction 0.594 to 0.609) and of every AH frame empty (0.000). `frames/arm-bar-strips.png` shows one
frame per arm, rows B, T16, T33, T66, T100, AH (hidden); the ticking time reads `0:07.3` for B and `0:07.585`, `0:07.579`,
`0:07.548`, `0:07.517` for the knob arms. No run dropped a frame or set `frameRateReduced`.

## Result

distinctPerSecond mean ± sd (min), and the fixture's late-frame fraction (mean). `results/`, `all-runs.csv`, `summary.txt`.

| Arm (tick) | All runs: n, dps | late | Slow-clock runs: n, dps | late | Fast-clock runs: n, dps |
| --- | --- | ---: | --- | ---: | --- |
| B (200 ms, BEFORE) | 10, 58.66 ± 1.16 (56.34) | 0.021 | 5, 57.78 ± 0.87 (56.34) | 0.038 | 5, 59.53 ± 0.62 (58.31) |
| T16 (16 ms) | 10, **55.61 ± 4.64 (44.26)** | 0.075 | 6, **53.57 ± 4.83 (44.26)** | 0.106 | 4, 58.66 ± 1.84 (55.49) |
| T33 (33 ms) | 10, 58.07 ± 2.08 (54.19) | 0.028 | 4, 56.89 ± 1.37 (54.63) | 0.050 | 6, 58.86 ± 2.09 (54.19) |
| T66 (66 ms) | 10, 57.43 ± 1.46 (54.83) | 0.042 | 8, 56.95 ± 1.23 (54.83) | 0.051 | 2, 59.35 ± 0.20 (59.16) |
| T100 (100 ms) | 10, 58.39 ± 1.24 (56.15) | 0.028 | 5, 58.28 ± 0.41 (57.74) | 0.030 | 5, 58.49 ± 1.70 (56.15) |
| AH (bar hidden) | 10, 58.73 ± 1.12 (56.08) | 0.022 | 6, 58.18 ± 1.11 (56.08) | 0.032 | 4, 59.55 ± 0.39 (58.97) |

Differences from B and from AH, with standard errors (SE). "Paired" is within a round (all 10 rounds); the slow-clock
paired subset is only the 1 to 4 rounds where both runs were slow, so the unpaired (Welch) difference inside the slow
state is also given.

| Arm | Paired vs B, all rounds | Paired vs AH, all rounds | Slow-clock only, unpaired vs B | Slow-clock only, unpaired vs AH |
| --- | --- | --- | --- | --- |
| T16 | −3.05 (SE 1.64), lower in 7 of 10 | −3.12 (SE 1.65) | **−4.21 (SE 2.20)** | **−4.61 (SE 2.21)** |
| T33 | −0.59 (SE 0.70) | −0.66 (SE 0.74) | −0.90 (SE 0.90, n=4) | −1.29 (SE 0.93) |
| T66 | −1.23 (SE 0.55), lower in 7 | −1.30 (SE 0.51), lower in 8 | −0.84 (SE 0.64) | −1.23 (SE 0.68) |
| T100 | −0.27 (SE 0.52) | −0.34 (SE 0.37) | **+0.50 (SE 0.48)** | **+0.11 (SE 0.54)** |
| AH | +0.07 (SE 0.27) | n/a | +0.39 (SE 0.66) | n/a |

Late-frame fraction, paired vs B: T16 +0.05 (SE 0.03), T33 +0.01, T66 +0.02 (SE 0.01), T100 +0.01 (SE 0.01), AH +0.00.

Reading it:

* **16 ms (the current head's rate) costs about 3 fps overall and about 4 fps when the CPU runs slow** (worst run
  44.26 distinct fps), and about triples the fixture's late frames. This repeats the earlier AV−B result on a
  different build and day.
* **100 ms costs nothing measurable:** in the slow state it is level with BEFORE and with the hidden bar (+0.5 and +0.1 fps,
  SE about 0.5), and its late-frame fraction (0.030) equals AH's (0.032).
* **66 ms and 33 ms sit between:** about −1 fps (T66 −0.8 to −1.3, T33 −0.6 to −1.3) at 1.3 to 2 SE; with 4 to 8 slow-clock
  runs each I can neither call them free nor prove a cost. 33 ms (30 a second) in particular has only 4 slow-clock runs.
  If the pick must be "provably free on m74", 100 ms is the one the data supports; BEFORE's own 200 ms is 5 a second.
* Fast-clock runs show no clear effect for any arm (all within 1 fps of B, sd 0.4 to 2).
* Caveat: the clock state is not controlled (it flipped as before: sequence `SSSSSSSSSffffffSSSSfSffffffSSSSffffSSffSSfSSSffffSSSSfSSSSSf`
  in time order), so the slow-clock groups are small and unequal (4 to 8 runs). More rounds would tighten T33 and T66.

## Mechanism (quick check, 8 fixture runs and 6 static-desktop runs, B and T16, plus AH static)

X Damage events, 5 s mid-recording, `mechanism/mechanism-summary.txt`, `scripts/damage_probe.py`, `scripts/damage_cow.py`:

* **The bar only sends a small update.** Its own window (about 44,000 px) receives 62.6 updates a second at 16 ms, each of
  about 3,000 pixels (the time label), against 5.2 a second of about 3,800 pixels in BEFORE.
* **Muffin presents the whole screen for each of them.** Damage on the compositor's overlay window (what Muffin
  presents) is a full 1920×1080 rectangle on every event, in both builds. On the **static desktop** (no fixture), each bar
  update is its own presented frame: 5.2 to 5.4 a second in BEFORE, **59 to 60 a second at 16 ms**, 0.2 and 5.0 with the
  bar hidden, every one of them 100% of the screen. And the compositor's cost follows it: cinnamon CPU
  0.012 (B) → 0.100 and 0.135 (T16) cores, Xorg 0.105/0.111 → 0.201/0.271 cores, on an otherwise idle desktop.
* So a bar update does not repaint only the bar's rectangle: it repaints and presents the whole stage. Over the
  animated fixture the stage is already presented about 58 to 59 times a second with or without the bar (297 events in
  5 s in both), so there the extra cost is not extra presented frames but the extra per-update round trip (58 more
  window updates a second) on a slow clock, which shows as late fixture frames.
* Caveat: the overlay's damage rectangle is always the full screen, so I cannot tell a clipped from an unclipped repaint
  inside the GPU (Muffin could still clip its drawing and swap the full window). What is measured is what gets
  presented and what the compositor and X server spend in CPU.
* Not done: a debug-flag trace in Muffin itself.

## Limits

* One host, one CPU; the clock state mix (34 slow of 60) was left as found.
* 10 rounds per arm is the minimum asked for; the slow-clock groups are 4 to 8.
* Mechanism runs are short (5 s windows) and few.
