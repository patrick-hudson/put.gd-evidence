# Recording Review Window (`ReviewWindow`) — Converged v5 (Accepted Over v4)

Accepted iteration `v5` of the Gemini 4 design council's `ReviewWindow` redesign, verified via both a blind head-to-head A/B (`Design U = v5` vs `Design V = v4`) and an independent comparator-free solo critique across all four Gemini 4 seats.

## Blind Evaluation Results (Pass 3)

| Reviewer | A/B: v4 (`V`) | **A/B: v5 (`U`)** | A/B Margin | **Solo: v5 (Absolute)** |
|---|---:|---:|---:|---:|
| Gemini 4 Neon (`xhigh`) | 6/10 | **8/10** | +2 | **7/10** |
| Gemini 4 Hydrogen (`xhigh`) | 6/10 | **8/10** | +2 | **7/10** |
| Gemini 4 Carbon (`high`) | 7/10 | **9/10** | +2 | **6/10** |
| Argon (orchestrator) (`xhigh`) | 8/10 | **9/10** | +1 | **7/10** |
| **Mean (all 4 seats)** | **6.75/10** | **8.50/10** | **+1.75 (4–0)** | **6.75/10** |

## What Changed From v4 to v5

- Split `Output & destination` into focused `FormatPopover` and `DestinationPopover` (`~238 px` vs `395 px`), stating Encrypt limits on every destination row and adding `↑` on `[↑ Upload to Litterbox instead]`.
- Inset the timeline ruler/axis to `11 px` outer trim gutters (`0:00` ruler, Trim In inner edge, and `0:00.0` playhead align on the exact same X) and hid the idle continuity rail on unedited clips.
- Kept `[Project archive · Shared link ▾]` unelided at `1100×700`, reported accurate `1080p` zoom (`Fit · 54%` / `34%`), removed bordered idle keycaps and competing `[Clear]` during placement, unified `Silent preview`, and added local `[Encrypt ⓘ]` callout + `EditsLedgerPopup` scroll clamping.
