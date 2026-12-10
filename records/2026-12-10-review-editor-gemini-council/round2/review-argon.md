# Blind Comparative Design Review — Recording Review Window (`ReviewWindow`)

**Reviewer:** Argon (Independent Principal Desktop UI/UX Designer & Qt 6 Widgets Specialist)  
**Scope:** Blind review of Candidates **A**, **B**, **C**, and **D** under `/home/patrick/work/review-gemini-council/round2/blind/{A,B,C,D}/` (`proposal.md` + 6 rendered PNGs each) against:
- [design-manifesto.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md)
- [visual-language.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md)
- [voice.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/voice.md)

---

## 1. Compact Comparison Score Matrix

Scores use the full 1–10 rubric from [design-manifesto.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md#L109-L122) (`10` = nothing worth changing, `8` = good with minor problems, `6` = works with noticeable problems, `4` or lower = gets in the user's way).

| Review Item | Candidate A | Candidate B | Candidate C | Candidate D |
| --- | :---: | :---: | :---: | :---: |
| **1. Useful** (Rams 2) | **9/10** | 8/10 | 8/10 | 8/10 |
| **2. Understandable** (Rams 4) | **8/10** | 7/10 | 7/10 | **8/10** |
| **3. As little design as possible** (Rams 10) | **9/10** | **9/10** | 6/10 | 6/10 |
| **4. Unobtrusive** (Rams 5) | **8/10** | 7/10 | 7/10 | 6/10 |
| **5. Honest** (Rams 6) | **9/10** | 8/10 | 7/10 | 7/10 |
| **6. Aesthetic and thorough** (Rams 3 & 8) | 8/10 | **9/10** | 6/10 | 7/10 |
| **7. Long-lasting** (Rams 7) | **9/10** | **9/10** | 8/10 | 8/10 |
| **8. Stewardship over choice** (Pragmatic 3) | **9/10** | 8/10 | 8/10 | 8/10 |
| **9. Purpose over art** (Pragmatic 4) | **9/10** | 8/10 | 7/10 | 7/10 |
| **10. Realism and communication** (Pragmatic 2 & 1) | **8/10** | **8/10** | 7/10 | 7/10 |
| **11. Feedback and recovery** (Nielsen 1/5/9; Raskin) | **8/10** | **8/10** | 6/10 | **8/10** |
| **12. Calm and posture** (Calm Tech; Cooper) | **9/10** | **9/10** | 7/10 | 7/10 |
| **12-Item Mean** | **8.58/10** | **8.17/10** | **7.00/10** | **7.25/10** |
| **Overall Judgment** | **9/10** | **8/10** | **7/10** | **7/10** |

---

## 2. Individual Candidate Scorecards & Forensic Findings

---

### Candidate A — "The Full-Bleed Screening Stage & Split-Duty Workbench"

- **Artifacts inspected:** [A/proposal.md](/home/patrick/work/review-gemini-council/round2/blind/A/proposal.md), [A/open-dark.png](/home/patrick/work/review-gemini-council/round2/blind/A/open-dark.png), [A/edit-dark.png](/home/patrick/work/review-gemini-council/round2/blind/A/edit-dark.png), [A/export-dark.png](/home/patrick/work/review-gemini-council/round2/blind/A/export-dark.png), [A/open-light.png](/home/patrick/work/review-gemini-council/round2/blind/A/open-light.png), [A/edit-light.png](/home/patrick/work/review-gemini-council/round2/blind/A/edit-light.png), [A/compact-dark.png](/home/patrick/work/review-gemini-council/round2/blind/A/compact-dark.png)

```
Item 1  Useful                        9/10  — Full-bleed 1440 px stage, 72 px panoramic filmstrip, 1-click footer audio toggle, Output Continuity Rail, and joined timestamp controls directly serve fast verification and editing; minor waste from a 38 px empty Covers track trench when 0 covers exist.
Item 2  Understandable                8/10  — Removing Cut from the 2D canvas header and placing the contextual Workbench between frame and filmstrip clarifies spatial vs. temporal causality, but icon-only [⇥] and [↤] buttons flanking timestamps require hover tooltips to distinguish seek from set-to-playhead.
Item 3  As little design as possible  9/10  — Eliminates the 280 px tutorial sidebar, dead top-bar Cut button, 4 bulky "Set to playhead" buttons, and nested compact overlay scrollbars; held back only by the permanent 38 px empty "Covers track" row on unedited clips and fake [I]/[O] keycap pills in the idle hint.
Item 4  Unobtrusive                   8/10  — Locked 616 px stage never jumps on warnings or selection, but the 380×540 px Flight-Check popover in export-dark.png covers the right third of the timeline (blocking TrimEnd), and the on-canvas Redaction 1 tag in edit-dark.png covers adjacent source code lines.
Item 5  Honest                        9/10  — Prominent non-shifting warningSurface reversible-blur banner with [Use Redact] in the Studio Header (edit-light.png), explicit Not uploaded pill, live ~14.2 MB / ~416 MB estimates, and explicit Shared link vs Private upload labels.
Item 6  Aesthetic and thorough        8/10  — Crisp 4 px grid, uniform m:ss.s timestamps everywhere, strong dark/light token contrast, and deterministic 2-row compact reflow (compact-dark.png) with zero clipped rows; held back by the vertical playhead line slicing through selected cover bars in edit-dark.png and edit-light.png.
Item 7  Long-lasting                  9/10  — Classic Braun/NLE horizontal deck geometry with zero trendy effects.
Item 8  Stewardship over choice       9/10  — Keeps Format, 1-click System audio, Save a copy, Destination, Encrypt, and Upload directly reachable in a left-to-right footer flow while tucking multi-codec size comparisons into the Flight-Check popover.
Item 9  Purpose over art              9/10  — The 3 px Output Continuity Rail above the filmstrip and deterministic 1-row/2-row Workbench split directly encode KeptSpans state and compact-window ergonomics.
Item 10 Realism and communication     8/10  — 100% buildable with standard Qt 6 Widgets, Ui::paintRoundedBox, and IconArt; loses points for drawing custom top window chrome with Not uploaded in the header instead of keeping the desktop title bar and placing Not uploaded in the footer per visual-language.md:441-443.
Item 11 Feedback and recovery         8/10  — Zero-shift header warnings, 1-click [Use Redact] and [Upload to Litterbox instead], far-left isolated Discard…, and #1786 feel fixes; deducted because the open Flight-Check popover in export-dark.png blocks the right trim handle while resolving a size limit, and [⇥]/[↤] icons risk seek-vs-set misclicks.
Item 12 Calm and posture              9/10  — Sovereign editing density with zero viewport resizing across all states and a calm, fast initial open.
Overall 9/10

Findings (grouped by item, most severe first):
- [high] item 10 — all 6 PNGs (A/open-dark.png through A/compact-dark.png) vs visual-language.md:441-443 — Proposal and renders draw custom top window chrome ("Review recording [• Not uploaded]" on the left, "— □ ×" on the right), violating visual-language.md:441-443 ("Recording review keeps the desktop title bar to preserve frame area and fit at enlarged text sizes; its Not uploaded state lives in the footer") — Keep the native desktop title bar for ReviewWindow, remove the custom "Review recording" and "— □ ×" widgets from StudioHeader, and place the [• Not uploaded] status pill in DeliveryFooter beside the clip telemetry.
- [medium] item 11 — A/export-dark.png (bottom-right "Output & upload destination" popover, x≈1010..1390, y≈265..840) — The 380×540 px Flight-Check popover extends across the Workbench Bar and Panoramic Timeline Deck, completely covering [•Skim] [•Snap] [🔍 Fit ▾], the 0:24..0:28 ruler, and the right amber trim bracket (TrimEnd), so a user who opens the popover to inspect a 416 MB > 200 MB limit cannot drag TrimEnd inward to shorten the clip while watching the size estimate — Anchor DeliveryFlightPopup to DeliveryFooter's top edge (y = footer.top() - popup.height() - 6) and cap its height or split format vs. destination so its bottom edge never overlaps FilmstripTimeline, OR position it over the lower-right well margin above WorkbenchBar (y ≤ 654).
- [medium] item 3 — A/open-dark.png, A/open-light.png, A/export-dark.png vs A/proposal.md:126 — Proposal §4.7 claims it removed the empty "No covers yet" dark box to give thumbnails 72 px height, yet open-dark.png, open-light.png, and export-dark.png still permanently allocate a 38 px empty trench below the filmstrip labeled "Covers track" even when 0 covers exist — Inside FilmstripTimeline's locked 148 px height, expand stripRect() from 72 px to 106 px when edit_.masks.isEmpty() and allocate the 34 px Covers lane dynamically inside that fixed 148 px deck only when ≥1 cover exists (zero stage resize, zero empty trench).
- [medium] item 6 — A/edit-dark.png (0:10.4), A/edit-light.png (0:23.4), A/compact-dark.png (0:19.5) — The vertical playhead needle draws straight through the selected cover bar ("| Redaction 1 |" in edit-dark.png, "| Blur 2 |" in edit-light.png) and pokes down to the bottom border of the timeline deck, visually bisecting the cover label text — In FilmstripTimeline::paintEvent, clip the vertical playhead line to QRect(x, rulerRect().top(), 2, stripRect().bottom() - rulerRect().top() + 1) so it terminates cleanly at the bottom of the filmstrip tiles and never crosses into the Covers lane.
- [medium] item 2 — A/edit-dark.png, A/edit-light.png, A/compact-dark.png (Workbench joined inputs: From [⇥ | 0:08.2 | ↤] and Until [0:12.6 | ⇤ | →]) — The joined timestamp controls flank the time field with two 26 px icon-only directional arrows ([⇥] to seek playhead to cover edge vs [↤] to set cover edge to playhead) that look nearly identical without hovering, and in edit-dark.png vs edit-light.png the Until control's right-hand icon flips direction — Replace the mutating set-to-playhead icon button with a clear short word label [Set] inside the joined control (From [⇥ | 0:08.2 | Set], Until [0:12.6 | ⇤ | Set]), matching Qt QPushButton clarity without hover tooltips.
- [low] item 4 — A/edit-dark.png (on-canvas Redaction 1 box at y≈590..645) vs A/proposal.md:146 — Proposal §5.2 claims an opaque #000000 fill, yet in edit-dark.png the fill (#090B0E) blends softly into the dark terminal background, and the external floating tag [▬ Redaction 1 0:08.2–0:12.6] sits directly over line 162 ("S3_ENDPOINT=https://s3.us-west-004...") immediately above the redaction box, obscuring the neighboring line the user checks to verify box placement — Paint Redact fills in pure #000000 with an inner 1 px high-contrast neutral ring, and hide or fade the floating on-canvas tag to 0% opacity while a resize handle is hovered/dragged (or render the tag inside the top-left corner of the opaque black box whenever box height ≥ Ui::scaled(32)).
- [low] item 3 — A/open-dark.png, A/open-light.png (Workbench center slot) vs A/proposal.md:140 — Proposal §5.1 specifies plain muted text "Drag filmstrip to select time · Press I / O to trim ends", but open-dark.png renders raised bordered keycap pills [I] [O] that look like tiny clickable buttons beside 36 px controls — Render the idle Workbench hint as plain Theme::textMuted text without bordered keycap boxes, and replace the 2-click [🔍 Fit ▾] timeline zoom button on the right with a direct 1-click [− | Fit | +] stepper.
```

---

### Candidate B — "The Full-Bleed Darkroom Workbench"

- **Artifacts inspected:** [B/proposal.md](/home/patrick/work/review-gemini-council/round2/blind/B/proposal.md), [B/open-dark.png](/home/patrick/work/review-gemini-council/round2/blind/B/open-dark.png), [B/edit-dark.png](/home/patrick/work/review-gemini-council/round2/blind/B/edit-dark.png), [B/export-dark.png](/home/patrick/work/review-gemini-council/round2/blind/B/export-dark.png), [B/open-light.png](/home/patrick/work/review-gemini-council/round2/blind/B/open-light.png), [B/edit-light.png](/home/patrick/work/review-gemini-council/round2/blind/B/edit-light.png), [B/compact-dark.png](/home/patrick/work/review-gemini-council/round2/blind/B/compact-dark.png)

```
Item 1  Useful                        8/10  — Adaptive 94 px→64 px filmstrip inside a locked 130 px timeline deck maximizes thumbnail clarity on open with zero stage shift when covers are added; loses a point because toggling audio or checking H.264/H.265 requires opening a 2-click top popover.
Item 2  Understandable                7/10  — Console Bar places tools right above the filmstrip and [Set] buttons are clearly labeled, but Skim and Snap are reduced to cryptic unlabeled icons, selected covers lack an on-canvas name tag, and the closed Delivery Capsule hides active codec.
Item 3  As little design as possible  9/10  — Cleanest initial open (open-dark.png, open-light.png) in the cohort with zero tutorial prose, zero empty "No covers yet" trench, and 3 quiet zones; minor deduction for duplicating the Encrypt control inside the Delivery Popover right below the header Encrypt button (export-dark.png).
Item 4  Unobtrusive                   7/10  — Top and bottom optical gallery mats frame the recording cleanly in open and edit states, but top-anchoring the 416×590 px Output & Delivery Popover (export-dark.png) drops a massive modal sheet directly across 55% of the center of the video frame.
Item 5  Honest                        8/10  — High-contrast amber reversible-blur warning pill with 1-click [Switch to Redact] in the Top Mat (edit-light.png), clear Fits / Over limit destination badges, and honest 64 MB split-encryption refusal text; discrepancy where proposal §4.7's claimed Top Mat limit warning pill is missing/obscured in export-dark.png.
Item 6  Aesthetic and thorough        9/10  — Best timeline rendering craft in the cohort: playhead terminates cleanly at the bottom of the filmstrip without piercing Redaction 1 or Blur 2 (edit-dark.png, edit-light.png), uniform m:ss.s timestamps, balanced optical mats, and centered 1100×700 compact layout (compact-dark.png); minor omission that the Edits popover is never shown open in any PNG.
Item 7  Long-lasting                  9/10  — Restrained darkroom mat framing and classic horizontal console proportions that will not date.
Item 8  Stewardship over choice       8/10  — Sensible defaults and side-by-side destination limit comparison inside the popover, though bundling Format, Audio, Size, and Destination into one top capsule adds friction to a frequent 1-click audio mute check.
Item 9  Purpose over art              8/10  — Repurposing the top and bottom optical gallery mats as fixed-height zero-shift slots for transient warnings and the Contextual Inspector Island is an elegant synthesis of framing and layout stability; slightly undermined by top-anchoring all delivery controls.
Item 10 Realism and communication     8/10  — Clean Qt 6 Widgets architecture (Ui::paintRoundedBox, QStackedLayout island, FilmstripTimeline playhead clipping); conflicts with visual-language.md:441-443 by moving all footer delivery controls and Not uploaded into a custom top window header.
Item 11 Feedback and recovery         8/10  — Clear [Switch to Redact], [Play across], [Restore], and [Upload to Litterbox instead] recovery actions and #1786 feel fixes; held back by placing destructive Discard… in the top title bar just 18 px from "Review recording · Not uploaded" where users click to drag the window.
Item 12 Calm and posture              9/10  — Exceptional peripheral calm at open and during timeline editing, with zero viewport bounce across all states.
Overall 8/10

Findings (grouped by item, most severe first):
- [high] item 4 — B/export-dark.png (Output & Delivery Popover, x≈512..928, y≈54..644) & B/proposal.md:170-172 — Because all delivery controls were moved into the Top Header, opening the 416×590 px Delivery Popover drops a massive modal sheet directly over the dead center of the video stage (covering >55% of the recorded frame), and the Top Mat limit warning pill claimed in proposal §4.7 ("Top Mat renders a centered zero-shift amber warning pill: ⚠ This clip may be about 416 MB...") is completely absent/covered in export-dark.png; additionally, export-dark.png shows two competing Encrypt controls simultaneously (a clickable [🔒 Encrypt] button in the header and a disabled "Encrypt upload" toggle switch inside the popover) — Keep delivery controls in a dedicated bottom DeliveryFooter (where Not uploaded also belongs per visual-language.md:441-443), render the over-limit warning pill visibly in the Top Mat or footer when popovers are closed, and remove the duplicate Encrypt switch inside the popover when a top-level Encrypt toggle is already present.
- [medium] item 11 — all 6 PNGs (B/open-dark.png through B/compact-dark.png, top-left header x≈195, y≈14) — Placing the destructive "Discard…" button inside the top window header only 18 px to the right of "Review recording · Not uploaded" puts session destruction in the primary window-drag grab zone (and violates visual-language.md:441-443, which keeps the desktop title bar for ReviewWindow) — Move "Discard…" to the far bottom-left of a bottom footer bar, isolated from window drag regions and primary export actions.
- [medium] item 8 — B/open-dark.png, B/edit-dark.png, B/compact-dark.png (Header Delivery Capsule "MP4 · System audio | Project archive · Shared link ▾") — Bundling Format, Codec, Audio inclusion, Estimated Size, and Destination into one single button hides the active video codec (H.264 vs H.265) when closed and forces 2 clicks (opening the 416×590 px modal over the video) just to mute or include system audio before uploading — Split the capsule into separate Format ([MP4 · H.264 ▾]), 1-click Audio toggle ([🔊 System audio]), and Destination ([Project archive · Shared link ▾]) controls.
- [medium] item 2 — all 6 PNGs (B/open-dark.png through B/compact-dark.png, Console Bar right cluster x≈1275..1335) — Skim and Snap are rendered as two unlabeled 28×28 px icon-only buttons (a vertical line over a box and a U-magnet) with a 2 px under-dot; without hovering for tooltips, users cannot recognize what either toggle does (violating Item 2: "clear without hovering or reading the documentation") — Include short text labels ([• Skim] [• Snap]) as in Candidates A and D, collapsing to icon-only only below 1100 px width if needed.
- [low] item 2 — B/edit-dark.png, B/edit-light.png (selected cover box on FrameView) — Selected cover boxes on the video canvas show the amber border and 8 handles but carry no on-canvas identification tag ("Redaction 1" / "Blur 2"), forcing the user's eye down to the Bottom Mat or Cover Lane to tell which cover is selected when multiple covers are visible on frame — Paint a compact external pill tag ([▬ Redaction 1 · 0:08.2–0:12.6]) anchored to the cover box's top-left corner in FrameView::paintEvent when not actively dragging a handle.
- [low] item 6 — B/edit-dark.png, B/edit-light.png, B/compact-dark.png vs B/proposal.md:161-165 — Proposal §4.6 specifies an on-demand [☰ Edits · 4] popover anchored 6 px above the Console Bar, but none of the 6 submitted PNGs render the open Edits popover to verify its visual geometry, row spacing, or stage overlap — Render the open EditsPopover in at least one edit or compact catalog state to verify row metrics and non-clipping behavior.
```

---

### Candidate C — "Full-Bleed Stage + Horizontal Contextual Inspector + Integrated Timeline Workbench"

- **Artifacts inspected:** [C/proposal.md](/home/patrick/work/review-gemini-council/round2/blind/C/proposal.md), [C/open-dark.png](/home/patrick/work/review-gemini-council/round2/blind/C/open-dark.png), [C/edit-dark.png](/home/patrick/work/review-gemini-council/round2/blind/C/edit-dark.png), [C/export-dark.png](/home/patrick/work/review-gemini-council/round2/blind/C/export-dark.png), [C/open-light.png](/home/patrick/work/review-gemini-council/round2/blind/C/open-light.png), [C/edit-light.png](/home/patrick/work/review-gemini-council/round2/blind/C/edit-light.png), [C/compact-dark.png](/home/patrick/work/review-gemini-council/round2/blind/C/compact-dark.png)

```
Item 1  Useful                        8/10  — Full-bleed 1440×612 stage, 1-click [🔊 System audio] pill, Smart-Lane cover packing (keeping disjoint covers on one 24 px lane), and inline [Upload to Litterbox instead] keep all actions reachable without covering a single pixel of the video stage.
Item 2  Understandable                7/10  — Inline Edit Trail chips and inline Band 2 inspector make edit state visible without popovers, but selecting a Blur cover on a full 1440×900 window (edit-light.png) causes the top-left tool buttons (Cut, Redact, Blur) to suddenly lose their text labels and collapse to icon-only buttons.
Item 3  As little design as possible  6/10  — Still stacks 6 full-width horizontal chrome bands and prints redundant onboarding/reassurance text in three places at once on initial open (open-dark.png: Band 1 "No edits yet — Upload sends the full 0:32.0 clip", Band 2 hotkey hint, and Band 5 "No covers yet — press X to redact or B to blur").
Item 4  Unobtrusive                   7/10  — Never covers the video frame with popovers (export-dark.png), but Skim S and Snap N remain loud bordered boxes (open-dark.png), and Band 1 + Band 2 form a dense two-row wall of 18+ controls above the stage (edit-light.png).
Item 5  Honest                        7/10  — Displays the reversible-blur warning pill inline in Band 2 (edit-light.png), but silently drops the 1-click [Switch to Redact] button that proposal.md §5 State 4 promised because Band 2 ran out of horizontal room, and prints the reassurance tic "No edits yet — Upload sends the full 0:32.0 clip" (violating voice.md Rule 4).
Item 6  Aesthetic and thorough        6/10  — Uniform m:ss.s timestamps in the Edit Trail fix nightly's "0:" truncation, and Smart-Lane cover packing is clean; however, in export-dark.png the playhead triangle cap collides with the "0:04" ruler text, in edit-dark.png and edit-light.png the playhead line pierces selected cover bars, in edit-light.png tool buttons jump from labeled to icon-only at 1440×900, and Band 6 in export-dark.png is packed to within 12 px of overflow.
Item 7  Long-lasting                  8/10  — Utilitarian dark/light tokens and flat horizontal strips, though the dual dense top toolbars feel like a ribbon-heavy enterprise app.
Item 8  Stewardship over choice       8/10  — Direct 1-click [🔊 System audio] and [🔒] toggles plus inline [Upload to Litterbox instead] respect user agency without modal detours.
Item 9  Purpose over art              7/10  — Reclaiming Band 2's empty horizontal space for the contextual inspector is logical, but cramming every edit property + full-sentence blur warning onto the same row as the tool buttons causes horizontal layout shifts and dropped recovery buttons.
Item 10 Realism and communication     7/10  — Buildable in Qt 6 Widgets, but the single-row horizontal budgets in Band 2 (edit-light.png) and Band 6 (export-dark.png) cannot survive PUTGD_TEXT_SCALE=1.5 or compact 1100×700 widths with long warning text, and it uses custom top window chrome (visual-language.md:441-443).
Item 11 Feedback and recovery         6/10  — Inline limit warning with [Upload to Litterbox instead] works well, but unframed "Discard…" sits only 12 px to the left of [Save a copy…] in the bottom-right action cluster across all 6 PNGs (a severe misclick hazard), and edit-light.png omits the 1-click [Switch to Redact] button from the blur warning pill.
Item 12 Calm and posture              7/10  — Locked vertical stage height (612 px) prevents vertical jumps, but three simultaneous onboarding text strings on open and horizontal tool-label collapsing when selecting a Blur cover create visual restlessness.
Overall 7/10

Findings (grouped by item, most severe first):
- [high] item 5 — C/edit-light.png (Band 2 blur warning pill, x≈740..1110, y≈48..84) vs C/proposal.md:185 — Proposal §5 State 4 claims Band 2 renders "⚠ Blurred text can sometimes be recovered. Use Redact for secrets. (warningSurface / warning pill with 1-click [Switch to Redact])", yet in C/edit-light.png the [Switch to Redact] action button is completely missing from the warning pill because cramming 18 controls onto Band 2 left no horizontal space for it — Move the Contextual Inspector to its own dedicated bar between the stage and filmstrip (or move the reversible-blur warning banner into the top header center slot) so the warning pill always has room for its mandatory 1-click [Switch to Redact] / [Use Redact] action button.
- [high] item 6 — C/edit-light.png (Band 2 left tool cluster, x≈10..150, y≈48..84) & C/export-dark.png (Band 6 footer) vs C/proposal.md:116-135 — In C/edit-light.png (at full 1440×900 desktop width!), selecting Blur 2 causes the top-left [Cut], [Redact], and [Blur] buttons to suddenly lose their text labels and collapse into 30 px icon-only buttons so the Blur inspector can squeeze onto Band 2, shifting Undo/Redo and the inspector horizontally by ~120 px on selection change; simultaneously, Band 6 in C/export-dark.png crams 10 controls plus a 500 px inline limit banner onto one row with only ~12 px of slack at 1440 px, guaranteeing horizontal overflow or clipping at 1100×700 compact width or 150% text scale — Never change tool button label visibility based on which edit is selected; separate the tool strip from the contextual inspector row so tool widths remain invariant across all states, and allow the compact/150% inspector or limit warning to use a dedicated 2-row reflow or anchored popover.
- [medium] item 11 — all 6 PNGs (C/open-dark.png through C/compact-dark.png, Band 6 footer right cluster) — The destructive "Discard…" action sits as bare text immediately beside [Save a copy…] (only ~12 px separation in the bottom-right action cluster), creating a high risk of accidentally discarding the recording when reaching for Save a copy… — Isolate "Discard…" on the far bottom-left of the footer (as in Candidates A and D), separated by the full window width from Save a copy… and Upload.
- [medium] item 3 — C/open-dark.png, C/open-light.png (Band 1, Band 2, and Band 5) vs voice.md:30-32 — On initial open, the screen displays three simultaneous onboarding/reassurance strings: (1) Band 1 prints "No edits yet — Upload sends the full 0:32.0 clip" (directly violating voice.md Rule 4: "No reassurance tics. Leave out 'Nothing is uploaded', 'Your edits are kept'... when the open window or the label already shows it"), (2) Band 2 prints "Drag filmstrip to select time · [I] [O] trim · [X] redact · [B] blur · [Ctrl+Z] undo", and (3) Band 5 repeats "No covers yet — press X to redact or B to blur" — Remove the Band 1 reassurance tic and the Band 5 "No covers yet — press X to redact or B to blur" string entirely; keep at most one concise gesture hint in the idle inspector slot and let the empty kept-span ribbon speak for itself.
- [medium] item 6 — C/export-dark.png (ruler at 0:04.2), C/edit-dark.png (0:10.4), C/edit-light.png (0:24.4) — In C/export-dark.png, the triangular playhead cap sits directly over the "0:04" ruler timestamp label, obscuring the digits; in C/edit-dark.png and C/edit-light.png, the vertical playhead line cuts straight through the selected "| Redaction 1 |" and "| Blur 2 |" cover bars — In FilmstripTimeline::paintEvent, place ruler timestamp text in the upper 13 px of rulerRect() and draw the playhead cap below y=13 px (or paint an opaque surface pill behind the active playhead time), and terminate the playhead vertical stroke at stripRect().bottom() so it never crosses the cover lane.
- [low] item 4 — all 6 PNGs (C/open-dark.png through C/compact-dark.png, Band 4 right side) vs C/proposal.md:151 — Proposal §4 claims it replaced the oversized bordered Skim/Snap buttons with "Calm 26 px flat toggle pills", yet all 6 PNGs still render [Skim S] and [Snap N] as heavy 32 px raised bordered rectangles with embedded keycap badges that visually compete with primary buttons — Render Skim and Snap as subtle borderless/quiet indicator chips (moving the S and N shortcut hints into their tooltips per voice.md:55).
```

---

### Candidate D — "The Stage-First Precision Workbench"

- **Artifacts inspected:** [D/proposal.md](/home/patrick/work/review-gemini-council/round2/blind/D/proposal.md), [D/open-dark.png](/home/patrick/work/review-gemini-council/round2/blind/D/open-dark.png), [D/edit-dark.png](/home/patrick/work/review-gemini-council/round2/blind/D/edit-dark.png), [D/export-dark.png](/home/patrick/work/review-gemini-council/round2/blind/D/export-dark.png), [D/open-light.png](/home/patrick/work/review-gemini-council/round2/blind/D/open-light.png), [D/edit-light.png](/home/patrick/work/review-gemini-council/round2/blind/D/edit-light.png), [D/compact-dark.png](/home/patrick/work/review-gemini-council/round2/blind/D/compact-dark.png)

```
Item 1  Useful                        8/10  — Floating on-canvas Cover HUD Bar (edit-dark.png) puts Redact|Blur, Strength, edge jumps, and Remove right next to the cover box, and the two compact bottom popovers (export-dark.png) separate format/audio from destination limits cleanly.
Item 2  Understandable                8/10  — Plain-English output · source timecode labels, two-tier ruler that never obscures numbers, and clear Output vs Delivery bottom capsules; held back because the floating Cover HUD omits Set to playhead, forcing the user to open the 288 px Edits drawer to set an edge to the playhead without dragging.
Item 3  As little design as possible  6/10  — Eliminates the "No covers yet" box when unedited, but when the Edits drawer is open (edit-light.png), it renders the floating Cover HUD Bar on the canvas at the exact same time as the Blur 2 inspector in the drawer—duplicating Redact|Blur, 16 px strength, 0:22.1, and 0:24.9 twice within 250 px—and still prints a 6-hotkey whisper bar below the unedited filmstrip (open-dark.png).
Item 4  Unobtrusive                   6/10  — Two direct intrusions on the video frame: (1) adding covers expands the timeline deck from 124 px to 166 px, physically shrinking and shifting the video frame from Fit · 60% (open-dark.png) down to Fit · 56% (edit-dark.png), and (2) the floating Cover HUD Bar sits directly over live video pixels immediately beneath the selected cover box.
Item 5  Honest                        7/10  — Honest Not uploaded badge, clear Over Catbox limit popover with [Try H.265] and [Upload to Litterbox instead] (export-dark.png), and visible blur warning when the Edits drawer is open (edit-light.png); however, the floating on-canvas Cover HUD Bar carries no reversible-blur warning, and none of the 6 PNGs verify the claimed header-center blur warning when the drawer is closed.
Item 6  Aesthetic and thorough        7/10  — Clean two-tier ruler (playhead cap below 0:00 label), uniform m:ss.s timestamps, and a non-clipping 1100×700 compact drawer (compact-dark.png); held back by staggering non-overlapping covers (Redaction 1 at 0:08.2–0:12.6 and Blur 2 at 0:22.1–0:24.9) onto two separate vertical lanes (wasting 24 px of stage height) and letting the playhead needle pierce selected cover bars (edit-dark.png, edit-light.png).
Item 7  Long-lasting                  8/10  — Calm matte dark/light tokens and restrained geometry.
Item 8  Stewardship over choice       8/10  — Splitting Export format & audio (bottom-left) from Delivery & Limit (bottom-right) (export-dark.png) groups choices logically and surfaces [Try H.265] alongside [Upload to Litterbox instead], though toggling audio still requires 2 clicks inside the left popover.
Item 9  Purpose over art              7/10  — Anchoring the Cover HUD Bar to the selected mask reduces eye travel, but re-introducing the 288 px right-hand Edits drawer with stacked full-width "Set to playhead" buttons (edit-light.png) falls back to nightly's vertical form-wall layout and duplicates the floating HUD.
Item 10 Realism and communication     7/10  — Buildable in Qt 6 Widgets with child QFrame overlays, but growing the timeline widget height dynamically from 124 px to 166 px (+14 px on zoom) when covers or zoom change violates put.gd's canvas-stability gate (visual-language.md:691-692, 711), and it uses custom top window chrome (visual-language.md:441-443).
Item 11 Feedback and recovery         8/10  — Excellent bottom-right Over Catbox limit recovery popover offering both [Try H.265] and [Upload to Litterbox instead] (export-dark.png), far-left isolated Discard…, and #1786 skim/arrow fixes; deducted for the 42 px vertical canvas jump when adding covers.
Item 12 Calm and posture              7/10  — Calm initial open, but the vertical stage resize (Fit · 60% → Fit · 56%) upon adding covers and the simultaneous floating HUD + open right sidebar (edit-light.png) break spatial stillness.
Overall 7/10

Findings (grouped by item, most severe first):
- [high] item 4 — D/open-dark.png (stage height 676 px, Fit · 60%) vs D/edit-dark.png (stage height 634 px, Fit · 56%) & D/proposal.md:57-59 — Because Horizon Timeline Deck dynamically grows its widget height from 124 px (0 covers) to 166 px (2 cover lanes) and +14 px when zoomed, adding a cover after dragging on the canvas physically pushes the bottom of the video stage upward by 42 px (or 56 px when zoomed) and refits the video frame from 60% down to 56% under the user's pointer, violating visual-language.md:691-692 & 711 ("changing tools or selection does not refit the canvas under the pointer"; "canvas-stability" gate) — Lock Horizon Timeline Deck at a constant height (or dynamically split filmstrip height vs. cover-lane height inside a fixed timeline widget height as Candidate B does) so adding, deleting, or zooming covers never resizes FrameView.
- [high] item 3 — D/edit-light.png (simultaneous on-canvas Cover HUD Bar at x≈445..760, y≈260 AND open 288 px Edits drawer at x≈1152..1440) vs D/proposal.md:103, 117-121 — Proposal §4.2 claims the Floating Cover HUD Bar appears "(when Drawer closed)", yet D/edit-light.png renders BOTH the floating Cover HUD Bar ("Blur 2 | Redact Blur | - 16 px + | 0:22.1 → – 0:24.9 → | 🗑") AND the open Edits drawer's Blur 2 inspector ("Shows from → 0:22.1 [Set to playhead]", "Until → 0:24.9 [Set to playhead]", "Cover [Redact | Blur]", "Strength [16 - + px]") simultaneously, duplicating every Blur control twice within 250 px; meanwhile, when the Edits drawer is closed (the default editing state), the floating Cover HUD Bar itself has no reversible-blur warning and no [Set to playhead] button, and none of the 6 PNGs verify the claimed header-center blur warning — Hide CoverHudOverlay whenever the Edits drawer is open (or replace both with a single fixed Workbench bar below the stage), and ensure the reversible-blur warning pill with [Switch to Redact] is always rendered in the Header Center Slot whenever a Blur cover is selected with the drawer closed.
- [medium] item 6 — D/edit-dark.png, D/edit-light.png, D/compact-dark.png (Covers track lanes) — Redaction 1 (0:08.2–0:12.6) and Blur 2 (0:22.1–0:24.9) are separated by 9.5 seconds and do not overlap in time, yet Candidate D forces them onto two separate stacked vertical rows (Lane 1 and Lane 2), wasting 24 px of vertical screen height on mostly empty space; additionally, the vertical playhead line in edit-dark.png and edit-light.png cuts straight through the selected cover bar into the lane below — Assign non-overlapping covers to Lane 0 using interval packing (splitting into 2 lanes only when two covers' time spans actually overlap), and clip the vertical playhead stroke at stripRect().bottom().
- [medium] item 4 — D/edit-dark.png, D/edit-light.png (CoverHudOverlay anchored 6 px below selected cover box) — The 315×36 px floating Cover HUD Bar obscures the live video pixels immediately beneath the selected mask ("✓ part 1/4 uploaded..."), blocking the exact neighboring text the user needs to inspect when dragging the bottom resize handle of the redaction box — If retaining a floating HUD, fade it to 0% opacity during any handle drag/hover, or move cover properties into a dedicated fixed bar outside the video frame (as in Candidates A and B).
- [low] item 3 — D/open-dark.png, D/open-light.png (18 px keycap whisper bar below filmstrip) — The unedited timeline renders a 6-item hotkey row ("Drag filmstrip to select range  [I][O] Trim ends  [C] Cut  [X] Redact  [B] Blur  [Ctrl]+[Z] Undo") that repeats the shortcuts already shown on the top header's Cut, Redact, Blur, and Undo buttons — Remove the duplicate C / X / B / Ctrl+Z keycap pills from the bottom whisper bar.
```

---

## 3. Synthesis & Key Trade-offs

### 3.1 Which Spatial Architecture Wins and Why

**Candidate A's 5-band architecture (`Studio Header` → `Full-Width Cinema Stage` → `Split-Duty Workbench Bar` → `Panoramic Timeline Deck` → `Unified Delivery Footer`) with a flat top-right `Edits · N ▾` ledger popover is the winning spatial architecture**, with **Candidate B's adaptive internal timeline geometry and clean playhead clipping** as the essential structural merge.

Why Candidate A wins over B, C, and D:
1. **Optimal Fitts's-Law Placement of the Contextual Workbench (`y = 660`, directly between Stage and Filmstrip):**
   - Video editing in `ReviewWindow` couples **2D spatial masks** on the video canvas with **1D temporal spans** on the filmstrip. Placing the contextual inspector in the **Workbench Bar directly between the video frame and the filmstrip** (shared by Candidates A and B) puts `Cut`, `Play across`, `Restore`, `Redact | Blur`, `Strength`, and `From` / `Until` controls within `40 px` of both surfaces.
   - By contrast, **Candidate C** places the contextual inspector in Band 2 *above* the video stage (`600 px` away from the timeline) and crams it onto the same horizontal row as the tool buttons—causing the tool buttons (`Cut`, `Redact`, `Blur`) to suddenly drop their text labels and collapse to icon-only on a full `1440×900` window when `Blur 2` is selected ([C/edit-light.png](/home/patrick/work/review-gemini-council/round2/blind/C/edit-light.png)), and forcing `[Switch to Redact]` to be dropped altogether.
   - **Candidate D** splits contextual controls between an on-canvas floating `Cover HUD Bar` (which obscures live video pixels right under the redaction box and lacks `Set to playhead`) and a slide-out `288 px` right-hand `Edits` drawer (which re-introduces `origin/nightly`'s vertical form wall and duplicates the floating HUD's controls twice on screen in [D/edit-light.png](/home/patrick/work/review-gemini-council/round2/blind/D/edit-light.png)).
2. **True Zero-Jump Canvas Stability Across All States:**
   - Candidate A locks the video stage at `1440×616 px` (`1100×380 px` compact) across initial open, range selection, cover placement, reversible-blur warning, edit selection, and destination-limit warnings.
   - By contrast, **Candidate D** grows its timeline widget height by `+42 px` (`124 px → 166 px`) when covers are added and `+14 px` when zoomed, physically shrinking and shifting the video frame from `Fit · 60%` ([D/open-dark.png](/home/patrick/work/review-gemini-council/round2/blind/D/open-dark.png)) down to `Fit · 56%` ([D/edit-dark.png](/home/patrick/work/review-gemini-council/round2/blind/D/edit-dark.png)) right after the user draws a cover—violating `visual-language.md`'s canvas-stability gate.
3. **Category-Correct Removal of `Cut` from the 2D Canvas Toolbar:**
   - Candidate A is the *only* design that removes the permanently disabled `Cut` button from the top 2D canvas toolbar (`Select | Redact | Blur`), recognizing that you cannot draw a `Cut` on a 2D picture and surfacing `Cut` on the temporal Workbench when a timeline range is selected.
4. **Bottom Delivery Footer Beats Top-Header Shipping (Why A Beats B on Delivery):**
   - **Candidate B** moves Format, Audio, Destination, Encrypt, Save, Upload, and `Discard…` into the Top Header. While that looks minimal when closed, opening B's `416×590 px` Delivery Popover ([B/export-dark.png](/home/patrick/work/review-gemini-council/round2/blind/B/export-dark.png)) drops a massive modal sheet straight down over **55% of the center of the video stage**, puts destructive `Discard…` in the top-left window-drag bar, hides the active codec (`H.264` vs `H.265`), and requires 2 clicks to toggle system audio.
   - **Candidate A** keeps the delivery pipeline in a dedicated bottom footer (`Discard…` safely isolated on the far bottom-left; `[MP4 · H.264 ▾] → [🔊 System audio] → [Save a copy…] │ [Destination · Sharing ▾] → [🔒 Encrypt] → [↑ Upload]` on the right), giving 1-click access to audio mute/include and encryption while conforming to `visual-language.md:441-443` (which places Recording Review's `Not uploaded` state and session output actions in the footer).
5. **Flat `Edits · N ▾` Ledger Popover + Deterministic 2-Row Compact Workbench:**
   - At `1100×700` ([A/compact-dark.png](/home/patrick/work/review-gemini-council/round2/blind/A/compact-dark.png)), keeping the `Edits · 4 ▾` popover strictly as a flat chronological list while giving the active edit's inspector a deterministic full-width second row (`Row 3B`) on the Workbench completely eliminates `origin/nightly`'s nested scrollbars and sliced rows without shoving the video off-center.

---

### 3.2 Specific Ideas from Candidates B, C, and D to Merge into Candidate A

To turn Candidate A (`9/10`) into an unambiguous `10/10` production implementation in Qt 6 Widgets, merge these six concrete mechanisms from B, C, D, and `visual-language.md`:

1. **From Candidate B — Dynamic Filmstrip-vs-Cover-Lane Height Split Inside a Locked Timeline Deck (`B/open-dark.png` vs `B/edit-dark.png`):**
   - Eliminate Candidate A's permanent `38 px` empty `"Covers track"` trench when 0 covers exist ([A/open-dark.png](/home/patrick/work/review-gemini-council/round2/blind/A/open-dark.png)). Keep `FilmstripTimeline`'s total widget height locked at `148 px`, let the filmstrip thumbnails expand to `104 px` tall when `edit_.masks.isEmpty()`, and carve the `32 px` Cover Lane out of the filmstrip height *inside* the same `148 px` deck once ≥1 cover is added (zero stage shift, zero empty trench).
2. **From Candidate B — Playhead Termination at `stripRect().bottom()` (`B/edit-dark.png`):**
   - Clip the vertical playhead line at the bottom edge of the filmstrip (`stripRect().bottom()`) so it never slices through `Redaction 1` or `Blur 2` in the Covers lane (fixing the playhead-on-label collision in A, C, and D).
3. **From Candidates B & C — Explicit `[Set]` Labels on Joined Timestamp Controls + 1-Click `[− | Fit | +]` Timeline Zoom Stepper:**
   - Replace Candidate A's ambiguous icon-only `[↦]` / `[↤]` set-to-playhead buttons with explicit `[Set]` text segments inside the joined controls (`From [⇥ | 0:08.2 | Set]`, `Until [0:12.6 | ⇤ | Set]`), and replace A's 2-click `[🔍 Fit ▾]` timeline zoom dropdown with B/C/D's 1-click `[− | Fit | +]` stepper.
4. **From Candidate C — Smart-Lane Interval Packing (`C/edit-dark.png`) & Inline Footer Over-Limit Action (`C/export-dark.png`):**
   - Pack non-overlapping covers onto a single `24–28 px` Cover Lane and split into `2 × 14 px` sub-lanes *only* when two covers actually overlap in time.
   - Surface the primary over-limit recovery button (`[Upload to Litterbox instead]`) directly beside the `⚠ ~416 MB > Catbox 200 MB` warning pill in the footer (or keep the popover compact and anchored above the footer without overlapping `FilmstripTimeline`), so the user never has the timeline's right `TrimEnd` bracket blocked while resolving a file-size cap.
5. **From Candidate D — Two-Tier Ruler (`D/edit-dark.png`), Compact Split Popovers with `[Try H.265]` (`D/export-dark.png`), and Plain-English `output · source` Timecode Labels:**
   - Place ruler timestamp text (`0:00`, `0:04`, …) in the top `13 px` and the playhead cap at `y = 14..22 px` so the playhead triangle never obscures ruler numbers.
   - Split the bottom popovers into two compact cards (**Format & Codec** above `[MP4 · H.264 ▾]` and **Destination & Limit** above `[Destination ▾]`, each `≤ 300 px` tall so neither overlaps the timeline or center stage) and include D's 1-click **`[Try H.265]`** button alongside **`[Upload to Litterbox instead]`**.
6. **From `visual-language.md:441-443` — Native Desktop Title Bar + Footer `Not uploaded` Status:**
   - Keep the native desktop title bar for `ReviewWindow` and place the `[• Not uploaded]` status chip in the left footer beside the clip telemetry (`visual-language.md:441-443`).

---

### 3.3 The 6 Sharpest Design Disagreements (Arguments for Each Side)

#### Disagreement 1: Where Should Contextual Edit Properties Live?
- **Middle Workbench Bar Between Stage & Filmstrip (Candidates A & B):**
  - *Argument for:* Bridges 2D canvas masks and 1D timeline bars at the exact midpoint (`40 px` from each), gives the inspector `700–1068 px` of horizontal room without touching tool buttons, never covers a pixel of video, and never steals horizontal stage width.
  - *Argument against:* Adds a `40 px` (`76 px` compact) horizontal bar between the stage well and the timeline ruler.
- **Top Tool Ribbon Above the Video Stage (Candidate C):**
  - *Argument for:* Reuses the empty horizontal void to the right of `Select / Cut / Redact / Blur / Undo / Redo`, avoiding a separate bar between stage and timeline.
  - *Argument against:* Forces 640 px vertical pointer/eye travel from the timeline to the top of the window; sharing one row with the tool buttons causes horizontal crowding that collapses tool labels (`Cut`, `Redact`, `Blur`) to icon-only on a `1440×900` window (`C/edit-light.png`) and drops the `[Switch to Redact]` action button.
- **Floating On-Canvas HUD + On-Demand 288 px Right Sidebar Drawer (Candidate D):**
  - *Argument for:* Zero eye travel when clicking a cover on the video canvas; familiar vertical form layout inside the drawer for multi-edit management.
  - *Argument against:* The floating HUD directly covers live video pixels beneath the selected redaction box (`D/edit-dark.png`), cannot fit `Set to playhead` or the reversible-blur warning without ballooning over the video, and opening the drawer duplicates every control twice on screen (`D/edit-light.png`) while stealing `288 px` of horizontal width.
- **Verdict:** **Middle Workbench Bar (A/B)** wins decisively on Fitts's law, zero video occlusion, and horizontal stability.

#### Disagreement 2: Where Should Delivery Controls (`Format`, `Audio`, `Destination`, `Encrypt`, `Save`, `Upload`, `Discard`) Live?
- **Dedicated Bottom Delivery Footer (Candidates A, C, D):**
  - *Argument for:* Follows top-to-bottom reading and workflow order (*Inspect Stage → Edit Timeline → Ship in Footer*); keeps `Discard…` safely isolated at the far bottom-left corner; gives room for a direct 1-click `[🔊 System audio]` toggle pill; obeys `visual-language.md:441-443` (desktop title bar on top, `Not uploaded` in the footer).
  - *Argument against:* Spends `52 px` of vertical height at the bottom of the window.
- **Unified Top Command Header (Candidate B):**
  - *Argument for:* Eliminates the bottom footer bar (`52 px` reclaimed for stage/mats and filmstrip) and groups window exit (`Discard…`) and completion (`Upload`) at the top edge.
  - *Argument against:* Top-anchoring the Delivery Capsule causes its `416×590 px` popover to hang straight down over **55% of the center of the video stage** (`B/export-dark.png`); bundles Format + Audio + Destination into a single 2-click button; places destructive `Discard…` in the top title bar drag zone; violates `visual-language.md:441-443`.
- **Verdict:** **Bottom Delivery Footer (A/C/D)** wins, paired with **D's compact bottom-anchored popovers** that stay below the video center and clear of the timeline trim handles.

#### Disagreement 3: How Should Multi-Edit History (`Edits`) Be Exposed?
- **On-Demand Flat Anchored Popover (`Edits · N ▾`, Candidates A & B):**
  - *Argument for:* Zero screen space consumed during the 80% unedited/single-trim fast path; lists edits in clean source order with full `0:08.2–0:12.6` timestamps and zero nested inspector scrollbars (`A/compact-dark.png`).
  - *Argument against:* Requires 1 click (or `Alt+←/→`) to see the full list of edits at once.
- **Always-Visible Horizontal Chip Trail in the Top Header (Candidate C):**
  - *Argument for:* Every edit (`Trim`, `Redaction 1`, `Cut`, `Blur 2`) is visible and 1-click selectable at a glance without opening any popover (`C/edit-dark.png`).
  - *Argument against:* Consumes a dedicated `38 px` top bar and still overflows into an `[Edits (4) ▾]` dropdown once >3–4 edits exist or at compact `1100×700` width (`C/compact-dark.png`).
- **Slide-Out 288 px Right Sidebar Drawer (Candidate D):**
  - *Argument for:* Stays open alongside the canvas for users auditing many edits sequentially.
  - *Argument against:* Re-creates `origin/nightly`'s `280 px` right sidebar (`20%` of window width) and duplicates the on-canvas floating HUD (`D/edit-light.png`).
- **Verdict:** **Flat Anchored Popover (`Edits · N ▾`, Candidate A)** with `Alt+←/→` keyboard cycling and timeline hover-linking provides the cleanest balance of calm default posture and instant scalability to 64 cuts + 64 covers.

#### Disagreement 4: How Should Empty Cover Lanes & Timeline Height Behave?
- **Locked Timeline Deck Height with Dynamic Internal Filmstrip-to-Lane Split (Candidate B):**
  - *Argument for:* When 0 covers exist (`B/open-dark.png`), 0 pixels are wasted on an empty `"Covers track"` trench—the filmstrip gets the full `94 px` height. When a cover is added (`B/edit-dark.png`), the filmstrip yields `30 px` to the Cover Lane *inside* the locked timeline deck height, so the video stage never shifts by 1 pixel.
  - *Argument against:* The filmstrip thumbnail aspect crop adjusts from `94 px` tall to `64 px` tall when the first cover is created.
- **Locked Timeline Deck Height with Permanent Covers Track Floor (Candidates A & C):**
  - *Argument for:* Neither the video stage nor the filmstrip thumbnail height ever changes when covers are added.
  - *Argument against:* Permanently leaves a `30–38 px` empty horizontal trench under the filmstrip on every unedited recording (`A/open-dark.png`, `C/open-dark.png`).
- **Variable Timeline Deck Height That Resizes the Video Stage (Candidate D):**
  - *Argument for:* Keeps filmstrip height fixed at `54 px` and collapses cover lanes to `0 px` when empty.
  - *Argument against:* Adding a cover grows the timeline widget by `+42 px` and **physically shifts and shrinks the video stage (`Fit · 60% → Fit · 56%`)** right under the user's pointer (`D/open-dark.png` vs `D/edit-dark.png`), violating the canvas-stability regression gate.
- **Verdict:** **Candidate B's locked timeline deck with internal filmstrip-to-lane split** combined with **Candidate C's Smart-Lane interval packing** (1 lane for disjoint covers, 2 sub-lanes only on temporal overlap) eliminates both the empty trench and the stage resize jump.

#### Disagreement 5: Should `Cut` Sit in the 2D Canvas Header Alongside `Redact` and `Blur`?
- **Omit `Cut` from the 2D Canvas Header; Surface `Cut` on the Temporal Workbench (Candidate A):**
  - *Argument for:* `Redact` and `Blur` are 2D spatial tools drawn on the video frame; `Cut` is a 1D temporal operation on a timeline range. Keeping `Cut` in the 2D canvas toolbar leaves a permanently disabled greyed-out button on screen in every non-range state (`C/open-dark.png`, `D/open-dark.png`).
  - *Argument against:* Users looking for all editing verbs in one place before selecting a time range might look at the top toolbar first (though Candidate A's idle Workbench prompt and `C` shortcut address this, or clicking `Cut` can arm a 1-drag filmstrip cut mode as B proposes).
- **Keep `Select | Cut | Redact | Blur` Together as a 4-Tool Strip (Candidates B, C, D):**
  - *Argument for:* Groups all four editing verbs (`V`, `C`, `X`, `B`) in one contiguous cluster.
  - *Argument against:* In C and D, `Cut` sits permanently disabled in all 6 rendered PNGs; in B, `Cut` is enabled as a modal "Cut Range" cursor tool that only works on the 1D filmstrip while `Redact` and `Blur` only work on the 2D video frame.
- **Verdict:** **Candidate A's separation** (2D spatial tools `Select | Redact | Blur` in the canvas header; 1D temporal `Cut` in the Workbench above the filmstrip) is more honest and eliminates a permanently disabled button.

#### Disagreement 6: How Should Audio Inclusion Be Controlled?
- **Direct 1-Click `[🔊 System audio]` Toggle Pill in the Footer (Candidates A & C):**
  - *Argument for:* Whether a screen recording includes system audio or microphone sound is a primary privacy and communication decision (`visual-language.md:701-702`). A direct 1-click pill makes the current audio state (`System audio`, `Audio & mic`, `Audio muted`, or locked `No sound` for GIF/WebP) unmistakable at a glance and togglable in 1 click.
  - *Argument against:* Takes `~125 px` of horizontal footer width.
- **Bundled Inside a 2-Click Format/Delivery Popover (Candidates B & D):**
  - *Argument for:* Condenses Format, Codec, Audio, and Size into one wider capsule (`MP4 · H.264 · System audio · ~64 MB ▾`).
  - *Argument against:* Forces the user to open a popover, locate an internal checkbox/switch, and close the popover just to mute audio before uploading.
- **Verdict:** **Direct 1-Click `[🔊 System audio]` Toggle Pill (Candidates A & C)** wins on privacy stewardship (Item 8) and immediate recognition (Item 2).
