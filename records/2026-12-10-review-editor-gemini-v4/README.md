# Recording Review Window (`ReviewWindow`) — Converged v4 (Accepted Over v3)

Accepted iteration `v4` of the Gemini 4 design council's `ReviewWindow` redesign, verified via a strictly blind head-to-head A/B evaluation (`Design R = v3` vs `Design S = v4`) across all four Gemini 4 seats.

## Blind Head-to-Head Results (`v4` vs `v3`)

| Reviewer | v3 (`Design R`) | **v4 (`Design S`)** | Margin |
|---|---:|---:|---:|
| Gemini 4 Neon (`xhigh`) | 7/10 | **8/10** | +1 |
| Gemini 4 Hydrogen (`xhigh`) | 7/10 | **8/10** | +1 |
| Gemini 4 Carbon (`high`) | 7/10 | **8/10** | +1 |
| Argon (orchestrator) (`xhigh`) | 7/10 | **9/10** | +2 |
| **Mean (all 4 seats)** | **7.00/10** | **8.25/10** | **+1.25 (4–0)** |

## What Changed From v3 to v4

- Separated Local Output (`[System audio]` `[MP4 · H.264 ▾]` `[Save a copy…]`) from Upload (`│ [Destination · Sharing ▾]` `[Encrypt]` `[Upload]`), keeping destination limit warnings off local saves and tightening `Output & destination` to `395 px` (`< 410 px` cap).
- Restored real determinate `progress.exportFraction` (`Saving MP4 copy… 64%`) in a dedicated `34 px` `ExportProgressBar` matching `session-contract.md:148`.
- Painted flush 3-layer cover selection rings with zero unblurred interior pixel bleed, unified Light-mode dark translucent trim scrims, visible `1 px` Band 3 dividers, inset editable `QLineEdit` boundary timestamps, `Preview silent`, labeled `[Select]` at `1100×700`, and canonical `[Upload to Litterbox instead]`.
