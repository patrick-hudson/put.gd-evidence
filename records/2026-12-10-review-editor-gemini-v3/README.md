# Recording Review Window (`ReviewWindow`) — Converged v3 (Accepted Over v2)

Accepted iteration `v3` of the Gemini 4 design council's `ReviewWindow` redesign, verified via a strictly blind head-to-head A/B evaluation (`Design P = v3` vs `Design Q = v2`) across all four Gemini 4 seats.

## Blind Head-to-Head Results (`v3` vs `v2`)

| Reviewer | v2 (`Design Q`) | **v3 (`Design P`)** | Margin |
|---|---:|---:|---:|
| Gemini 4 Neon (`xhigh`) | 7/10 | **8/10** | +1 |
| Gemini 4 Hydrogen (`xhigh`) | 6/10 | **8/10** | +2 |
| Gemini 4 Carbon (`high`) | 7/10 | **9/10** | +2 |
| Argon (orchestrator) (`xhigh`) | 8/10 | **9/10** | +1 |
| **Mean (all 4 seats)** | **7.00/10** | **8.50/10** | **+1.50 (4–0)** |

## What Changed From v2 to v3

- Calm neutral active `[System audio]` toggle (`pal.selected` + `pal.borderStrong`), reserving amber for `Encrypt`, warnings, and edit marks.
- Causal Band 5 footer order (`[System audio]` `[Delivery Capsule]` `[Save a copy…]` │ `[Encrypt]` `[Upload]`), popover anchored directly over the capsule (leaving `Trim Out` uncovered), borderless `Over limit` tag, `1080p60` metadata, upfront `Encrypt up to 64 MB` on Catbox, and no `"kept"` on unedited clips.
- Proportional `16:9` filmstrip tiles (`6`–`10` tiles across heights), `#ECEBE6` Light-mode cover pill fills, labeled `[Select]` at desktop width, `Here` boundary snap buttons, dual-slot `armBlur` warning preservation, disabled `Discard…` during export, and `Ui::scaled(38)` + worst-case edited-clock breakpoint math.
