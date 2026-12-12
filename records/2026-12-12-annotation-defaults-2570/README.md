# Photo and video annotation defaults

[Issue #2570](https://github.com/patrick-hudson/put.gd-desktop/issues/2570) · [Code #2571](https://github.com/patrick-hudson/put.gd-desktop/pull/2571) · [Guide #2572](https://github.com/patrick-hudson/put.gd-desktop/pull/2572)

Tested source `6c2f5f9bb6fc7e882b9140e186b76a631556a719` on k72, Kubuntu 26.04.1, Plasma 6.6.6 Wayland and Qt 6.10.2.
The dev preset built the resident, CLI, image helper, recording helper and four test targets. [Build identities](sha256.txt) include the separate capture harness.

## What passed

- Ran the dev CTest preset with `PUTGD_SILVER=0` and again with `PUTGD_SILVER=1`. Each run passed settings_contract, gui_settings_advanced, gui_editor_window and gui_review_window_actions. These offscreen checks cover old configs, validation, persistence, both mirror directions, reset, independent styles, selection, rendering, numbering, undo and redo, and explicit overrides.
- The locked MCP integration suite passed all seven tests with the production CLI and a private offscreen resident. A settings patch assigned photo styles, mirrored them to video and reset Photo. Each resulting document passed schema validation.
- On the physical Wayland desktop, the Settings GUI fixture opened the real Settings window with synthetic configuration and an in-process session. The capture harness used the same UI libraries and added window grabs and explanatory callouts. Both layouts passed the mirror, independence, reset and persistence checks. Only the synthetic card appears below.

The first run found a stale Settings test object from the baseline build and a video test that tried to drive a hidden window. Recompiling the test and showing the window before driving it resolved both failures. These checks do not establish release acceptance on other desktops or test a live screen recording.

## Standard layout

![Blue numbered step in Photo](standard-photo-step.png)

![Video arrow with an eight-pixel stroke](standard-video-arrow.png)

## Silver layout

![Blue numbered step in Photo](silver-photo-step.png)

![Video arrow with an eight-pixel stroke](silver-video-arrow.png)
