# Recording ready-state dim acceptance (#2521)

Real-desktop before (`nightly`) vs. after (`feat/recording-ready-dim-2521`) visual verification
for dimming outside the selected recording rectangle immediately upon entering `ready` state.

## Summary of verified desktops

| Desktop | Host | Acquisition | Drag (scrim-free #629) | Ready before (nightly) | Ready after (#2521) | Recording after | Cancel restored | Outside click in ready | Scroll capture ready |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| KDE Plasma 6.3 Wayland | Debian 13 (`d69`) | `kde-screencast` + `wlr-layer-shell` | Pass (outside 255.0) | Undimmed (outside 255.0) | Dimmed immediately (outside 145.0, bar bright) | Steady dim (145.0) | Pass (255.0) | Pass (0 → 1) | Undimmed (255.0) |
| GNOME 50 Wayland | Fedora 44 (`f44`) | `mutter-screencast` + `putgd@put.gd` | Pass (outside 255.0) | Undimmed (outside 255.0) | Dimmed immediately (outside 145.0, bar cutout bright) | Steady dim (145.0) | Pass (255.0) | Pass (0 → 1) | Undimmed (255.0) |
| Cinnamon 6.6.4 X11 | Linux Mint 22.3 (`m74`) | `x11` | Pass (outside 243.7) | Undimmed (outside 243.7) | Dimmed immediately (outside 138.4, bar bright) | Steady dim (145.0 active) | Pass (255.0) | Pass (0 → 1) | Undimmed (255.0) |

## Files

- `kde-wayland-before-ready.png` / `kde-wayland-after-ready.png` / `kde-wayland-after-drag.png`
- `gnome-wayland-before-ready.png` / `gnome-wayland-after-ready.png` / `gnome-wayland-after-drag.png`
- `cinnamon-x11-before-ready.png` / `cinnamon-x11-after-ready.png` / `cinnamon-x11-after-drag.png`
