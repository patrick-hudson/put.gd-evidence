# Settings → Capture split into three pages (#2151, PR #2172)

UI catalog renders (offscreen, `putgd-ui-catalog`) of branch `feat/2151-capture-settings-pages` at
commit e9cb917a0 (no visible change since, through 6d3076c20), annotated with red callouts.
`01-before-capture-nightly.png` is the nightly catalog before the change.

- 01: before, the single Capture page.
- 02–04: after, Capture, Save & share and Text & redaction, dark, 1440x960.
- 05: Save & share with no destination and no local copy, 1060x680.
- 06: Custom file-name pattern opened (light).
- 07: Random names hides Custom file-name pattern.
- 08: Text & redaction at 150% text and 1060x680.
- 09: the sensitive-text card's states: off, on with kinds, and both states with text recognition unavailable.

Real-desktop check (CI AppImages of the PR; frames show only put.gd's window or its notification):
- 10: aurora-amd, Plasma Wayland, build 26.1130.7483-dev+g086a811c1c43: Tab reached Custom file-name pattern (full-row focus ring).
- 11: m74, Cinnamon X11, same build: Space opened it.
- 12: m74, build 26.1130.7482-dev+g6d3076c20ffc: Save & share with no output, after a restart.
- 13, 14: aurora-amd and m74, same build: the output_required notification names Settings → Save & share, with a literal "&".
