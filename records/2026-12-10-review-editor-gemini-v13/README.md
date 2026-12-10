# Review Window Redesign — Gemini 4 Council v13

Converged Qt 6 Widgets design for put.gd's `ReviewWindow` (`src/record/`) from Breakthrough Round 3 (Pass 11): unified 2-row `WorkbenchBar` across `1.0×` and `150%`, `[Edits · N]` anchored directly above left-docked `EditsDrawer` (`Δx = 0 px`), flush `Starts →` / `Ends →` seek links + verbatim `Set to playhead`, unmodified real `putgd::BlurRadius` (width-adaptive `[16 px ▾]` at `1100×700 @ 150%`), `0 px` stage shift during export progress (`CE_ProgressBar`) & earlier-copy receipt, fixed-height filmstrip track, `16.8:1` paused `dualOutline` on active covers, `> 13:1` two-tone overview tick, and `1100×700 @ 150%` 3-line wrapped notice proof (`FrameView = 192 px ≥ 180 px`).

## Files
- `design.md` — full specification
- `mock.html` — self-contained HTML/CSS prototype using `Theme::Palette` tokens
- `*.png` — 24 rendered states verified via Chromium
