# Annotation defaults after the Settings and test changes

[Code #2571](https://github.com/patrick-hudson/put.gd-desktop/pull/2571) at `14d1217834383105f817a49ec5c0ae21be138bf8` on `5429d089ec3e184e380f541c3b8dad320c1421e3`. The [documentation](https://github.com/patrick-hudson/put.gd-desktop/pull/2572) is at `ae541100bd8edf1df97a78cad85d7f68a4edca32`.

On k72, Kubuntu 26.04.1 with Plasma 6.6.6 Wayland and Qt 6.10.2, the dev preset built the resident, CLI, image and recording helpers, and four test targets. The local connection ended before Ninja finished. The original build completed on the host, and a second build command successfully verified all eight targets. [SHA-256 identities](sha256-14d121783.txt) include the capture harness.

- The dev CTest preset passed settings_contract, gui_editor_window, gui_settings_general and gui_review_window_actions in both standard and Silver layouts. The General suite now includes Advanced, History preview quality and Silver preference coverage. The video suite checks that a malformed mask reports the mask itself as invalid.
- The locked MCP integration suite passed all seven tests with the production CLI and a private offscreen resident.
- The combined Settings fixture opened the real window with synthetic data on the physical Wayland session. Independent styles, copying both ways, editing after copying, reset and persistence passed in both layouts. The four annotated Settings cards matched [the previous captures](README.md) byte for byte. The desktop and quiet leases were released.

These focused checks do not establish release acceptance across all desktops.
