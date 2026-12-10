# Recording Review Window (`ReviewWindow`) — Gemini 4 Design Council

Design council record for the redesign of put.gd's recording review window (`ReviewWindow`, `src/record/`), judged strictly against `docs/design/design-manifesto.md` (12 items + holistic Overall), `docs/design/visual-language.md`, and `docs/design/voice.md`.

## Council Composition (Strictly Gemini 4)

| Seat | Label | Provider / Model | Effort / Thought Level |
|---|---|---|---|
| 1 | Gemini 4 Neon | `antigravity / gemini-4-neon` | `xhigh` |
| 2 | Gemini 4 Hydrogen | `antigravity / gemini-4-hydrogen` | `xhigh` |
| 3 | Gemini 4 Carbon | `antigravity / gemini-4-carbon` | `high` |
| 4 | Argon (orchestrator) | `antigravity / gemini-pro-orchestrator-argon` | `xhigh` |

*(Note: `opencode/gemini-4-argon` was unavailable; Sr Manager approved `antigravity / gemini-pro-orchestrator-argon` at `xhigh`, labeled "Argon (orchestrator)" throughout.)*

---

## Score Progression Across All Rounds

All reviews in Rounds 2, 3, and 4 were strictly blind: anonymized proposals/specs and rendered PNGs, zero author or iteration leaks, no target score, and no pass/fail threshold. Overall is a holistic judgment (`/10`), not an average.

### Round 2 — Blind Comparative Scoring of Round 1 Independent Proposals

Key (`round2/KEY.md`): **A = Carbon**, **B = Neon**, **C = Argon (orchestrator)**, **D = Hydrogen**. (`*` marks a seat scoring its own anonymized proposal.)

| Reviewer | Cand. A (Carbon) | Cand. B (Neon) | Cand. C (Argon (orchestrator)) | Cand. D (Hydrogen) |
|---|---:|---:|---:|---:|
| Gemini 4 Neon | 7 | 8* | 5 | 6 |
| Gemini 4 Hydrogen | 7 | 7 | 5 | 6* |
| Gemini 4 Carbon | 7* | 7 | 6 | 5 |
| Argon (orchestrator) | 9 | 8 | 7* | 7 |
| **Mean (all 4 seats)** | **7.50** | **7.50** | **5.75** | **6.00** |
| **Mean (excl. author)** | **7.67** | **7.33** | **5.33** | **6.00** |

### Round 3 — Blind Scoring of Converged v1 (`round3/v1-design.md`)

| Reviewer | Converged v1 Overall | Notes |
|---|---:|---|
| Gemini 4 Neon | 6/10 | Caught custom header/title bar conflict, 612 px popover, compact footer overflow, placing contradiction |
| Gemini 4 Hydrogen | 6/10 | Caught `visual-language.md:441-442` conflict, compact alert video overlap, disabled Cut during placement |
| Gemini 4 Carbon | 7/10 | Caught `Redaction 1` vanishing during placement, single-line handle collision, compact 2-lane filmstrip collapse |
| Argon (orchestrator) | 8/10 | Caught active-page `WorkbenchBar` jump, light-mode cut haze, dead-end `Try H.265` (`265 MB > 200 MB`) |
| **Mean (all 4 seats)** | **6.75/10** | Dipped below best single Round 1 proposals due to unpolished edge states and title-bar conflict |

### Round 4 — Blind Head-to-Head A/B: Best Single Proposal (`X`) vs. Converged v2 (`Y`)

Key (`round4/KEY.md`): **Proposal X = Round 1 Best Single Proposal (Gemini 4 Carbon)**, **Proposal Y = Converged v2 (`converged/design.md`)**. (`*` marks Carbon scoring its own anonymized Round 1 proposal.)

| Reviewer | Proposal X (Carbon R1) | Proposal Y (Converged v2) | Margin (Y − X) | Verdict |
|---|---:|---:|---:|---|
| Gemini 4 Neon | 6/10 | **8/10** | +2 | Proposal Y wins decisively |
| Gemini 4 Hydrogen | 5/10 | **8/10** | +3 | Proposal Y wins decisively (0 `[high]` on Y) |
| Gemini 4 Carbon | 6/10* | **8/10** | +2 | Proposal Y wins decisively (0 `[high]` on Y) |
| Argon (orchestrator) | 7/10 | **9/10** | +2 | Proposal Y wins decisively (0 `[high]`/`[medium]` on Y) |
| **Mean (all 4 seats)** | **6.00/10** | **8.25/10** | **+2.25** | **Unanimous 4–0 for Converged v2** |
| **Mean (excl. X author Carbon)** | **6.00/10** | **8.33/10** | **+2.33** | **Unanimous** |

#### Round 4 Per-Item Breakdown for Converged v2 (`Proposal Y`)

| # | Manifesto Item | Neon | Hydrogen | Carbon | Argon (orchestrator) | Mean |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Useful (Rams 2) | 9 | 8 | 9 | 10 | **9.00** |
| 2 | Understandable (Rams 4) | 7 | 8 | 9 | 9 | **8.25** |
| 3 | As little design as possible (Rams 10) | 8 | 9 | 9 | 9 | **8.75** |
| 4 | Unobtrusive (Rams 5) | 8 | 8 | 8 | 9 | **8.25** |
| 5 | Honest (Rams 6) | 8 | 8 | 8 | 10 | **8.50** |
| 6 | Aesthetic and thorough (Rams 3 & 8) | 8 | 8 | 8 | 9 | **8.25** |
| 7 | Long-lasting (Rams 7) | 9 | 9 | 9 | 10 | **9.25** |
| 8 | Stewardship over choice (Pragmatic 3) | 8 | 8 | 9 | 9 | **8.50** |
| 9 | Purpose over art (Pragmatic 4) | 8 | 8 | 8 | 9 | **8.25** |
| 10 | Realism and communication (Pragmatic 2 & 1) | 8 | 8 | 9 | 9 | **8.50** |
| 11 | Feedback and recovery (Nielsen 1/5/9; Raskin) | 8 | 8 | 8 | 9 | **8.25** |
| 12 | Calm and posture (Calm Tech; Cooper) | 8 | 8 | 9 | 9 | **8.50** |
| — | **Overall (Holistic)** | **8** | **8** | **8** | **9** | **8.25** |

---

## Converged Design Summary (`converged/design.md`)

**The Unified Screening Workbench** replaces the 6–7 stacked horizontal bands + permanent `280 px` right tutorial sidebar with five clean, full-width bands under the **native desktop title bar** (`visual-language.md:441-442`):

1. **Band 1 — Studio Tool Bar (`44 px`):** Left: `[Select]` `[Cut]` `[Redact]` `[Blur]` + `Undo`/`Redo`. Center: spacious zero-shift status/warning slot (`~240 px` freed by keeping the native desktop title bar — reversible-blur warning with 1-click `[Use Redact]`, placement instructions + `[Cancel]`, over-limit destination warning + 1-click switch, or errors fit inline even at `1100×700`). Right: 1-click `[Fit · 54% | 100%]` viewer switch + flat `[Edits · N ▾]` ledger popover.
2. **Band 2 — Full-Width Cinema Stage (`1440×604` / `1100×386`, 0 px shift):** Full window width edge-to-edge (+41% larger stage well on open). Dual-contrast `#E8B66D` + `#121212` selection ring offset `1.5 px` outward (mid-edge handles hidden below `36 px` cover height); no colliding on-canvas text pills; committed covers stay painted opaque during new placements; Selected-Cover Ghost Bounds when playhead is outside cover span.
3. **Band 3 — Invariant Mid-Deck `WorkbenchBar` (`44 px` 1-row / `2×38 px` 2-row compact, height pre-computed from worst-case `Blur` + edited clock so selection changes never shift the stage):** Left: Play/Speed, distinct film-frame steppers (`frame-back`/`frame-forward`), plain-English `output · source` clock + `Silent preview`. Center: live in-place inspector (`Time Selection` with `Cut`/`Redact`/`Blur`/`Clear`, `Cut` with `Restore`/`Play across`, `Redaction`/`Blur` with `Redact|Blur` switch + `Strength`) using one uniform `Starts [⇤ | m:ss.s | Here]` / `Ends [⇥ | m:ss.s | Here]` grammar. Right: `Skim`, `Snap`, `[− | Fit all | +]` timeline zoom.
4. **Band 4 — Locked-Height Adaptive Timeline Deck (`156 px` default / `142 px` compact, `≥56 px` filmstrip floor):** Two-tier ruler (playhead at `0:00.0` never splits `Trim In`), `3 px` Output Continuity Rail, lush full-height filmstrip when 0 covers exist yielding internally to interval-packed Cover Lanes (capped at 1 lane + `+N` at compact height), translucent dark scrim cut hatching legible in both Dark and Light themes, top-seam `✂ 6.5 s` cut chip, playhead clipped above cover bars.
5. **Band 5 — Coupled Delivery Footer (`52 px`) & Shadowless `384×386 px` Popover:** Left: isolated `Discard…` │ `Not uploaded · 0:20.3 kept · ~14.2 MB`. Right: 1-click `[🔊 System audio]` + unified `[MP4 · H.264 │ Project archive · Shared link ▾]` capsule + `[Save a copy…]` │ `[🔒 Encrypt]` + sole neutral primary `[↑ Upload]`. Popover offers 4-way `MP4 | WebM | GIF | WebP`, side-by-side `H.264`/`H.265`, explicit Litterbox `Expires in 72 hours · Up to 1 GB`, suppresses dead-end `[Try H.265]` when still over limit, and omits duplicate checkboxes. During export, right controls swap cleanly for inline determinate progress + `[Cancel]`.

### Five Agreed Round 4 Build-Time Refinements (Zero Structural Change)

1. **Calm neutral `[🔊 System audio]` active state:** Use `pal.selected` + `pal.borderStrong` instead of amber warning tint (flagged independently by Neon, Hydrogen, and Carbon) so amber is strictly reserved for `Encrypt`, warnings, and edit marks.
2. **Causal Band 5 footer grouping:** Order right controls `[🔊 System audio]` `[MP4 · H.264 │ Destination · Sharing ▾]` `[Save a copy…]` │ `[🔒 Encrypt]` `[↑ Upload]` so format/audio visually govern local saving and upload-only `Encrypt` sits strictly beside `Upload` (Neon).
3. **`Here` instead of bare `Set` in `BoundaryControl`:** Prevents "submit typed text" confusion while keeping tooltips `Set start/end to current playhead (I/O)` (Neon).
4. **Honest export progress widget & wording:** Use a determinate `QProgressBar` (`"Saving copy… 64%"` / `"Preparing upload… 64%"`, not indeterminate `Ui::ActivityStrip`), disable `Discard…` while encoding, and omit `"kept"` on unedited clips (`"3:14.0"` instead of `"3:14.0 kept"`) (Hydrogen, Neon, Carbon).
5. **Dual-slot `armBlur` + scaled 2-row heights:** During `armBlur`, keep the reversible-blur warning in Band 1 while placing `Draw the blur · … [Cancel]` in Band 3; compute `WorkbenchBar` 2-row height from `Ui::scaled()` and worst-case edited clock width so `150%` text never clips or jumps (Carbon, Hydrogen, Neon).

---

## Visual Catalog (Converged v2 Renders)

- `converged/open-dark.png` — `1440×900` Dark, unedited open
- `converged/open-light.png` — `1440×900` Light, unedited open
- `converged/edit-dark.png` — `1440×900` Dark, trim + cut + Redaction 1 selected + Encrypt ON
- `converged/edit-light.png` — `1440×900` Light, trim + cut + Redaction 1 selected
- `converged/placing-dark.png` — `1440×900` Dark, placing Redact over selection (committed Redaction 1 opaque)
- `converged/blur-light.png` — `1440×900` Light, Blur 2 selected + reversible-blur warning + Strength stepper
- `converged/export-dark.png` — `1440×900` Dark, Output & destination popover + Catbox 200 MB limit warning
- `converged/limit-compact-dark.png` — `1100×700` Dark, compact width + closed-popover over-limit banner
- `converged/exporting-dark.png` — `1440×900` Dark, inline export progress + Cancel
- `converged/compact-dark.png` — `1100×700` Dark, compact 2-row Workbench + Cut selected + flat Edits popover

## Directory Index

- `converged/` — Final converged specification (`design.md`), HTML/CSS mock (`mock.html`), and 10 PNG renders
- `before/` — Baseline `origin/nightly` (`33befecec`) UI catalog renders for direct comparison
- `round1/{neon,hydrogen,carbon,argon}/` — Independent Round 1 proposals and 24 PNG renders
- `round2/` — Blind comparative scoring key and all 4 blind reviews
- `round3/` — Converged v1 spec and all 4 blind reviews
- `round4/` — Blind head-to-head X-vs-Y key and all 4 blind A/B reviews
