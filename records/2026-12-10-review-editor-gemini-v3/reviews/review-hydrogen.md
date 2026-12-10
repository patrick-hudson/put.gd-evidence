# Comparative UI/UX Review: Recording Review Window — Design P vs Design Q

**Standards reviewed against:**
- [design-manifesto.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md) (Rams' 10 principles, Pragmatic Design Manifesto, interaction sources, 12-item review list)
- [visual-language.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md) (tokens, `Ui::ActivityStrip`, `Ui::paintRoundedBox`, `Ui::wheelSafe`, Recording section)
- [voice.md](file:///home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/voice.md) (plain English, exact facts, punctuation, non-reassurance)

**Scale (`design-manifesto.md`):** `10` = nothing worth changing · `8` = good with minor problems · `6` = works with noticeable problems · `4 or lower` = gets in the user's way. Overall is holistic, not an average.

---

## 1. Side-by-Side 12-Item + Overall Score Table

| # | Review Item | Design P | Design Q | Crisp 1-Line Rationale |
| --- | --- | --- | --- | --- |
| 1 | **Useful** (Rams 2) | **9/10** | **8/10** | P keeps the 604 px stage and proportional `16:9` filmstrip tiles crisp and scannable; Q squashes unedited thumbnails (`~0.86:1`), hides Catbox's 64 MB Encrypt cap, and strips `[Select]`'s label at `1440 px`. |
| 2 | **Understandable** (Rams 4) | **8/10** | **6/10** | P groups audio/format beside `Save a copy…`, isolates `Encrypt` after a divider, labels `Select` wide, and uses `Here`; Q breaks causal order, dyes `System audio` warning-amber, hides `Select`'s label, and uses ambiguous `Set`. |
| 3 | **As little design as possible** (Rams 10) | **9/10** | **8/10** | Both eliminate the 280 px keycap sidebar, double header, and empty cover trough; P avoids Q's redundant 14-slice tile density and false amber accents across footer pills. |
| 4 | **Unobtrusive** (Rams 5) | **9/10** | **7/10** | P keeps Band 5 neutral so the video frame and real warnings lead; Q's persistent amber `System audio` button pulls attention downward and its `#FFFFFF` unselected cover bars flatten against the `#FFFFFF` light lane. |
| 5 | **Honest** (Rams 6) | **8/10** | **5/10** | P avoids fake percentages and unedited `"kept"` labels (with minor `P/spec.md` vs PNG drifts); Q falsely prints `"3:14.0 kept"` on an unedited clip, spec-claims an impossible determinate `Ui::ActivityStrip`, and suppresses blur warning during `armBlur`. |
| 6 | **Aesthetic and thorough** (Rams 3 & 8) | **8/10** | **6/10** | Both deliver strong AA contrast (`5.6–9.3:1`), dual-contrast cover rings, and dark-scrim cuts; P uses `#ECEBE6` light cover fills and `16:9` tiles while missing Band 3 dividers and sharing light-mode trim washout + `1100 px` Band 1 tight fit. |
| 7 | **Long-lasting** (Rams 7) | **9/10** | **8/10** | Warm charcoal/off-white surfaces and IconArt outline glyphs age cleanly in both designs; Q's over-ambered `System audio` toggle adds avoidable visual noise. |
| 8 | **Stewardship over choice** (Pragmatic 3) | **9/10** | **7/10** | P unifies format/destination cleanly, hides inapplicable `[Try H.265]` when `265 > 200 MB`, shows `Encrypt up to 64 MB`, and preserves the blur warning during `armBlur`; Q hides the 64 MB cap and `armBlur` warning. |
| 9 | **Purpose over art** (Pragmatic 4) | **9/10** | **7/10** | P aligns footer pipeline order (`Audio` + `Capsule` → `Save a copy…` │ `Encrypt` → `Upload`) and filmstrip aspect with real task flow; Q lets symmetric pill styling and fixed-count filmstrip slicing override usability. |
| 10 | **Realism and communication** (Pragmatic 2 & 1) | **8/10** | **6/10** | P maps realistically to Qt 6 Widgets despite 5 small spec-vs-PNG discrepancies (Band 3 dividers, `Set` vs `Here`, `#F5F5F2`, `423 px` height, export disable scope); Q spec-claims `"full-width inline Ui::ActivityStrip"` with `"64%"` that `ActivityStrip.h` cannot render. |
| 11 | **Feedback and recovery** (Nielsen 1, 5, 9; Raskin) | **8/10** | **7/10** | Both provide crisp placement prompts, clickable `[Encrypt ⓘ]` refusal clues, and `[Upload to Litterbox instead]`; Q's `64%` export bar is informative but breaks `armBlur` warning priority and `Encrypt` boundary clarity, and both share compact Band 1 collision risk. |
| 12 | **Calm and posture** (Calm Tech; Cooper) | **9/10** | **7/10** | P achieves genuine Calm Technology on a sovereign screening window by keeping `System audio` neutral and reserving amber solely for active edits, `Encrypt`, and warnings; Q keeps `System audio` permanently lit in warning amber. |
| **—** | **Overall** | **8/10** | **6/10** | **Design P** is clearly stronger and close to implementation-ready after fixing compact Band 1 overflow, Band 3 dividers, light-mode trim scrim, and spec mismatches; **Design Q** has user-facing hierarchy, semantic, and spec-truth flaws. |

*(Unconfirmed interaction risks across both static sets: live `150%` text scaling (`PUTGD_TEXT_SCALE=1.5`), keyboard Tab/focus rings, 400 ms decode/skim latency, 2-lane overlapping covers + `+N` chip + `8 px` zoom overview bar, and `armBlur` rendering are not shown in the 10 static PNGs and remain interaction/coverage risks.)*

---

## 2. Head-to-Head Verdict: Design P Wins Clearly (`8/10` vs `6/10`)

**Design P is materially stronger than Design Q** across every major usability, visual-hierarchy, and honesty axis. Both share the same core 5-band full-width architecture (`44 px` Studio Tool Bar, locked `604 px`/`386 px` Cinema Stage, zero-shift `WorkbenchBar`, locked `156 px`/`142 px` `FilmstripTimeline`, `52 px` Delivery Footer) and clean `Edits in recording` popover (`304×199 px`), so **the verdict is driven by six concrete differences verified in the rendered PNGs and specs**:

1. **Truthful Footer Causal Ordering & Divider (`Band 5`, `open-dark.png`–`compact-dark.png`):**
   - **Design P** orders the right footer as `[System audio]` → `[MP4 · H.264 | Project archive · Shared link ▾]` → `[Save a copy…]` │ `[Encrypt]` → `[Upload]`. Audio and Format/Codec govern local `Save a copy…`, and the `1 px` vertical divider clearly separates upload-only `[Encrypt]` and `[Upload]`.
   - **Design Q** orders it as `[System audio]` → `[Save a copy…]` → `[Encrypt]` → `[MP4 · H.264 | Project archive · Shared link ▾]` → `[Upload]` with **no divider**, placing `Save a copy…` before the format selector that controls it and seating `Encrypt` right beside `Save a copy…`, falsely implying local saves can be encrypted.

2. **Restrained Color Semantics on `[System audio]` (`Band 5`, 9 non-exporting PNGs):**
   - **Design P** styles active `[System audio]` in calm neutral `selected` (`#333230` dark / `#ECEBE6` light) + `borderStrong` (`#737373` / `#8E8E87`), reserving `warningSurface` + `accent` amber strictly for `Encrypt`, limit warnings, and edit affordances.
   - **Design Q** wraps `[System audio]` in `warningSurface` (`#332C22` / `#EEE5D8`) + amber border (`#E8B66D` / `#8F5B20`) on every open and edit screen—making an ordinary active toggle look like a warning or security lock and competing with `Catbox`'s actual over-limit alert in `Q/limit-compact-dark.png`.

3. **Undistorted `16:9` Filmstrip Tiles vs Squashed Strips (`Band 4`, `open-dark.png`, `edit-dark.png`, `limit-compact-dark.png`):**
   - **Design P** sizes filmstrip tiles proportionally to `16:9` (`~201×114 px`, 7 tiles unedited in `P/open-dark.png`; `~141×82 px`, 10 tiles with 1 lane in `P/edit-dark.png`), keeping code and terminal landmarks readable.
   - **Design Q** squeezes the 16:9 capture into `14` narrow portrait-like tiles (`~98×114 px`, `~0.86:1` aspect ratio in `Q/open-dark.png`), distorting recorded content across every thumbnail.

4. **Truthful Popover Header & Proactive 64 MB Encrypt Context (`export-dark.png`):**
   - **Design P** headers read `3:14.0 · 1080p60 · ~416 MB` (omitting `"kept"` on unedited clips, surfacing resolution/fps relevant to GIF/WebP `1280 px` caps) and Catbox's row reads `Up to 200 MB · Encrypt up to 64 MB`, immediately explaining why `[Encrypt ⓘ]` is unavailable below.
   - **Design Q** headers falsely read `"3:14.0 kept"` on an unedited `3:14.0 / 3:14.0` recording (contradicting Q's own footer), omits the 64 MB Encrypt cap from the Catbox row, and disagrees with `Q/spec.md:118` (`"This clip may be about 416 MB..."` vs PNG `"May be about 416 MB..."`).

5. **Label Clarity on `[Select]` and Boundary Controls (`Band 1` & `Band 3`):**
   - **Design P** keeps `"Select"` labeled at `≥1280 px` (`P/open-dark.png`) instead of forcing an unnecessary icon-only mystery button at `1440 px`, and uses `[⇤ | 0:08.2 | Here]` (`P/edit-dark.png`) so users don't mistake `0:08.2` for an editable text field being submitted.
   - **Design Q** makes `[Select]` icon-only even with `~620 px` of empty space at `1440 px`, and labels the boundary button `Set`, which reads like "apply `0:08.2`" without hovering.

6. **Spec-to-Widget Realism on Export Progress & `armBlur` (`exporting-dark.png`, `spec.md`):**
   - **Design P** uses an indeterminate gliding pulse (`P/exporting-dark.png`) consistent with `putgd::Ui::ActivityStrip`'s API (`src/ui/ActivityStrip.h`) and keeps the reversible-blur warning visible in Band 1 while placing a blur (`P/spec.md:48`).
   - **Design Q** specifies `"full-width inline Ui::ActivityStrip ('Exporting MP4… 64%')"` (`Q/spec.md:103`) while rendering a `~280 px` right-aligned determinate progress bar (`Q/exporting-dark.png`)—contradicting both its PNG width and `Ui::ActivityStrip`, which supports neither percentages nor determinate fills—and suppresses the blur warning during `armBlur` (`Q/spec.md:48–49`).

---

## 3. Concrete Remaining Findings for Design P

1. **`[high]` Compact Band 1 horizontal collision between warning pills and `[Edits · N ▾]` (`P/limit-compact-dark.png`, `P/compact-dark.png`, `P/spec.md:47,54`)**
   - **Problem:** At `1100 px` (`P/limit-compact-dark.png`, `N=0`), the left tool cluster ends at `x=341`, the Catbox warning pill (`⚠ May be about 416 MB (Catbox limit: 200 MB). [Upload to Litterbox]`) spans `428 px` (`x=439..866`), and `[Fit · 50% | 100%]` sits at `x=953..1085`. When edits exist (`P/compact-dark.png`), `[Fit · 50% | 100%] [Edits 4 ▾]` expands to `x=832..1085`, leaving only `475 px` between left and right clusters at `1100 px`—and just `~427 px` at the `1060 px` minimum window width (`P/spec.md` / `visual-language.md`), meaning a `428 px` Catbox pill or `635 px` Blur warning (`P/blur-light.png`) already collides or wraps into the fallback sub-bar at `1.0×` text (not merely at `"extreme 150% narrow widths"`), causing vertical stage shift when toggling edits or selecting a Blur.
   - **Qt 6 Widgets Fix:** Shorten the warning pill copy inside `StudioToolBar` at `< 1280 px` (e.g., `~416 MB exceeds 200 MB limit` + `[Use Litterbox]`, and `Blur may be reversible` + `[Use Redact]`), OR reserve a fixed compact minimum or tighten `[Fit · 50% | 100%]` / `Undo`/`Redo` margins so `leftCluster + warningPill + rightClusterWithEdits ≤ 1036 px` at `1.0×`, and verify `PUTGD_TEXT_SCALE=1.5` sub-bar activation in `QWidget::resizeEvent` before accepting layout.

2. **`[medium]` Spec-promised Band 3 `1 px` vertical cluster dividers are unrendered, leaving only `8 px` before `Blur 2` at `1440 px` (`P/blur-light.png`, `P/edit-dark.png`, `P/spec.md:19,69`)**
   - **Problem:** `P/spec.md` lines 19 and 69 specify `"separated by quiet 1 px cluster dividers"`, yet pixel inspection confirms zero vertical dividers in Band 3 across all PNGs. In `P/blur-light.png` (`1440 px`), `🔇 Silent` ends at `x=510` and `Blur 2` starts at `x=518` (`8 px` gap), while `[🗑]` ends at `x=1177` and `[• Skim]` starts at `x=1196` (`19 px` gap)—visually crowding transport, inspector, and timeline chips together with only `~27 px` total slack before 2-row wrap triggers (e.g., on two-digit minute clocks `10:13.0`).
   - **Qt 6 Widgets Fix:** Add real `1 px` `Theme::border` vertical separators (`QFrame::VLine` or painted `1 px` lines inside `WorkbenchBar::paintEvent` with `10 px` left/right padding) and ensure `worstCaseEditedLeftHint` uses `"88:88.8 / 88:88.8 output · source 88:88.8"` so `1440 px` stays deterministic for long clips.

3. **`[medium]` Light-mode Trim excluded regions still show chalky washout, contradicting Cut dark-scrim craft (`P/edit-light.png`, `P/blur-light.png`, `P/spec.md:95`)**
   - **Problem:** While hatched Cuts in `P/edit-light.png` use a clean translucent dark scrim (`rgb(18,20,23)`), the trimmed-off ends (`0:00–0:02.6` and `0:29.4–0:32.0`) use a pale chalky white/gray wash over dark video thumbnails, looking washed out and inconsistent with Cut exclusion right beside it.
   - **Qt 6 Widgets Fix:** In `FilmstripTimeline::paintEvent`, paint trimmed-out thumbnail regions in both Dark and Light themes with the same translucent dark scrim (`QColor(20, 20, 20, 158)` without diagonal stripes) so all excluded footage reads uniformly and thumbnails stay legible.

4. **`[medium]` Unverified `150%` text (`PUTGD_TEXT_SCALE=1.5`) fit for `672 px` `Cut` / `659 px` `Blur` Row 2 inspectors at `1060–1100 px` (`P/compact-dark.png`, `P/blur-light.png`, `P/spec.md:19,21,54`)**
   - **Problem:** At `1.0×` text, the `Cut` inspector in `P/compact-dark.png` already spans `672 px` (`x=215..886`) and `Blur 2` in `P/blur-light.png` spans `659 px` (`x=518..1177`). At `1.5×` text, that scales to `~990–1008 px`—leaving virtually zero margin inside a `1060 px` minimum window (`1036 px` inner width), risking clipping or forcing an extra Row 3 without any `150%` text PNG proof.
   - **Qt 6 Widgets Fix:** Measure `WorkbenchBar` Row 2 width at `PUTGD_TEXT_SCALE=1.5` in `putgd-ui-catalog`; allow Row 2 to split cleanly into a two-line wrap (label/actions on line 1, `Starts`/`Ends` boundary controls on line 2) only when `row2Width > width() - 24`, or compact `[⇤ | 0:13.0 | Here]` padding under `Ui::scaled()`.

5. **`[medium]` `P/exporting-dark.png` vs `P/spec.md:103` mismatch on disabled playback/zoom controls and omitted `Ui::ActivityStrip` orbit (`P/exporting-dark.png`, `P/spec.md:21,103`, `src/ui/ActivityStrip.h`)**
   - **Problem:** `P/spec.md:103` states `"Discard… and editing controls disable without hiding the preview"`, yet `P/exporting-dark.png` dims **every** control in Band 1, Band 3, and Band 4—including non-mutating `[Fit · 83% | 100%]`, `[▶]` Play, frame steppers, and `Skim`/`Snap` (which actually aligns with `overlay-and-review.md:885-886`, making the spec wording misleading). Additionally, the `Exporting MP4…` strip (`x=1080..1359`, `280 px`) omits `Ui::ActivityStrip`'s gold orbit glyph (`src/ui/ActivityStrip.cpp`) and leaves a `~760 px` empty void in Band 5.
   - **Qt 6 Widgets Fix:** Update `P/spec.md:103` to state explicitly that playback/timeline controls also disable during export (per `overlay-and-review.md:886`), and either instantiate real `Ui::ActivityStrip` (with its orbit icon and expanding width up to `scaled(360)`) inside `DeliveryFooter` or document the compact inline progress bar as a dedicated footer widget.

6. **`[low]` Minor internal `P/spec.md` vs PNG inconsistencies (`P/spec.md:34,98,110` vs `P/edit-dark.png`, `P/blur-light.png`, `P/export-dark.png`)**
   - **Problem:** (a) `P/spec.md:34` still references `[⇤ | 0:08.2 | Set]` while line 78 and all PNGs render `Here`; (b) `P/spec.md:98` says unselected light cover bars sit `"on #F5F5F2"` whereas Band 4 renders on `#FFFFFF` (`Theme::light.bg`); (c) `P/spec.md:110` caps `DeliveryPopover` at `max-height 410 px` whereas `P/export-dark.png` renders `423 px` tall (`y=417..839`).
   - **Qt 6 Widgets Fix:** Reconcile `P/spec.md` lines 34, 98, and 110 with rendered geometry, and clamp `DeliveryPopover::setMaximumHeight(qMin(Ui::scaled(424), window()->height() - footer->height() - toolbar->height() - 16))` so it never hits Band 1 on short/scaled windows.

7. **`[low]` Static visual clarity tweaks: `Discard…` button affordance, `Here` terseness, and missing multi-state captures (`P/open-dark.png`, `P/edit-dark.png`, `P/spec.md:48,93`)**
   - **Problem:** `Discard…` at bottom-left looks like muted plain text at rest (`x=23..78`); `Here` without hover may briefly make new users wonder "here = playhead?"; and key states (`armBlur`, `2+` overlapping cover lanes + `+N` chip + `8 px` overview track, `100%` pan, `Saved copy` receipt) have no rendered PNGs.
   - **Qt 6 Widgets Fix:** Give `Discard…` a subtle quiet button hover/focus frame (`Ui::paintRoundedBox` on hover/focus) and clear `16 px` spacing before the `|` separator; set `Here`'s accessible name to `"Set start/end to current playhead"`; add `armBlur`, `2-lane-zoom`, and `150%-text` states to `putgd-ui-catalog`.

---

## 4. Concrete Remaining Findings for Design Q

1. **`[high]` Broken causal ordering and missing divider around `[Save a copy…]` and `[Encrypt]` (`Band 5` across `Q/open-dark.png`–`Q/compact-dark.png`, `Q/spec.md:21,104–108`)**
   - **Problem:** Placing `[System audio]` → `[Save a copy…]` → `[Encrypt]` → `[MP4 · H.264 | Project archive · Shared link ▾]` → `[Upload]` separates `[System audio]` from its codec/format controls, puts `[Save a copy…]` *before* the format that governs local export, and puts `[Encrypt]` next to `[Save a copy…]` with no divider—misleading users into thinking `Encrypt` protects local copies (`recording.md:79`: `Encrypt` is upload-only).
   - **Qt 6 Widgets Fix:** Reorder `DeliveryFooter` to match causal ownership: `[System audio]` → `[MP4 · H.264 | Destination · Sharing ▾]` → `[Save a copy…]` → `1 px` `Theme::border` vertical divider → `[Encrypt]` → `[Upload]`.

2. **`[high]` Persistent warning-amber styling on `[System audio]` (`Band 5`, `Q/open-dark.png`–`Q/compact-dark.png`, `Q/spec.md:105`)**
   - **Problem:** Styling `[System audio]` ON with `warningSurface` fill and `#E8B66D` / `#8F5B20` amber outline gives an ordinary non-error setting the exact visual urgency of `Catbox`'s over-limit warning (`Q/limit-compact-dark.png`) and `Encrypt` (`visual-language.md:58`).
   - **Qt 6 Widgets Fix:** Paint checked non-security toggles like `[System audio]` with `Theme::selected` fill and `Theme::borderStrong` outline, reserving `warningSurface` + `accent`/`warning` outlines strictly for `Encrypt`, warnings, and active editing handles.

3. **`[high]` False `"3:14.0 kept"` label on an unedited recording & omitted 64 MB Encrypt limit inside `Output & destination` (`Q/export-dark.png`, `Q/spec.md:102,111,115,118`)**
   - **Problem:** In `Q/export-dark.png`, the recording is unedited (`0:00.0 / 3:14.0 output`, no cuts/trims), yet the popover header prints `3:14.0 kept · ~416 MB`—contradicting Q's own footer (`3:14.0`) and `Q/spec.md:102`. Furthermore, the Catbox row omits `Encrypt up to 64 MB` (`Q/spec.md:115`) while `[Encrypt ⓘ]` is blocked right below it, and `Q/spec.md:118` advisory copy (`"This clip may be about 416 MB..."`) fails to match `Q/export-dark.png` (`"May be about 416 MB..."`).
   - **Qt 6 Widgets Fix:** Bind the popover header string to the same `isEdited` boolean as the footer (emitting `3:14.0 · 1080p60 · ~416 MB` when unedited, `kept` only when `hasTrimOrCuts`), include the destination's `maxEncryptInlineBytes` summary (`Encrypt up to 64 MB`) in `DeliveryPopover`'s destination row subtitle, and sync `Q/spec.md:118` copy.

4. **`[high]` `Q/spec.md:103` `Ui::ActivityStrip` specification contradicts both `Q/exporting-dark.png` and `src/ui/ActivityStrip.h`**
   - **Problem:** `Q/spec.md:103` describes a `"full-width inline Ui::ActivityStrip ('Exporting MP4… 64%')"` during export, whereas `Q/exporting-dark.png` draws a `280 px` right-aligned box (`x=1080..1359`, NOT full-width) with a left-anchored `64%` determinate bar. `putgd::Ui::ActivityStrip` (`src/ui/ActivityStrip.h`) only paints an indeterminate sweeping dash track and has no progress-fraction API.
   - **Qt 6 Widgets Fix:** Either switch to genuine `Ui::ActivityStrip` (indeterminate sweeping track without `"64%"` and with its orbit glyph, if fractional progress isn't guaranteed), OR implement a dedicated determinate `ExportProgressBar` painted via `Ui::paintRoundedBox` driven by `exportFraction` (`overlay-and-review.md:920`) and update `Q/spec.md:103` honestly.

5. **`[high]` Compact `1100 px` / `1060 px` Band 1 horizontal collision risk when `Edits · N ▾` and warnings coexist (`Q/limit-compact-dark.png`, `Q/compact-dark.png`, `Q/spec.md:47,54`)**
   - **Problem:** Same structural collision as Design P: `428 px` Catbox pill (`Q/limit-compact-dark.png`) or `457 px` Blur pill (`Q/blur-light.png`) leaves too little space once `[Edits · N ▾]` (`+121 px`) is shown at `1060–1100 px` or enlarged text, forcing an unexpected sub-bar stage jump.
   - **Qt 6 Widgets Fix:** Compact warning copy below `1280 px` and enforce worst-case width checks for `leftCluster + pill + rightClusterWithEdits` before choosing whether Band 1 stays single-row.

6. **`[medium]` Horizontally squashed filmstrip thumbnails (`~0.86:1` unedited, `Q/open-dark.png`, `Q/edit-dark.png`, `Q/limit-compact-dark.png`, `Q/spec.md:20`)**
   - **Problem:** Rendering 14 fixed-count narrow tiles (`~98×114 px`) across `1440 px` when unedited squashes a `16:9` desktop recording to nearly half width, distorting code/UI inside thumbnails and contradicting `Q`'s goal of a scannable screening workbench.
   - **Qt 6 Widgets Fix:** Compute tile count dynamically in `FilmstripTimeline::layoutTiles()` from `stripRect().height() * aspectRatio` (matching `16:9` or source frame aspect, e.g., `tileWidth = qRound(stripHeight * sourceAspect)`), requesting only `ceil(stripWidth / tileWidth)` keyframe tiles.

7. **`[medium]` Icon-only `[Select]` button at `1440 px`, ambiguous `[Set]` boundary verb, and suppressed `armBlur` warning (`Q/open-dark.png`, `Q/edit-dark.png`, `Q/spec.md:43,48–49,78`)**
   - **Problem:** `[Select]` stays icon-only (`32×32`) even when `~620 px` of Band 1 sits empty (`Q/open-dark.png`), breaking consistency with `[Cut]`, `[Redact]`, `[Blur]`; `[⇤ | 0:08.2 | Set]` looks like "submit `0:08.2`"; and Band 1 priority 1 (`Draw the blur…`) suppresses priority 2 (`Blur may be reversible…`) during `armBlur` (`Q/spec.md:48–49`).
   - **Qt 6 Widgets Fix:** Show `[Select]` text at `≥ 1280 px`; relabel `Set` to `Here` (with tooltip/accessible name `"Set to current playhead"`); during `armBlur`, keep the reversible-blur warning in Band 1 and show `Draw the blur · <span/whole> · [Cancel]` in Band 3.

8. **`[medium]` Flat `#FFFFFF` unselected cover bar fill in Light mode, chalky trim washout, missing Band 3 dividers & worst-case clock check (`Q/blur-light.png`, `Q/edit-light.png`, `Q/spec.md:19,69,95,98`)**
   - **Problem:** Unselected cover bars (`Redaction 1` in `Q/blur-light.png`) fill `#FFFFFF` on the `#FFFFFF` lane background instead of `#ECEBE6` (`Theme::selected`), weakening bar recognition; trimmed-off ends in `Q/edit-light.png` (`rgb(151,153,155)`) look chalky beside dark-scrim cuts; Band 3 lacks `1 px` cluster dividers (`8 px` gap before `Blur 2`); and `Q/spec.md:19` omits `worstCaseEditedLeftHint` (longest `mm:ss.s` clock) from `WorkbenchBar`'s 1-row/2-row check, risking mid-edit jumps when switching spans or minutes.
   - **Qt 6 Widgets Fix:** Fill unselected light-mode cover bars with `Theme::selected` (`#ECEBE6`); apply the dark scrim (`QColor(20,20,20,158)`) to light-mode trim exclusions; paint `1 px` `Theme::border` vertical dividers in `WorkbenchBar`; measure `WorkbenchBar` against worst-case `"88:88.8 / 88:88.8 output · source 88:88.8"` + `Blur` inspector.

9. **`[low]` Minor spec/rendering gaps (`Q/export-dark.png`, `Q/exporting-dark.png`, `Q/spec.md:103,110`)**
   - **Problem:** `DeliveryPopover` measures `423 px` tall vs `410 px` spec cap; `Q/exporting-dark.png` dims non-mutating preview/playback controls without stating so in `Q/spec.md:103`; and `150%` text, 2-lane overlap/`+N` chip, and `armBlur` states have no rendered PNG verification.
   - **Qt 6 Widgets Fix:** Clamp `DeliveryPopover` height dynamically to viewport bounds, align `Q/spec.md:103` with actual export-time control disabling, and render `150%` text + `2-lane` + `armBlur` catalog states.
