# Recording Review Window (`ReviewWindow`) — Round 5 Full-Send Exploration (Gemini 4 Council)

Unconstrained exploration round ("no rules, full send, anything goes") run after checkpointing Converged v2 in Draft PR #2509 (`0512b7074`). All design constraints — manifesto, five-band layout, window-size rules, existing contracts, native widgets, and Qt feasibility — were lifted. Each of the four Gemini 4 seats produced **two structurally distinct concepts** (8 concepts total, dark and light renders at `1440×900`), followed by **one blind comparison scoring pass** against **Converged v2** as an anonymized baseline (`A`–`I`). No concepts were merged.

## Blind Comparison Leaderboard (All 9 Distinct Candidates, `A`–`I`)

Seats: **Gemini 4 Neon** (`xhigh`), **Gemini 4 Hydrogen** (`xhigh`), **Gemini 4 Carbon** (`high`), **Argon (orchestrator)** (`antigravity / gemini-pro-orchestrator-argon`, `xhigh`). `*` marks a seat scoring its own anonymized concept. Every candidate was scored `/10` on **Breakthrough**, **Clarity & Speed**, **Visual Craft**, and **Overall** (holistic, not an average).

| Rank | Cand. | Concept Name | Author | Neon | Hydrogen | Carbon | Argon (orchestrator) | Overall (All) | Overall (Excl. Author) | Breakthrough | Clarity & Speed | Visual Craft |
|---:|:---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1** | **G** | **BEATMAP** | Hydrogen C1 | 9 | 9* | 8 | 7 | **8.25** | **8.00** | 8.00 | 8.25 | 8.50 |
| **2** | **B** | **TRACECUT** | Neon C2 | 8* | 8 | 7 | 9 | **8.00** | **8.00** | **9.25** | 7.50 | 8.75 |
| **3** | **D** | **Converged v2 (Baseline)** | Baseline (PR #2509) | 8 | 7 | 8 | 9 | **8.00** | **8.00** | 4.50 | **9.25** | **9.25** |
| **4** | **F** | **VERNIER** | Neon C1 | 7* | 7 | 6 | 8 | **7.00** | **7.00** | 8.00 | 6.75 | 7.75 |
| **5** | **A** | **FOLDLINE** | Carbon C1 | 6 | 6 | 5* | 8 | **6.25** | **6.67** | 8.50 | 5.75 | 7.75 |
| **6** | **C** | **CYCLOTRON** | Hydrogen C2 | 6 | 4* | 6 | 7 | **5.75** | **6.33** | 6.75 | 6.00 | 6.75 |
| **7** | **I** | **Contact-Sheet Darkroom** | Argon (orchestrator) C2 | 5 | 7 | 4 | 7* | **5.75** | **5.33** | 7.75 | 5.25 | 7.50 |
| **8** | **H** | **CHRONOSCOPE** | Carbon C2 | 4 | 5 | 5* | 7 | **5.25** | **5.33** | 8.75 | 5.00 | 5.50 |
| **9** | **E** | **ChronoLens** | Argon (orchestrator) C1 | 4 | 4 | 5 | 6* | **4.75** | **4.33** | 7.25 | 5.00 | 5.00 |

## The 8 Distinct Concepts (Kept Unmerged)

1. **BEATMAP** (`concepts/hydrogen/concept1.{md,dark.png,light.png}` — Cand. G, **8.25** / **8.00** excl. author): Spatial Moment-Constellation & Command Canvas. Replaces the linear timeline with a 2D graph of semantic screen Beats linked by Bezier wires, collapses dead air into one-click `-5.6s` accordion bridges with `▶ Seam` audition, and keeps the active Beat in a `96%` Hero Artboard with manual `Select`/`Redact`/`Blur`/`Split Beat`, beat-scoped scrubber, and `⌘K` palette.
2. **TRACECUT** (`concepts/neon/concept2.{md,dark.png,light.png}` — Cand. B, **8.00** / **8.00** excl. author, **#1 Breakthrough 9.25**): Zero-Timeline Semantic Event-Script & Command-Palette Editor. Compiles a recording into a code-foldable IDE execution trace (`z` folds idle waits, `/` greps screen OCR), wires redacted tokens via cubic Bézier tethers to scroll-tracked masks (`↑142px`) in a live mirror, emits `rustc`-style `warn[reversible-blur]` diagnostics (`[B] Burn Solid`), and chains `⌘K` shipping pipelines.
3. **VERNIER** (`concepts/neon/concept1.{md,dark.png,light.png}` — Cand. F, **7.00** / **7.00** excl. author): Full-Bleed Optical Stage & 360° Radial Chronograph. Continuous radial gear-down scrubbing (`1×` hub to `0.1×` outer vernier), outward flick ejection of dead-air wedges (`-6.2s`), inner secret hazard arc, OCR scroll-locked burns + manual `Lasso Burn`, and quantified `~78%` reversible-blur honesty check.
4. **FOLDLINE** (`concepts/carbon/concept1.{md,dark.png,light.png}` — Cand. A, **6.25** / **6.67** excl. author, **Breakthrough 8.50**): Zero-Playhead Spatial Contact Sheet. Unfolds action beats onto an information-weighted Bento Lighttable with 3D accordion paper pleats for stalls, perforated tear stubs for trims, and a glowing Cross-Panel Optical Exposure Trace tracking a secret across scrolled panels (`634/634 frames`).
5. **CYCLOTRON** (`concepts/hydrogen/concept2.{md,dark.png,light.png}` — Cand. C, **5.75** / **6.33** excl. author): Full-Bleed Darkroom Stage & Polar Radial Chronometer. Dual-radius analog gear wheel paired with a bottom-right Shutter Pod, 12 o'clock loop-seam inspection, pie-wedge quiet excision, and sightlines tying cover arcs to frame capsules.
6. **The Contact-Sheet Darkroom** (`concepts/argon/concept2.{md,dark.png,light.png}` — Cand. I, **5.75** / **5.33** excl. author): Spatial 2D Moment Matrix & Temporal X-Ray Lightbox. 8 simultaneous scene plates with grease-pencil idle strikes and brass trim brackets feeding a right-hand Temporal X-Ray Composite Stack with 3 live scroll-offset verification crops.
7. **CHRONOSCOPE** (`concepts/carbon/concept2.{md,dark.png,light.png}` — Cand. H, **5.25** / **5.33** excl. author, **#2 Breakthrough 8.75**): Full-Bleed 1:1 Direct-Pixel Stage & 360° Orbital Bezel. Click *where* on the 1:1 video to edit *when*: clicking a spinner modal indexes and ejects its `-8.4s` static lifespan; clicking a secret projects its 4-step `246px` scroll lifeline on glass.
8. **ChronoLens** (`concepts/argon/concept1.{md,dark.png,light.png}` — Cand. E, **4.75** / **4.33** excl. author): Vertical Elastic Event-Beat Spine & Orbital Redaction Loupe. Vertical semantic beat spine on the left with collapsible dead-air capsules and spring-loaded trim pleats, paired with an on-canvas rotary redaction loupe (`±2.0s` fine scrub) over the secret.

## Directory Index

- `concepts/{neon,hydrogen,carbon,argon}/` — `concept1.md`, `concept2.md`, and Dark/Light `1440×900` PNGs for all 8 concepts
- `scoring/` — `KEY.md` and all 4 blind comparison reviews (`review-{neon,hydrogen,carbon,argon}.md`)
- Baseline `Converged v2` mocks and spec live in `records/2026-12-10-review-editor-gemini-council` (`96bed0f6dc3ebaf562079551e54a38894f72111e`).
