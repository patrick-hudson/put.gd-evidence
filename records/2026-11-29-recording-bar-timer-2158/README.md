# #2158 recording bar timer: recording cost and before/after clips (2026-11-29)

Issue #2158, draft PR #2159 (`fix/2158-smooth-recording-timer`, head `fe89577ed1891be7dbfc40997f9108a2eba3505c`,
tree `1c1cca6675721e6ca423b6845d7719799c1f3692`). The recording bar (`putgd-record`, `ControlBar`) now shows
`m:ss.mmm` and repaints once per displayed frame (at most 60 a second) while recording and while its time is on
screen; it is held (5 a second) while paused or stopping and stops when the bar is hidden or collapsed to the handle.

Test worker: Claude Sonnet, for the Opus worker that briefed it. No product code was changed, nothing was compiled on
a builder, nothing was posted to GitHub.

## Short result

* **Recording cadence (Task A): no 60 to 30 fallback, no dropped frames, no cost that stands out of the noise.**
  * aurora-amd (Plasma 6.8 Wayland, hardware `vah264enc`), 6 interleaved region pairs: **59.95 vs 59.94 distinct fps**
    (identical to 0.01), recorder CPU 0.45 vs 0.47 of one core (+0.02), 0 frames dropped, no `frameRateReduced`.
  * m74 (Mint 22.3 Cinnamon X11, hardware `vah264lpenc`), 12 valid interleaved region pairs: **57.33 ± 2.99 (before)
    vs 55.38 ± 4.69 (after)** distinct fps, 0 frames dropped, no `frameRateReduced`. The paired difference is
    -1.95 ± 6.30 fps (standard error about 1.8), after lower in 7 of 12 pairs. m74 is noisy in both builds (see below),
    so this is "not distinguishable from the host's own noise", not "proven free". Recorder CPU was 1.20 (before) vs 1.03
    (after) of a core, so the bar's ticking did not show as extra recorder CPU.
* **The bar's time is not in the recorded pixels** (frames below), and the full bar with a ticking time was on screen
  outside the region and not covered by a popup in every kept mid-recording frame.
* **Clips (Task B):** four before/after clips of the bar (Plasma on k72, GNOME on f44). KDE's capture delivered the bar
  at 60 fps (59.7 distinct frames a second while counting after the change, 5.1 before). **GNOME Shell's screencast
  service topped out at 30 fps on f44**, so those two clips show 27 distinct frames a second after the change.

## Builds (identity proven)

Both sides are CI artifacts, byte-checked on each builder (sha256 below), unpacked with `dpkg-deb -x` (never installed)
or run as the extracted AppImage. Each package's `build-info.json` is in `builds/`; each `results.json` header holds
`putgd-record --version` of the helper that ran.

| Side | Run | Commit | Tree | Used on |
| --- | --- | --- | --- | --- |
| AFTER | candidate CI run 46301067774 (branch `candidate/2158-smooth-timer`) | `fe89577ed1891be7dbfc40997f9108a2eba3505c` | `1c1cca6675721e6ca423b6845d7719799c1f3692` | all |
| BEFORE | nightly push run 46301090080 | `d1101e4b89a9b3194d246e608cba6d0dab968940` | `2583147c9448a5cc849316ba52c97f0eaa556fec` | all |

`git diff 5b5bc095b d1101e4b8` (the PR's base to the BEFORE commit) touches only `docs/` and `AGENTS.md`, so BEFORE is
the PR's base code. Artifacts: `release-native-ubuntu24.04` (m74), `release-native-ubuntu26.04` (k72),
`release-appimage` (aurora-amd, f44). The fedora44 RPM job was still running, so f44 used the AppImage.

sha256 (`builds/sha256.txt`):
`712093286d48…` AFTER ubuntu24.04 deb, `a73418fb2ae8…` BEFORE ubuntu24.04 deb, `a753640d3584…` AFTER ubuntu26.04 deb,
`37e45828e232…` BEFORE ubuntu26.04 deb, `eda6606d79f8…` AFTER AppImage, `91e5701b7c75…` BEFORE AppImage.

## Hosts and sessions

| Host | Desktop | Used for | Builds |
| --- | --- | --- | --- |
| m74 | Linux Mint 22.3, Cinnamon 6.6.4, X11, 1920x1080@60, 4 cores | Task A | ubuntu24.04 debs, unpacked |
| aurora-amd | Aurora Fedora 45, Plasma 6.8.2, Wayland, 1920x1080@60, 12 cores | Task A | AppImages (extracted), `--kwin-entry` |
| k72 | Kubuntu 26.04, Plasma 6.6.6 (KWin 6.6.6), Wayland, 1920x1080@60 | Task B clips | ubuntu26.04 debs, unpacked |
| f44 | Fedora 44, GNOME Shell 50.6, Wayland, putgd@put.gd and AppIndicator extensions active | Task B clips | AppImages (extracted) |

All runs held the host's desktop lock; m74 and aurora-amd also held the host's quiet lease for the whole timing run
(taken at the start, heartbeat every 150 s, released at the end). Lock session `i2158-sonnet-fd0f7fd0`, owner
`i2158-lab`.

## Task A: method

`tools/lab/fluidity_run.py record` (wrapped by `scripts/run_pair.py`, which only adds the exact helper PIDs and the
wall time between the helper's two CPU samples), 60 fps, 15 s per run, `--no-notifications`, private config, fixture
(`tools/lab/fluidity.py`, Gray-coded frame numbers) full screen, target **region 0,0,1920,920** (1920x920 of a
1920x1080 screen: the machines have a single 1080p monitor, so the full bar sits in the 160 px outside the region
and the fixture strip stays inside it). BEFORE and AFTER alternate inside every pair (odd pairs before first, even
pairs after first), one invocation and run directory per pair, config copied from a primed run so no first-run Settings
window opens. A mid-recording VNC frame of every run was checked (montages below). Metrics are the working clip's
`distinctPerSecond` (never clip fps; the clip is always 60 after `videorate`), the pipeline's own `framesEncoded`,
`framesDropped` and `frameRateReduced`, recorder CPU as utime+stime of the one `putgd-record` PID between its two
samples divided by the wall time between them, and the machine's busy share from `/proc/stat`.

### Numbers

Mean ± population standard deviation (min to max) over the pairs. `after - before` is the per-pair difference.

| Host | Target | Pairs | Build | distinctPerSecond | framesDropped | 60 to 30 fallback | Recorder CPU (cores) | Host busy | Encoder |
| --- | --- | ---: | --- | --- | ---: | --- | --- | --- | --- |
| aurora-amd | region | 6 | before | 59.95 ± 0.02 (59.94 to 60.00) | 0 | no | 0.45 ± 0.01 | 0.124 | vah264enc |
| aurora-amd | region | 6 | after | 59.94 ± 0.00 (59.94 to 59.94) | 0 | no | 0.47 ± 0.01 | 0.127 | vah264enc |
| aurora-amd | monitor (handle, no ticking) | 1 | before / after | 59.87 / 59.18 | 0 / 0 | no / no | 0.53 / 0.65 | 0.136 / 0.166 | vah264enc |
| m74 | region | 12 | before | 57.33 ± 2.99 (49.07 to 59.55) | 0 | no | 1.20 ± 0.23 | 0.535 | vah264lpenc |
| m74 | region | 12 | after | 55.38 ± 4.69 (46.42 to 59.94) | 0 | no | 1.03 ± 0.30 | 0.467 | vah264lpenc |
| m74 | monitor (handle, no ticking) | 1 | before / after | 58.69 / 59.81 | 0 / 0 | no / no | 0.72 / 0.66 | 0.333 / 0.311 | vah264lpenc |

Paired `after - before`: aurora-amd region -0.01 ± 0.02 fps (after lower in 1 of 6 pairs; recorder CPU +0.02 core);
m74 region -1.95 ± 6.30 fps (after lower in 7 of 12 pairs, by 3 fps or more in 5; recorder CPU -0.17 core).
Every run: `framesEncoded` 855 to 936 for 15 s at 60 fps, `framesDropped` 0, no `frameRateReduced` in any run
(`results/all-runs.csv`, one row per run; full per-run JSON in `results/*-results.json`). Every export (`saveCopy`)
saved, and the saved copy has the same `distinctPerSecond` as the working clip (the fixture clip has motion in every
run).

### m74 is noisy, in both builds

On m74 the recorder's CPU and the fixture's own frame lateness flip between two states from run to run in both builds:
a low state (about 0.7 core, host busy 0.33 to 0.36, fixture late fraction under 0.01, 59 to 60 fps) and a high state
(about 1.2 to 1.4 core, host busy 0.5 to 0.64, fixture late 0.01 to 0.27, 46 to 59 fps). The low state was reached by 2
of 12 before runs and 6 of 12 after runs; in the high state before averaged 57.2 (n=10) and after 51.7 fps (n=6); in the low state 57.9 (n=2) and 59.1 (n=6).
This host state is not explained by the data, and the high-state difference is the only place where the bar's
repaint could be a factor. Everything else says the bar is cheap: the same high CPU appears in the old build, and aurora
shows 0.02 core. If this matters for the PR, a longer m74 A/B (or a control with the bar hidden) is the next step.

Deviations, all disclosed:

* **Pair 12 of m74 (`m74b-region-p6`) was spoiled by me**: I started a second driver while its before round was
  starting (it failed at once on the held session socket, but its fixture window briefly appeared). That pair is
  excluded and was replaced by `m74c-region-p1`. Both are in `results/`.
* The m74 trial run (`m74-trial`, first-run Settings window on screen in its before round) is not counted.
* m74 had an old notification banner ("Upload didn't start"), a Nemo window and an error dialog left by an earlier
  session on the display; I closed them (lab state, lock held) before the timing runs. Aurora had four old stacked
  Plasma notification popups; I closed them by id before its runs.

### Frames

* `frames/m74/m74-batch1-mid-recording-frames-montage.png` and `frames/aurora/aurora-mid-recording-frames-montage.png`:
  the mid-recording frame of every region run. In every kept run the fixture is uncovered; the full bar is below
  the region with its time (`0:07.536`-style after the change, `0:07.4` before).
* `frames/m74/m74-after-bar-ticking-3-frames.png`: three frames of the after bar 0.25 s apart (the capture takes
  about 0.4 s): `0:06.085`, `0:06.492`, `0:06.934`.
* **Not in the recorded pixels:** `frames/m74/m74-after-region-clip-frame-no-bar.png` and
  `frames/aurora/aurora-after-region-clip-frame.png` are frames of the after region clips (1920x920): the fixture only,
  no bar. (On KWin 6.6+ the bar is also left out of its own stream; on m74/X11 it is outside the rectangle.)

## Task B: clips of the bar

Sequence in each: count 4 s, Pause, 4 s paused, Resume, 4 s counting, Stop (driven with `putgd-cli`
`recording.start`, `pause`, `resume`, `stop`). The subject records the region 200,120,1200,600; its bar sits just
below. Each clip is cropped to 900x90 around the bar, 13.7 s, about 130 KB (MP4 H.264, 60 fps constant), a WebP
(animated, 60 fps) and a GIF (25 fps, GIF cannot do 60). Before: `0:03.0`-style, 200 ms ticks. After: `0:03.741`-style.

* **Plasma (k72):** the capture tool is a second put.gd resident (the BEFORE build's recorder, private runtime
  directory with the real Wayland and PipeWire sockets) recording the whole monitor at 60 fps. KWin 6.6 leaves a
  requester's windows out of its own stream only, so it records the subject's bar. Source clips 60/1 fps, 20.4 s,
  1227 and 1223 frames; the same BEFORE recorder was the capture tool for both clips. Spectacle was tried first
  and abandoned (its screen mode waits for a click and exits without a file in background mode).
* **GNOME (f44):** GNOME Shell's own screencast service (`org.gnome.Shell.Screencast`, held open by a small client,
  MJPEG pipeline, whole screen). The AppIndicator extension was active and banners were off during the clip (restored
  afterwards). Its raw output is **30 fps at best** (median 33 ms between frames when updating; a 60 fps fixture
  recorded through it also came out at 29.97 distinct fps), not 60, so these clips are upsampled to 60 fps constant by
  repeating frames. Raw frames in the 18.4 s clip: 53 before, 246 after.

Distinct bar-crop frames a second in the source clips (`scripts/distinct2.py`):

| Clip | Counting 1 | Paused | Counting 2 |
| --- | ---: | ---: | ---: |
| k72 before | 5.1 | 2.4 (settling after Pause), then 0.3 | 6.0 |
| k72 after | 59.7 | 5.6 right after Pause, then sustained 1-row 16 px differences (see below) | 59.7 |
| f44 before | 2.3 | 0.0 | 1.1 |
| f44 after | 27.1 | 0.3 | 26.3 |

**One thing to look at:** in the k72 after clip the paused bar's text is constant (`Paused 0:05.616`), but the
capture still sees about 54 frames a second that differ from the previous one by a 16x1 pixel row at the top of
the Resume button, which the before clip does not show (0.3 a second). That is probably encoder noise on frames the
compositor keeps delivering, but I cannot rule out a small repaint during the pause on KDE. It did not show on GNOME
(0.3 a second) and is not visible as motion in the clip.

Clips (`clips/`): `k72-before-bar`, `k72-after-bar`, `f44-before-bar`, `f44-after-bar`, each `.mp4`, `.webp`, `.gif`.
Stills with the time visible (`frames/bar-stills/`): `*-bar.png` (cropped) and `*-full.png` (whole screen) about 2 s into
the counting, and `four-bars-compared.png` (k72 before, k72 after, f44 before, f44 after).

## Commands

All run on the builder over pinned SSH under `desktop_lock.py run HOST --owner i2158-lab --session i2158-sonnet-fd0f7fd0`
(scripts are in `scripts/`; the worktree's `tools/lab` at `fe89577ed` was copied to `~/work/i2158-lab/tools/lab`):

```
# m74, after the lease: 6 pairs, then 6 more, then one replacement pair, then one monitor pair
runpairs.sh m74  $W/before/usr/bin $W/after/usr/bin region  6 15 --rect 0,0,1920,920
runpairs.sh m74b $W/before/usr/bin $W/after/usr/bin region  6 15 --rect 0,0,1920,920
runpairs.sh m74c $W/before/usr/bin $W/after/usr/bin region  1 15 --rect 0,0,1920,920
runpairs.sh m74  $W/before/usr/bin $W/after/usr/bin monitor 1 15
# aurora-amd (AppImages)
runpairs_app.sh aur $W/pkg/putgd-...-nightly-x86_64.AppImage $W/pkg/putgd-...-dev+gfe89577ed189-x86_64.AppImage region 6 15 --rect 0,0,1920,920
runpairs_app.sh aur ... monitor 1 15
# bar ticking frames: I2158_FRAMES=3 run_pair.py record --run ... --build after=... --target region --rect 0,0,1920,920 --frames
# k72: k72_clips.sh (bar_clip.py, before and after subject, BEFORE recorder as capture)
# f44: f44_clips.sh (bar_clip_gnome.py with gs_record.py, GS_PIPELINE="jpegenc quality=90 ! queue ! matroskamux")
```

## Limits

* Task A on m74 and aurora-amd only; 1080p single monitor means the region is 1920x920, not 1080 tall.
* m74's host noise is larger than any bar effect it could resolve (see above).
* GNOME clips are 30 fps captures. The Plasma capture tool is itself a put.gd recorder (the BEFORE build).
* The helper's CPU includes everything in the `putgd-record` process, the bar's repaint included.
