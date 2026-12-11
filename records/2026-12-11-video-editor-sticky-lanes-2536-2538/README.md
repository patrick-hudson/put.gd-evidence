# Video review editor: sticky Redact/Blur (#2536) and expandable multi-lane timeline (#2538)

Live graphical before/after verification on Linux Mint 22.3 Cinnamon 6.6.4 (X11, `m74`) and native Wayland GUI suite verification on Kubuntu 26.04 Plasma 6.6.6 (Wayland, `k72`).

## Screenshots

- `01-before-nightly-m74.png` — Installed nightly (`26.1209.8515~nightly`) reproducing `#2536` (Redact disarms back to Select after placing cover 3) and `#2538` (3 full-clip redactions collapse to 1 visible lane + empty lane 1 + `+2` chip; timeline height is fixed).
- `02-after-compact-sticky-m74.png` — Candidate (`feat/video-editor-sticky-lanes-2536-2538`) at compact default height after 3 consecutive real X11 drags without re-clicking Redact: Redact stays armed, draggable timeline divider appears above the timeline, and both visible lanes (`Redaction 2`, `Redaction 3`) stay populated alongside the non-evicting `+1` footer chip and vertical lane scrollbar.
- `03-after-expanded-lanes-m74.png` — Candidate after switching to sticky Blur (`B`), placing cover 5, and dragging the timeline divider upward (+88 px via real X11 pointer drag): all 5 covers (`Redaction 1`–`4`, `Blur 5`) stack cleanly on separate editable lanes with `hiddenCovers = 0` and the video stage scaled to `Fit · 86%`.

## Live Messy-Input & Export Verification

- `report-m74.json` — Structured metrics from live `m74` Cinnamon X11 acceptance + seeded `#1786`-style messy human-input simulation (`seed=25362538`): 6 accidental tiny micro-drags rejected, handle resize while Redact stays armed, mid-drag Escape cancelling only the drag while keeping Redact armed, sticky Delete + Undo/Redo, lane-4 right-edge retime drag, mouse-wheel lane scrolling, and exported MP4 pixel verification (`meanLum <= 0.04` on all 4 solid redactions).
- `k72` Kubuntu 26.04 Plasma 6.6.6 Wayland (`QT_QPA_PLATFORM=wayland`): full 36/36 `test_review_window_actions` native Wayland GUI test pass including sticky placement, micro-drag refusal, mid-drag Escape, and N-lane timeline expansion/scrolling.
