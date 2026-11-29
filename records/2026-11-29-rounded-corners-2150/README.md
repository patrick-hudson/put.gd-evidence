# Rounded corners drawn as pixel-snapped rings (#2150)

Before and after pictures for put.gd-desktop issue #2150 ("Rounded boxes have jagged corners").

## What was tested

- **Host:** k72, Kubuntu 26.04, Plasma Wayland, one 1920x1080 output (HDMI-A-1). The output scale
  was set to 1 and then to 1.25 with `kscreen-doctor`, and put back to 1 afterwards.
- **Before:** the installed nightly DEB `26.1126.7275~nightly` (`/usr/bin/putgd`).
- **After:** a dev build of branch `fix/2150-smooth-rounded-corners` at commit
  `dea59a4d2505b879545d86152e8a8ea1d8115bb0`. It was built on k72 from a `git archive` without
  `.git`, so the build reports `0.0.0-dev.unknown`.
- **Run:** each build ran as a private resident with its own `XDG_*` folders on the real desktop.
  Settings → General was opened with `putgd-cli ui.show`, a KWin script placed the window at
  logical (40,40), and the frame came from the wall VNC (`tools/lab/rfb.py 5900`). Dark frames
  used a copy of the BreezeDark `kdeglobals` in the private profile.
  The scripts are in `tools/`.

## Files

- `corners-dark.png` and `corners-light.png` show the top-left corner of a card, a button
  (**Change output**), a combo box (**Theme**) and a checkbox. Each crop covers the same 18
  logical px, scaled with nearest neighbour, before and after, at 1x and 1.25x.
- `frames/` holds the full desktop frames the crops come from.
- `profile/` compares a circular arc with the continuous-curvature (squircle, smoothing 0.6)
  profile at radii 4, 6 and 10, rendered offscreen on d69 with `tools/compare.cpp`. Both are
  drawn as filled rings. The tiles in `arc-vs-squircle-tiles.png` are, left to right: old Qt
  stroke, arc and squircle, each a control corner then a card corner. The rows are dark 1x,
  dark 1.25x, light 1x and light 1.25x.
- `patrick-screenshot-3x.png` is the report's screenshot at 3x nearest neighbour.

## Result

- **Root cause:** QPainter draws pens of at most 1 device px with its cosmetic stroker, which
  thins the corner diagonals. `tools/exp.cpp` reproduces the report's pixel values exactly
  (77/91/89 at the tangent, 99/65/55 on the diagonal).
- **At 1.25x:** the old outlines straddled two device pixels and blurred. The new ones are one
  crisp device pixel.
- **At 1x:** the corner keeps the same weight as the straight edges.
- **Profile:** the squircle was kept. Its outline leaves the straight edge over about three more
  pixels, with no kink where the edge ends.
