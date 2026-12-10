# Comparative UI/UX Review: Recording Review Window (`ReviewWindow`) — Design U vs. Design V

Reviewed against [design-manifesto.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md), [visual-language.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md), [voice.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/voice.md), and the screen-recording contract in [recording.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording.md) and [overlay-and-review.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording/overlay-and-review.md).

All visual claims were verified across all 10 rendered PNGs (`1440×900` and `1100×700`, dark and light schemes) and pixel-compared against [U/spec.md](file:///home/patrick/work/review-gemini-council/opt-r3/blind-ab/U/spec.md) and [V/spec.md](file:///home/patrick/work/review-gemini-council/opt-r3/blind-ab/V/spec.md).

---

## 1. Side-by-Side 12-Item + Overall Score Table

Rating scale per `design-manifesto.md`: `10` = nothing worth changing, `8` = good with minor problems, `6` = works with noticeable problems, `4 or lower` = gets in the user's way. `Overall` is holistic, not an average.

| Item | Design U | Design V | 1-Line Comparative Rationale |
| --- | :---: | :---: | --- |
| **1. Useful** (Rams 2) | **9/10** | **8/10** | Both reclaim the full-width `well` (`1022×576` frame) and eliminate the idle sidebar, but U avoids V's redundant `[Clear]` during placement and `187 px` video obstruction in `export-dark.png`, losing 1 point only for splitting format/codec out of `DestinationPopover`. |
| **2. Understandable** (Rams 4) | **8/10** | **6/10** | U keeps `Silent preview` consistent, uses single-exit placement (`Applies to…` + Band 1 `[Cancel]`), and aligns `0:00` with Trim In and playhead; V creates ambiguity with competing `[Cancel]`/`[Clear]` buttons (`placing-dark.png`), button-like `[I][O][C][X]` keycaps, `Silent preview`/`Preview silent` wording drift, and a `12 px` `0:00` ruler/playhead offset. |
| **3. As little design as possible** (Rams 10) | **9/10** | **7/10** | U removes the idle continuity rail, idle keycap borders, redundant leading cover icon before `[Redact\|Blur]`, and the footer camera icon below `1200 px` so `Project archive · Shared link` stays whole; V keeps all four pieces of redundant chrome. |
| **4. Unobtrusive** (Rams 5) | **8/10** | **6/10** | U's `238 px` `Upload to` popover covers only `26 px` of the video frame bottom (`y=606..632`, `export-dark.png`, leaving terminal text clear) vs. V's `395 px` `Output & destination` popover burying `187 px` (`y=445..632`) of the video and half the terminal pane. |
| **5. Honest** (Rams 6) | **8/10** | **5/10** | U's `Fit · 54%` / `Fit · 34%` accurately match `1080p60` (`576/1080 = 53.3%`, `358/1080 = 33.1%`), whereas V reports `Fit · 83%` / `50%` on a clip its own `export-dark.png` calls `1080p60` and claims `114 px` unedited filmstrip height while rendering `108 px`; U loses points for its false `"zero video overlap"` spec claim (`26 px` actual overlap) and stale `DeliveryPopover` naming. |
| **6. Aesthetic and thorough** (Rams 3 & 8) | **8/10** | **6/10** | U maintains balanced `22 px`/`31 px` Band 3 divider margins (`blur-light.png`), unelided `Project archive · Shared link` (`compact-dark.png`), and uniform spaced en-dashes (`0:02.6 – 0:29.4`); V squeezes Band 3's left divider to `1 px` (`blur-light.png`), truncates `Project arch…` (`compact-dark.png`), and mixes en-dash spacing. |
| **7. Long-lasting** (Rams 7) | **9/10** | **8/10** | Both use the timeless warm-charcoal / warm-white Fusion language (`#191919`/`#202020`, `#FFFFFF`/`#F5F5F2`, `#E8B66D`/`#8F5B20`, `1 px` hairlines); V is slightly busier where bordered `[I][O][C][X]` keycaps appear in `open-dark.png` and `limit-compact-dark.png`. |
| **8. Stewardship over choice** (Pragmatic 3) | **8/10** | **7/10** | U preserves clean one-click recovery (`[Use Redact]`, `[Upload to Litterbox instead]`) and safe single-exit placement; splitting `FormatPopover` and `DestinationPopover` requires a second popover to inspect `H.265`/`WebM` when `H.265` also exceeds the limit, while V's dual triggers for one big popover and Band 1 `Encrypt` hijacking add friction. |
| **9. Purpose over art** (Pragmatic 4) | **8/10** | **7/10** | U proportions chrome around each job (`114 px` filmstrip when unedited yielding cleanly to `76 px` + `26 px` cover lane) without shifting the stage; V lets a `395 px` combined delivery sheet dominate the video frame and crowds Band 3 with duplicate icons. |
| **10. Realism and communication** (Pragmatic 2 & 1) | **7/10** | **6/10** | Both are realistic Qt 6 Widgets architectures, but U's `spec.md` has residual `DeliveryPopover` / `"unified output popover"` drift, an unverified `"zero video overlap"` claim, and missing renders of `FormatPopover` and `[Encrypt ⓘ]` callout; V's spec has deeper factual mismatches (`84%`/`83%` vs `1080p60`, `114 px` vs `108 px`, plain text vs `[I][O]` keycaps, and Band 3 `99:59.9` single-row overflow risk). |
| **11. Feedback and recovery** (Nielsen 1, 5, 9; Raskin) | **8/10** | **6/10** | U anchors unavailable `[Encrypt ⓘ]` feedback locally above the button (`spec.md` line 110) and keeps `[Cancel]` as the sole placement exit, while V routes `[Encrypt ⓘ]` errors into Band 1 (colliding with limit warnings) and leaves `[Clear]` active during placement; both share an understated `3 px` bottom track in `exporting-dark.png` and unverified runtime interaction. |
| **12. Calm and posture** (Calm Tech; Cooper) | **9/10** | **6/10** | U holds sovereign desktop calm across all 10 screens with minimal (`26 px`) video intrusion during destination selection and smart `[Select]`-collapse overflow handling (`spec.md` line 54); V's `395 px` popover intrusion (`187 px` over video), `[I][O][C][X]` keycaps, and `Encrypt` Band 1 eye jump break peripheral quiet. |
| **Overall (Holistic)** | **8/10** | **6/10** | **Design U is clearly stronger:** it executes the unified 5-band workbench cleanly across both widths and themes without V's stage-blocking popover, footer truncation, `1 px` divider squeeze, calibration/readout errors, or competing placement controls. |

---

## 2. Head-to-Head Verdict

**Design U is stronger overall (`8/10` vs. `6/10`)** and is ready for implementation once its `spec.md` inconsistencies, `26 px` `DestinationPopover` stage overlap, and over-limit codec-visibility gap are resolved.

Although Design U and Design V share the same 5-band layout foundation (`StudioToolBar`, `FrameView`, `WorkbenchBar`, `FilmstripTimeline`, `DeliveryFooter`) and identical `1022×576` (`1440×900`) / `634×358` (`1100×700`) stage geometry, **eight concrete differences** observed in the rendered PNGs and specs cleanly separate them:

1. **Popover footprint and stage occlusion (`export-dark.png`):**
   - **Design U** opens a focused `368×238 px` (`y=606..844`) `Upload to` popover that extends only `40 px` into Band 2 (`26 px` over the bottom border of the `1022×576` video frame, leaving every line of `kitty — ctest` output unobstructed).
   - **Design V** opens a `384×395 px` (`y=445..840`) `Output & destination` popover from *both* footer dropdowns, climbing `201 px` into Band 2 and obscuring **`187 px` of the video frame** (half of the terminal output pane).

2. **Compact footer fit without elision (`compact-dark.png` & `limit-compact-dark.png`):**
   - **Design U** condenses the format trigger below `1200 px` to icon-free `[MP4 ▾]` (`56 px` wide vs. V's `80 px` `[🎬 MP4 ▾]`), saving `24 px` so **`[Project archive · Shared link ▾]` (`192 px`) fits completely unelided** at `1100×700`.
   - **Design V** keeps the camera glyph (`80 px`), forcing the destination button to truncate to **`[Project arch... · Shared link ▾]`** (`189 px`).

3. **Band 3 inspector breathing room (`blur-light.png` & `edit-dark.png`):**
   - **Design U** drops the redundant leading cover glyph beside `[Redact | Blur]`, leaving **`22 px` left / `31 px` right** clear margin inside the Band 3 cluster dividers (`x=517` to `x=1183`) in `U/blur-light.png`.
   - **Design V** keeps the leading glyph before `Redaction 1` and `Blur 2`, squeezing `V/blur-light.png` down to **`1 px` on the left (`x=518` against `x=516`) and `8 px` on the right (`x=1174` before `x=1183`)**—leaving virtually no room for `99:59.9` clocks or `Blur 10+` without overflowing or dropping to 2 rows at `1440×900`.

4. **Placement mode single-exit clarity (`placing-dark.png`):**
   - **Design U** shows quiet non-interactive context (`Applies to 0:08.2 – 0:12.6 (4.4 s)`) in Band 3 so Band 1's `[Cancel]` is the sole exit.
   - **Design V** keeps `Selected time  0:08.2 – 0:12.6 · 4.4 s  [Clear]` live in Band 3 underneath Band 1's `[Cancel]`, putting two competing dismiss buttons on screen during modal placement and risking span-desync with `overlay-and-review.md` (`"a placement keeps its time span"`).

5. **Ruler/playhead alignment and unedited filmstrip height (`open-dark.png`, `open-light.png`):**
   - **Design U** places `11 px` outer trim gutters outside `[0, durationUs]` so `0:00` (`x=28`), Trim In's inner edge (`x=25`), and the `0:00.0` playhead (`x=27..28`) align on the same vertical axis, and hides the `3 px` continuity rail when unedited (`114 px` filmstrip inner height, `103 px` compact).
   - **Design V** leaves `0:00` at the outer filmstrip edge (`x=16`), creating a **`12 px` offset** from the `0:00.0` playhead (`x=28..29`), and draws a `3 px` grey continuity bar across unedited clips (`108 px` rendered inner height despite V's spec claiming `114 px`).

6. **Viewer scale truthfulness (`open-dark.png`..`compact-dark.png`):**
   - **Design U** reports `Fit · 54%` (`1440×900`) and `Fit · 34%` (`1100×700`), accurately matching the rendered `1022×576` / `634×358` scale of the `1080p60` clip declared in `export-dark.png`.
   - **Design V** reports `Fit · 83%` (`1440×900`, `84%` in `V/spec.md` line 56) and `Fit · 50%` (`1100×700`) on the exact same pixel frame sizes while still claiming `1080p60` in `V/export-dark.png` (an untrue readout even for `720p`, where `576/720 = 80%`).

7. **Typography & wording consistency (`open-dark.png`, `edit-dark.png`, `compact-dark.png`):**
   - **Design U** uses plain muted text (`I O trim · C cut · X redact`) in idle Band 3, keeps **`Silent preview`** uniform across unedited and edited states, and uses spaced en-dashes (`0:02.6 – 0:29.4`) across Band 1, Band 3, and `Edits in recording`.
   - **Design V** renders bordered `[I] [O] [C] [X]` keycaps contradicting `V/spec.md` line 76, flips `Silent preview` to `Preview silent` when edited (`V/edit-dark.png`), and uses unspaced en-dashes (`0:02.6–0:29.4`) in `Edits in recording` vs. spaced dashes in Band 1/3.

8. **Unavailable `[Encrypt ⓘ]` feedback routing & Band 1 overflow resilience (`spec.md` §3.1, §3.5):**
   - **Design U** anchors a local `268×64 px` `QFrame` callout above `[Encrypt ⓘ]` (zero eye jump, zero collision with Band 1 limit warnings) and collapses `[Select]` to `32×32` (`+46 px`) before ever falling back to a stage-shrinking top sub-bar.
   - **Design V** routes `[Encrypt ⓘ]` explanations into Band 1 (colliding with active over-limit alerts) and jumps straight to a top sub-bar on Band 1 overflow.

---

## 3. Concrete Remaining Findings

### Design U Findings

- **[high] Item 8 / Item 2 — `U/export-dark.png` (`DestinationPopover`, bottom-right) & `U/spec.md` §3.5:** Splitting `FormatPopover` (`[MP4 · H.264 ▾]`) and `DestinationPopover` (`[⚠ Catbox · Shared link ▾]`) hides format/codec alternatives (`H.265 ~265 MB`, `WebM`) when a user clicks the amber over-limit destination button to resolve an upload limit. Under `recording.md` (`"the warning says to trim the clip or use a smaller (or another) format"`), if `H.265` also exceeds `200 MB` (as in `export-dark.png`), `[Try H.265]` is omitted and the user sees no format/codec cue inside `DestinationPopover`.
  - **Qt 6 Widgets fix:** Keep `DestinationPopover` compact (`≤196 px` tall for 3 rows), include the active format/codec in its header (`3:14.0 · 1080p60 · MP4 H.264 · ~416 MB`), and add a quiet secondary `[Change format…]` button in the pinned over-limit advisory (beside `[↑ Upload to Litterbox instead]`) that swaps to `FormatPopover` in-place when clicked.

- **[medium] Item 5 / Item 4 / Item 10 — `U/export-dark.png` (`y=606..646`) vs. `U/spec.md` lines 21 & 112:** `U/spec.md` claims `DestinationPopover` is `"~226 px tall — zero video overlap!"` and `"sits strictly below the video stage & Band 3"`. In `U/export-dark.png`, the rendered popover is `368×238 px` (`x=960..1328, y=606..844`), extending `40 px` above Band 3 (`y=647`) into Band 2 and overlapping `26 px` of the video frame (`y=57..632`).
  - **Qt 6 Widgets fix:** Tighten `DestinationPopover` row padding (`4 px` vertical instead of `6–8 px`), header height (`28 px`), and section spacing in `DeliveryPopover::updateLayout()` so 3 destination rows + 1-line limit advisory fit in `≤196 px` (`Band 3 + Band 4 = 201 px`), genuinely achieving `0 px` Band 2 intrusion at `1440×900` (falling back to `QScrollArea` above `196 px`), and update `U/spec.md` to state the exact `196 px` cap.

- **[medium] Item 10 / Item 2 — `U/spec.md` lines 50, 118, 134, 136 & missing renders:** `U/spec.md` retains stale single-popover names (`DeliveryPopover` on lines 50 & 134, `"unified output popover"` on line 136) after introducing `FormatPopover` and `DestinationPopover`. In addition, neither `FormatPopover` nor the `268×64 px` `[Encrypt ⓘ]` local `QFrame` callout nor `armBlur` dual-band mode (`Band 1` blur warning + `Band 3` `Draw the blur… [Cancel]`) appears in the 10 PNGs.
  - **Qt 6 Widgets fix:** Reconcile `U/spec.md` class/action naming (`FormatPopover`, `DestinationPopover`, `deliveryPopover` action mapping) and add `putgd-ui-catalog` render targets covering `FormatPopover`, `[Encrypt ⓘ]` callout open, and `armBlur` dual-band state before implementation sign-off.

- **[medium] Item 11 / Item 5 / Item 6 — `U/exporting-dark.png` (Band 5 `ExportProgressBar`, `x=1081..1358, y=858..891` & Band 3 `y=647..691`):**
  1. `ExportProgressBar` renders progress as a `3 px` amber line along the bottom edge (`y=883..885`) of a dark button box (`Saving MP4 copy... 64%`), which reads more like an accent underline than a clear `64%` progress track (`visual-language.md` also reserves amber for focus/edit affordances).
  2. Band 3's surface color in `U/exporting-dark.png` dims from `#202020` `(32,32,32)` to `(28,28,28)` (`y=647..691`) while Band 5 remains `(32,32,32)`, creating a visible seam at `y=849`; disabled Band 1 text (`Cut` at `107,107,104` on `25,25,25`, `3.29:1`) also dims noticeably.
  - **Qt 6 Widgets fix:** Paint `ExportProgressBar` with `Ui::paintRoundedBox` using a full-height left-to-right `pal.selected` / `pal.accent` low-alpha progress fill (or a centered `4 px` track cleanly inset below the label without hugging the border), keep `Saving MP4 copy… 64%` with true Unicode ellipsis `…`, and disable child controls via widget `setEnabled(false)` using `Theme` `textDisabled`/`border` tokens rather than dimming Band 3's `surface` background palette.

- **[medium] Item 6 / Item 3 — `U/limit-compact-dark.png` Band 3 Row 2 (`y=468..505`) & `U/spec.md` lines 54, 18–22, 91–93:**
  1. At `1100×700` when idle (`limit-compact-dark.png`), `WorkbenchBar`'s invariant 2-row height reserves a `38 px` Row 2 holding one centered `~312 px` hint string across `1100 px` (an intentional trade-off to guarantee `0 px` stage shift when edits are selected).
  2. Minor spec-vs-PNG measurement drift in `U/spec.md`: Band 2 measures `603 px` (`385 px` compact) vs. spec `604`/`386`; Band 3 measures `45 px` vs. `44`; Band 4 unedited filmstrip inner height is `103 px` compact vs. spec `100`, and 1-cover-lane inner height is `76 px` (`65 px` compact) vs. spec `82`/`68`.
  - **Qt 6 Widgets fix:** Update `U/spec.md` table heights to match the actual `1 px`-hairline border-box metrics (`603`/`45`/`157`/`51` at `1440×900`; `76 px` / `65 px` filmstrip inner heights with 1 cover lane).

- **[low] Item 2 / Item 11 — `U/compact-dark.png` (`Edits in recording` popover, `x=782..1086, y=50..246`):** Trailing per-row action buttons (`↺` / `🗑`) are invisible on idle rows (`Trim`, `Redaction 1`, `Blur 2`) until selected or hovered (`150 ms`), reducing initial discoverability of row deletion/reset; the right-aligned header hint `Alt+← / →` lacks a descriptive label (`Cycle: Alt+← / →`), and covers wholly excluded by a trim/cut have no specified `"Excluded"` badge in the row.
  - **Qt 6 Widgets fix:** Keep the reserved `28×28 px` trailing slot, optionally render a subtle `textMuted` icon hint on focused/active lists or keep hover/selection behavior per `overlay-and-review.md` while adding accessible text + `Cycle: Alt+← / →` header tooltip and an `"Excluded"` muted tag for fully out-of-range covers.

- **[medium — unconfirmed runtime risk] Item 6 / Item 11 (`150%` text, keyboard focus, wheel safety, X11/Wayland fit):** Static PNGs cannot verify `Qt::TabFocus` rings and Tab traversal order, `Esc` releasing `FrameView::arrowsClaimed_`, `Ui::wheelSafe<T>()` over Band 3/Band 5 controls, `150%` text reflow in Band 1 (top sub-bar fallback) and Band 5 (2-row footer reflow), or native desktop title-bar height fit at `1100×700` on GNOME/Plasma/Cinnamon (`visual-language.md` lines 716–720).
  - **Qt 6 Widgets fix:** Add `putgd-ui-catalog` renders and `ctest` GUI assertions at `PUTGD_TEXT_SCALE=1.5`, keyboard focus-ring captures, and `1100×700` decorated compositor checks on X11 and Wayland.

---

### Design V Findings

- **[high] Item 4 / Item 12 — `V/export-dark.png` (`Output & destination` popover, `x=936..1320, y=445..840`):** The monolithic `384×395 px` popover climbs `201 px` into Band 2 and covers **`187 px` of the `1022×576` video frame**, burying half of the `kitty — ctest` terminal output while adjusting format or destination. Opening the exact same popover from two distinct footer controls (`[MP4 · H.264 ▾]` and `[⚠ Catbox · Shared link ▾]`) also creates duplicate trigger paths.
  - **Qt 6 Widgets fix:** Split `Output & destination` into `FormatPopover` (`≤172 px` tall, anchored above `[MP4 · H.264 ▾]`) and a compact `DestinationPopover` (`≤196 px` tall, anchored above the destination trigger, with format summary + `[Change format…]` link in the over-limit advisory) as Design U does.

- **[high] Item 6 / Item 10 — `V/blur-light.png` (Band 3 `WorkbenchBar`, `x=516..1183, y=647..691`):** Including a redundant leading Blur glyph beside `Blur 2` and `[Redact | Blur]` squeezes the center inspector against the cluster dividers down to **`1 px` on the left (`x=518` against divider `x=516`) and `8 px` on the right (`x=1174` before divider `x=1183`)**. With a 2-digit-minute worst-case clock (`99:59.9 / 99:59.9 · source 99:59.9`, ~`24 px` wider) and `Blur 99` (~`8 px` wider), `WorkbenchBar::resizeEvent` will overflow or force a 2-row drop even at `1440×900` (`V/spec.md` line 69).
  - **Qt 6 Widgets fix:** Remove the redundant leading cover icon in `WorkbenchBar`'s `Redaction` / `Blur` inspector pages (leaving `≥22 px` margins as in Design U) and keep `"Silent preview"` rather than switching wording.

- **[high] Item 2 / Item 11 — `V/placing-dark.png` (Band 3 `y=647..691` vs. Band 1 `y=0..43`):** During armed Redact placement (`Draw the redaction · 0:08.2 – 0:12.6 [Cancel]` in Band 1), Band 3 keeps `Selected time  0:08.2 – 0:12.6 · 4.4 s  [Clear]` active—putting two competing dismiss actions on screen simultaneously and risking a contract violation if clicking `[Clear]` clears the span mid-placement (`overlay-and-review.md` line 541).
  - **Qt 6 Widgets fix:** Replace Band 3's interactive `[Clear]` row with a quiet non-interactive span note (`Applies to 0:08.2 – 0:12.6 (4.4 s)`) while placement mode is armed, keeping Band 1 `[Cancel]` as the single unambiguous exit.

- **[high] Item 5 — `V/open-dark.png`..`V/compact-dark.png` (Band 1 `[Fit · 83% | 100%]` & `[Fit · 50% | 100%]` vs. `V/export-dark.png` & `V/spec.md` line 56):** Band 1 displays `Fit · 83%` (`V/spec.md` line 56 says `Fit · 84%`) at `1440×900` (`1022×576` frame) and `Fit · 50%` at `1100×700` (`634×358` frame), yet `V/export-dark.png` states the clip is **`1080p60`** (where true scale is `576/1080 = 53.3%` → `54%`, and `358/1080 = 33.1%` → `34%`; even at `720p`, `576/720 = 80%`, not `83%`/`84%`).
  - **Qt 6 Widgets fix:** Compute the `Fit · N%` label directly from `qRound(100.0 * frameDisplayWidth / sourceVideoWidth)` (reporting `Fit · 54%` and `Fit · 34%` for `1080p` clips) and align `spec.md` with the computed value.

- **[medium] Item 6 / Item 3 — `V/compact-dark.png` & `V/limit-compact-dark.png` (Band 5 footer, `x=366..986, y=649..699`):** Retaining the camera glyph in `[🎬 MP4 ▾]` (`80 px` wide) below `1200 px` leaves insufficient width for the destination profile name in `V/compact-dark.png`, forcing **`[Project arch... · Shared link ▾]`** to elide.
  - **Qt 6 Widgets fix:** Drop the icon in the format button below `1200 px` (`[MP4 ▾]`, `56 px` wide, saving `24 px`) so `[Project archive · Shared link ▾]` fits without elision at `1100×700`.

- **[medium] Item 6 / Item 2 — `V/open-dark.png`..`V/limit-compact-dark.png` (Band 4 ruler & continuity rail, `x=16..45, y=692..848`):**
  1. `0:00` on the ruler sits at `x=16..40` on the outer filmstrip border (`12 px` left of the `0:00.0` playhead at `x=28..29`), colliding visually with the outer edge of Trim In (`x=17..26`) despite `V/spec.md` line 88 stating the playhead aligns flush with Trim In's inner edge (`stripLeft + 11 px`).
  2. Drawing a `3 px` grey continuity rail on unedited clips (`V/open-dark.png`, `y=722..724`) shrinks unedited filmstrip inner height to `108 px` (`97 px` compact), contradicting `V/spec.md` lines 20 & 91 (`114 px` / `100 px`).
  - **Qt 6 Widgets fix:** Inset the `[0, durationUs]` time axis inside `11 px` outer trim gutters (`[stripLeft + 11, stripRight - 11]`) so `0:00`, Trim In's inner edge, and the `0:00.0` playhead share one X coordinate, and hide the continuity rail when `!hasTrimOrCuts()`.

- **[medium] Item 3 / Item 5 — `V/open-dark.png`, `V/open-light.png`, `V/export-dark.png`, `V/limit-compact-dark.png` (Band 3 idle keycaps & `spec.md` line 76):** Rendered PNGs draw bordered keycap boxes `[I] [O] trim [C] cut [X] redact` that look like clickable buttons and contradict `V/spec.md` line 76 (`"Drag filmstrip to select · I O trim · C cut · X redact"`).
  - **Qt 6 Widgets fix:** Render the idle Band 3 guidance as plain `textMuted` prose without keycap borders.

- **[medium] Item 11 / Item 12 — `V/spec.md` lines 54 & 110 (unrendered spec behaviors):**
  1. Clicking `[Encrypt ⓘ]` when unavailable routes the refusal reason into Band 1 (`spec.md` line 110), causing an `~600–850 px` vertical eye jump and overwriting/colliding with an active Band 1 limit warning (`May be about 416 MB…`).
  2. Band 1 overflow (`spec.md` line 54) skips collapsing `[Select]` (`32×32`, `+46 px`) and drops straight to a top sub-bar above Band 2, shrinking the video stage on `1100×700` when `Edits · N ▾` and a limit warning coincide.
  - **Qt 6 Widgets fix:** Anchor a local `QFrame` callout (`268×64 px`) directly above `[Encrypt ⓘ]` (and add a concise inline note in `DestinationPopover`), and collapse `[Select]` to icon-only in `StudioToolBar::resizeEvent` before resorting to a top sub-bar.

- **[low] Item 2 / Item 6 — `V/edit-dark.png`, `V/edit-light.png`, `V/blur-light.png`, `V/compact-dark.png`:** Arbitrary label flip from `Silent preview` (unedited) to `Preview silent` (edited) saves zero horizontal space (`14` vs. `14` chars) and breaks scan consistency; `V/compact-dark.png` uses unspaced en-dashes (`0:02.6–0:29.4`) in `Edits in recording` while Band 1 and Band 3 use spaced en-dashes (`0:08.2 – 0:12.6`); and `V/exporting-dark.png` shares the `3 px` bottom `ExportProgressBar` track and Band 3 surface-dimming seam noted for Design U.
  - **Qt 6 Widgets fix:** Keep `"Silent preview"` in all states, standardize on spaced en-dashes (`m:ss.s – m:ss.s`), and apply the `ExportProgressBar` and disabled-palette fixes above.

- **[medium — unconfirmed runtime risk] Item 6 / Item 11 (`150%` text, keyboard focus, wheel safety, X11/Wayland fit):** Same runtime/accessibility verification gap as Design U (`PUTGD_TEXT_SCALE=1.5`, Tab order, `Esc` focus return, `Ui::wheelSafe<T>()`, and decorated desktop fit on X11/Wayland).
  - **Qt 6 Widgets fix:** Add `putgd-ui-catalog` renders and `ctest` checks at `150%` text, keyboard focus captures, and native decorated window runs before acceptance.
