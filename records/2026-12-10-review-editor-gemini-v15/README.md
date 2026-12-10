# Review Window Redesign — Gemini 4 Council v15

Converged Qt 6 Widgets design for put.gd's `ReviewWindow` (`src/record/`) from Pass 13 (4–0 blind A/B over v14, `8.50` vs `6.00`): passes `reviewFooterProblem()` (`9 px` bottom inset on all 25 renders, `106 px` `150%` 2-row footer), unscaled view-space `8×8 px` cover handles on `FrameView`, compact 1-lane `136 px` Band 4 reclaiming `+38–48 px` stage height at `1100×700`, authentic two-line `FormatBox` `FormatDelegate` with verbatim `record.toml:549–567` descriptions, distinct `uploadDestinationMenu` (`QToolButton`, disabled during local save) vs `uploadDestinationChoice` (`Ui::choiceBox()` `QComboBox`), verbatim `Shows from →` / `Until →` cover seek links, `3.87:1+` WCAG 1.4.11 idle cover-bar borders, `32×32 px` / `40×40 px` transport & icon targets, exact `Theme::Palette` tokens, and explicit `WindowHeader` / `RecordSession` / `record.toml` contracts.

## Files
- `design.md` — full specification
- `mock.html` — self-contained HTML/CSS prototype using `Theme::Palette` tokens
- `*.png` — 25 rendered states verified via Chromium
