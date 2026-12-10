# Recording Review Window Redesign — Locked Pre-Build Baseline (v16)

This record captures the 26 rendered states and design specification for the full-width five-band recording review workbench (`ReviewWindow`, `src/record/`) evaluated in Pass 14 (Blind A/B 3–1 over v15, avg 7.75 vs 6.50; Solo avg 6.50/10) before transitioning to real Qt 6 C++ implementation.

## Contents
- `design.md`: Full specification for the five-band workbench (`WindowHeader`, Band 2 `[EditsRail | FrameView]`, Band 3 two-row `WorkbenchBar`, Band 4 full-width `FilmstripTimeline`, Band 5 `DeliveryFooter`).
- `mock.html`: Self-contained source for the 26 rendered PNG states.
- `*.png`: 26 rendered states covering `1440×900` and `1100×700`, Light and Dark themes, and `100%` / `150%` text scaling (`PUTGD_TEXT_SCALE=1.5`).
