# Hyprland pointer-enter position on the second monitor, rechecked (issue 1487)

Follow-up to [2026-11-14-hyprland-early-drag-1487](../2026-11-14-hyprland-early-drag-1487). On Hyprland 0.56, when put.gd's region hotkey maps its press-catcher layer surfaces on two monitors, Hyprland enters the monitor-2 surface at a local position with that monitor's offset subtracted twice. Since #1500, put.gd ignores an enter position that falls outside the entered surface. So on monitor 2, a press made before any pointer motion falls back to "selector opens, drag again". This record checks whether that still happens on today's Omarchy, and on the Hyprland version Omarchy's next release ships.

**Result:** it still happens on today's Omarchy stable (Hyprland 0.56.2): 13 of 13 hotkey presses gave the wrong enter, and 11 of 11 early presses on monitor 2 fell back. Hyprland 0.57.2, which Omarchy's rc channel (4.6.0rc3) already ships, reports the right position: 0 of 13 wrong. There, put.gd carries the early drag on monitor 2 with no code change.

## Setup

- Host m74. A fresh two-head overlay (`he2`) of the immutable golden `omarchy-hyprland-20261108` (sha256 `bd74b783…`). Virtual-1 1280x800 at 0,0 and Virtual-2 1024x768 at 1280,0, scale 1 (`--heads 2 --layout 1280x800+0+0,1024x768+1280+0`).
- put.gd: the published nightly `26.1203.8061-nightly` (commit `65f214451fbe`, tree `936a9ef4985e`), installed as the Arch package `putgd-26.1203.8061-nightly-archlinux-x86_64.pkg.tar.zst` with `sudo pacman -U` (SHA256SUMS verified). Region on Ctrl+Shift+F9, live selector, local destination.
- The packaged resident ran with `WAYLAND_DEBUG=1`, so `app.log` holds the raw protocol trace of the catcher's own Wayland connection. Each case row records its byte range in that log (`logFrom`/`logTo`). [`scripts/enters.py`](scripts/enters.py) pulls out the catcher's `wl_pointer.enter` events per case (`enters.json`).
- On Omarchy stable the packaged `putgd-cli` cannot load (`libcrypto.so.4` missing: Omarchy stable ships openssl 3.6.5; this is issue 1525). The driver therefore talked to the packaged resident through the same build's AppImage `putgd-cli`. On the rc leg (openssl 4.1.1) the packaged `putgd-cli` loads and answers.

## Versions

| Leg | How it got there | Hyprland | Omarchy | Kernel |
| --- | --- | --- | --- | --- |
| [stable-hyprland-0.56.2](stable-hyprland-0.56.2) | Golden as booted. `pacman -Sy` against Omarchy's stable repos listed 16 updates (kernel, Chromium, small apps), none of them Hyprland, the `omarchy` package, Qt or Wayland: stable still ships `hyprland 0.56.2-4` and `omarchy 4.5.0-3`. | 0.56.2 (`efb50993`) | 4.5.0-3 (stable channel) | golden's |
| [rc-hyprland-0.57.2](rc-hyprland-0.57.2) | `omarchy-channel-set rc` (Omarchy's own channel switch, which runs `omarchy-update -y`), then a reboot. | 0.57.2 (`11cbc6c5`), package 0.57.2-12 | 4.6.0rc3-1 (rc channel) | 7.3.6-11-omarchy |

The edge channel ships the same Hyprland 0.57.2 as rc. Arch `extra` has had 0.57.2 since 2026-11-25. A sudoers drop-in giving `lab` passwordless sudo was added in the disposable overlay so the channel switch could run unattended. It stands in for a user typing their password.

## Raw enter positions

The pointer rests at the case's start point when the hotkey is pressed. "Due" is the global position minus the entered output's x offset.

| Leg | Pointer | Enters the catcher received as its surfaces mapped | Wrong |
| --- | --- | --- | --- |
| 0.56.2 | monitor 2 at (1500,300), 9 cases | Virtual-1 surface at 1500,300 (outside that surface), then Virtual-2 surface at **-1060**,300; due 220,300 | 9 of 9 |
| 0.56.2 | monitor 2 at (2000,500), 2 cases | Virtual-1 at 2000,500, then Virtual-2 at **-560**,500; due 720,500 | 2 of 2 |
| 0.56.2 | monitor 1 at (300,300), 2 cases | Virtual-1 at 300,300 (right), then Virtual-2 at **-2260**,300; due -980,300 | 2 of 2 |
| 0.57.2 | monitor 2 at (1500,300), 9 cases | one enter: Virtual-2 at 220,300 | 0 of 9 |
| 0.57.2 | monitor 2 at (2000,500), 2 cases | one enter: Virtual-2 at 720,500 | 0 of 2 |
| 0.57.2 | monitor 1 at (300,300), 2 cases | Virtual-1 at 300,300 | 0 of 2 |

On 0.56.2 every monitor-2 enter is x = global − 2 × 1280, the same error as in November. Motion events on the 0.56.2 catcher surface carry the right positions (local 245 is global 1525). On 0.57.2 Hyprland enters only the surface under the pointer, at the right local position. (QEMU tablet cases read 0.02 to 0.05 px off because of tablet rounding.)

## What the user sees

Each capture was compared with an independent QMP frame of its head, taken after the operation ended (crop at the expected rectangle, mean absolute difference; 0.0 means the exact rectangle).

| Case (each on both legs) | 0.56.2 | 0.57.2 |
| --- | --- | --- |
| Early drag at driver speed, monitor 2, (1500,300)→(1800,500), 3 runs | selector opened, second drag captured 300x200, diff 0.0 (3 of 3 fell back) | early drag itself captured 300x200, diff 0.0 (3 of 3) |
| Early drag at driver speed, monitor 2, (2000,500)→(2200,700), 2 runs | fell back, second drag 200x200, diff 0.0 (2 of 2) | early drag captured 200x200, diff 0.0 (2 of 2) |
| Early drag through the QEMU tablet, press 60 / 250 / 600 ms after the key, monitor 2, 2 runs each | fell back, second drag 300x200, diff 0.0 (6 of 6) | early drag captured 300x200, diff 0.0 (6 of 6) |
| Early drag, monitor 1: driver speed and tablet at 250 ms | early drag captured, diff 0.0 (2 of 2) | early drag captured, diff 0.0 (2 of 2) |
| Early Esc | cancelled | cancelled |

`secondDrag: true` in `rows.jsonl` means the early press was not taken and the driver made the ordinary second drag. No case on either leg ended in an error or captured a rectangle other than the one dragged.

On 0.57.2 the press reaches put.gd's press catcher only when it lands before the selector maps (both 60 ms tablet cases). There the catcher relayed it at the right monitor-2 position. In the other cases the selector had already taken the pointer, and the press went straight to it. Either way the drag the user made is the one captured.

## For put.gd

Nothing in put.gd needs to change for monitor 2 to carry the early drag on Hyprland 0.57.2. #1500's check only drops enter positions that fall outside the entered surface, and 0.57.2 sends none. The check still matters on Omarchy stable (0.56.2) until Omarchy 4.6 ships 0.57.2.

## Files

- `stable-hyprland-0.56.2/` and `rc-hyprland-0.57.2/`: `rows.jsonl` (one line per case), `enters.json` (parsed enters), `app.log` (resident log with the WAYLAND_DEBUG trace), `session.jsonl` (session calls), `versions.txt`, and per case `*-head0.png`/`*-head1.png` (QMP frames) and `*-capture.png`. Repeated cases share a name, so their images are from the last run.
- `scripts/`: `hedrive.py` (the cases, adapted from the November `w3drive.py`), `qmp_early.py` (hotkey and tablet drag on one QMP connection), `enters.py` (trace parser).
- `retirement/`: completion proofs, cleanup manifests and guarded `lab.py cleanup` receipts for `he2` and for `he1`, a first launch whose QEMU exited with its systemd unit before any use.
