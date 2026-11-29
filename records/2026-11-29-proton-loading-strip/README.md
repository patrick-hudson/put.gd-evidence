# Proton Drive loading strip on a real build (#2149, PR #2153)

What was tested: the Proton Drive destination page's new loading strip, running and finishing
while the real Proton helper loads the lab test account's details.

- **Build:** candidate AppImage `putgd-26.1129.7400-dev+gfdaeb8ae8fef-x86_64.AppImage` from CI run
  46300120006 (manual `ci.yml` dispatch on the PR branch). Commit `fdaeb8ae8fef6a3648c8e4a0c63657df81fd54fb`,
  tree `82acb1c619621efa3aa76552bd3e3e03a9f0b3f0`, SHA-256
  `ea69cbe9de98f55dd159e16a60d07cd248bb3c00ceedd3e819fb94efc0aa47b0`. The resident's own diagnostics
  reported the same commit and tree.
- **Host:** aurora-amd, Aurora Fedora 45, Plasma 6.8.2 on Wayland, native session. The run held the
  desktop lock and the Proton lock and released both with a clean check.
- **Account:** aurora's lab Proton session (the dedicated put.gd test account), used from a new private
  scratch profile that holds a copy of the lab profile's configuration. The lab profile itself was not
  touched.
- **How:** start the resident, show History, place the window with a KWin script, then `ui.show
  destinations`. That opens the Proton destination and Settings asks the helper for the account and
  folders. Frames come from aurora's loopback VNC (window region only), resampled to 30 fps.
  `ui.protonDestination inspect` was read every 0.26 s during the run (`agent-inspect-log.json`,
  folder names left out).

Result: the strip opened as the request went out ("Loading your Proton account and folders…",
`loading.active` true, `kind` `inspectAccount`). It ran for about 6.1 s while the helper worked, then
closed when the answer arrived. At that point `loading.active` was false, `text` empty, `kind` null and
`visible` false, and the account line changed from "Account configured" to the account's email.

| File | What it is |
| --- | --- |
| `proton-loading-strip.mp4` | The whole window, 8.7 s at 30 fps |
| `proton-loading-strip.gif` | The top of the page, cropped, 25 fps |
| `frame-sequence.png` | Six frames: History before, the strip opening, two moments of the sweep, then the loaded account |
| `annotated.png` | One frame with the strip called out |
| `f0015.png`, `f0060.png`, `f0240.png` | Full-window frames before, during and after |
| `catalog-dark.png`, `catalog-light.png` | The UI catalog's `16-proton-loading-folders` frame (offscreen, pinned clock), 2x crops |
| `agent-inspect-log.json` | What an agent read through `ui.protonDestination` during the run |
