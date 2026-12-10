# Comparative UI/UX Critique: Recording Review Window (`ReviewWindow`) — Design U vs Design V

**Standards applied:**
- [design-manifesto.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md) (Dieter Rams' 10 principles, Pragmatic Design Manifesto, Nielsen/Case/Raskin/Cooper interaction sources, 12-item review list)
- [visual-language.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md) (tokens, `Ui::paintRoundedBox`, wheel safety, pointer targets, recording contract)
- [voice.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/voice.md) (direct utility voice, exact facts, short sentences, no reassurance tics)

**Artifacts inspected:** Both `spec.md` files and all 20 rendered PNGs (10 per design: `open-dark`, `open-light`, `edit-dark`, `edit-light`, `placing-dark`, `blur-light`, `export-dark`, `limit-compact-dark`, `exporting-dark`, `compact-dark`) under `/home/patrick/work/review-gemini-council/opt-r3/blind-ab/U/` and `/home/patrick/work/review-gemini-council/opt-r3/blind-ab/V/`. Pixel bounds, gaps, and WCAG contrast ratios were verified directly against the rendered PNGs.

**Rating scale (`design-manifesto.md`):** `10` = nothing worth changing · `8` = good with minor problems · `6` = works with noticeable problems · `4 or lower` = gets in the user's way. **Overall** is a holistic judgment of the whole design, not an average of the 12 items.

---

## 1. Side-by-Side 12-Item + Overall Score Table

| # | Review Item | Design U | Design V | Crisp 1-Line Comparative Rationale |
| --- | --- | :---: | :---: | --- |
| 1 | **Useful** (Rams 2) | **9/10** | **8/10** | Both eliminate the permanent sidebar for a frame-dominant workbench; U cleanly splits Local format vs Upload destination popovers, whereas V's mixed popover blocks live video and `[Clear]`/`[Encrypt ⓘ]` add friction. |
| 2 | **Understandable** (Rams 4) | **8/10** | **6/10** | Both have ambiguous `[⇤]`/`[⇥]` seek glyphs without hover; V adds placement `[Clear]` vs `[Cancel]` conflict, Local-side format button opening Upload destinations, missing Litterbox Encrypt info, and `Preview silent` drift. |
| 3 | **As little design as possible** (Rams 10) | **9/10** | **7/10** | U hides the idle continuity rail, drops Band 3 keycap boxes and redundant cover icons, and trims compact `[MP4 ▾]`; V keeps all four plus a bulky `395 px` mixed popover. |
| 4 | **Unobtrusive** (Rams 5) | **8/10** | **6/10** | U's focused `DestinationPopover` (`238 px`) grazes only `27 px` of the video bezel (no content hidden); V's `395 px` popover covers a `188×288 px` quadrant of recorded terminal output (`export-dark.png`). |
| 5 | **Honest** (Rams 6) | **8/10** | **6/10** | U's `Fit · 54%`/`34%` matches `1080p60` (despite spec overclaiming "zero video overlap" and missing `↑` in Band 1); V shows 720p-based `Fit · 83%`/`50%` (`spec` says `84%`) against a `1080p60` clip, hides Litterbox's Encrypt limit, and misaligns `0:00` by `12 px`. |
| 6 | **Aesthetic and thorough** (Rams 3 & 8) | **8/10** | **6/10** | U nails `0:00` gutter alignment (`x=27`), `22/31 px` Band 3 margins, unelided compact destination, and `Edits` column alignment; V suffers a `1 px` `Blur 2` divider collision, `12 px` `0:00` offset, `Project arch…` truncation, and `1.61:1` light excluded rail. |
| 7 | **Long-lasting** (Rams 7) | **9/10** | **8/10** | Both apply put.gd's timeless flat charcoal/off-white `Ui::paintRoundedBox` grammar with no trendy effects; U stays cleaner by omitting decorative Band 3 keycaps and mixed modal-like popovers. |
| 8 | **Stewardship over choice** (Pragmatic 3) | **9/10** | **7/10** | Both preserve explicit Upload/Encrypt consent and sensible defaults; U isolates format from destination choices and surfaces Encrypt limits on every destination row for informed switching. |
| 9 | **Purpose over art** (Pragmatic 4) | **9/10** | **7/10** | U's density and whitespace adapt cleanly across every edited and compact state (minor `280 px` progress-bar tightness for upload strings); V sacrifices destination text and Band 3 margins to redundant icons. |
| 10 | **Realism and communication** (Pragmatic 2 & 1) | **7/10** | **7/10** | Both are cleanly buildable in native Qt 6.4.2+ Widgets, but U carries stale `DeliveryPopover` spec lines + unrendered `FormatPopover`/`Encrypt ⓘ` callout, while V carries spec-vs-render drifts (`84%` vs `83%`, keycaps) and a Band 1 `Encrypt ⓘ` collision. |
| 11 | **Feedback and recovery** (Nielsen 1, 5, 9; Raskin) | **8/10** | **6/10** | U keeps placement exit unambiguous (`Applies to…`) and anchors `Encrypt ⓘ` locally above the button; V routes `Encrypt ⓘ` to an already-occupied Band 1 warning slot (`650–850 px` jump) and leaves `[Clear]` active during placement. |
| 12 | **Calm and posture** (Calm Technology; Cooper) | **9/10** | **7/10** | U delivers a calm sovereign workbench with restrained peripheral status and compact focused popovers; V's `395 px` popover intrusion, Band 3 chatter, and bottom-to-top Band 1 error jump break calm posture. |
| — | **Overall (holistic)** | **8/10** | **6/10** | **Design U** is decisively stronger — cohesive, disciplined, and near release-ready with minor polish/spec fixes; **Design V** works on the same solid 5-band chassis but ships with multiple user-noticeable layout, honesty, and interaction defects. |

*Note on static-render verification (`design-manifesto.md`):* Keyboard Tab order, visible focus rings, `Ui::choiceBox()` / `Ui::wheelSafe<T>()` wheel safety, `150%` text reflow, pale/light video-frame mask contrast, 400 ms response / skim crossfade, native compositor decoration fit, and error-banner recovery states cannot be visually confirmed from the 10 static client-area PNGs per design; those risks are flagged explicitly in Section 3.

---

## 2. Head-to-Head Verdict

**Verdict: Design U is clearly and decisively stronger overall (`8/10` vs `6/10`).**

Both designs share an excellent architectural foundation — replacing the permanent `280 px` sidebar and stacked double header with five locked-geometry bands under the native desktop title bar (`44 px` Studio Tool Bar, `604 px` / `386 px` Cinema Stage, `44 px` / `76 px` Mid-Deck Workbench, `156 px` / `142 px` Adaptive Timeline Deck, `52 px` Delivery Footer), achieving verified **0 px vertical stage shift** across all 10 rendered states (`y=44..646` at `1440×900`, `y=44..428` at `1100×700`), accurate output/source clock math (`0:07.8 / 0:20.3 · source 0:10.4`), thin-box 6-handle hiding, opaque committed redactions during new placement, and dark scrims in Light mode.

Where the two designs diverge, **Design U wins on every concrete axis**:

1. **Separated Local vs Upload Popovers & Video Legibility (`export-dark.png`):**
   - **Design U** aligns popovers with the footer's Local │ Upload divider (`[MP4 · H.264 ▾]` → `FormatPopover`, `[Catbox · Shared link ▾]` → `DestinationPopover`). Its rendered `DestinationPopover` (`368×238 px`, `y=606..843`) grazes only `27 px` of the video's bottom dark bezel with **zero recorded text obscured**, displays Encrypt eligibility on **every** destination row (including `Encrypt ≤ 64 MB` on Litterbox), and marks the immediate-upload action with a leading `↑` glyph (`[↑ Upload to Litterbox instead]`).
   - **Design V** binds two buttons on opposite sides of the Local │ Upload divider to one oversized `Output & destination` popover (`384×395 px`, `y=445..839`), obliterating a **`188×288 px` quadrant of the video frame** (hiding the `kitty` test output), violating cause-and-effect when clicking `[MP4 · H.264 ▾]` beside `Save a copy…`, omitting Litterbox's Encrypt cap, and omitting the `↑` upload glyph.

2. **Factual Honesty of Viewer Zoom Readout (all 10 PNGs):**
   - **Design U** displays `Fit · 54%` at `1440×900` and `Fit · 34%` at `1100×700` — consistent with the `1080p60` video declared in `export-dark.png` (rendered frame `576/1080 = 53.3%`, `358/1080 = 33.1%`).
   - **Design V** displays `Fit · 83%` (while `spec.md:56` claims `84%`) and `Fit · 50%` — numbers derived from `720p` (`600/720`, `360/720`) that directly contradict V's own `1080p60` header.

3. **Band 3 Spacing, Terminology Consistency, and Calmness (`open-*`, `edit-*`, `blur-light`, `placing-dark`):**
   - **Design U** removes the redundant cover glyph next to `[Redact | Blur]`, leaving **`22 px` and `31 px` margins** around the Band 3 dividers in `blur-light.png`; keeps `🔇 Silent preview` invariant across unedited and edited states; uses calm muted idle prose (`Drag filmstrip to select · I O trim · C cut · X redact`); and shows quiet read-only `Applies to 0:08.2 – 0:12.6 (4.4 s)` in `placing-dark.png` so Band 1 `[Cancel]` is the sole exit.
   - **Design V** keeps the redundant `💧` glyph, crushing the left divider (`x=516`) to a **`1 px` collision** with `💧 Blur 2` (`blur-light.png`); mutates `Silent preview` into unidiomatic `Preview silent` when edited; renders bordered keycap boxes `[I] [O] [C] [X]` that contradict `V/spec.md:76`; and leaves an active `[Clear]` button in Band 3 during placement (`placing-dark.png`), creating mode-exit ambiguity against Band 1 `[Cancel]`.

4. **Pixel-Exact Timeline Axis Alignment & Continuity Rail (`open-*`, `edit-*`):**
   - **Design U** gives Trim In/Out dedicated `11 px` outer gutters (`x=17..26`, `x=1412..1422`) outside `[0, durationUs]`, locking the `0:00` ruler tick (`x=27`), Trim In inner edge (`x=27`), and `0:00.0` playhead (`x=27..28`) onto the exact same X coordinate while never hiding initial frames behind the Trim In bracket. It also hides the continuity rail on unedited clips (`+6 px` filmstrip height, zero idle noise) and keeps Light-mode excluded spans at `2.47:1`.
   - **Design V** places the `0:00` tick at `x=16` while offsetting the `0:00.0` playhead to `x=28..29` (**`12 px` visible misalignment**), covers initial thumbnails behind Trim In at `0:00`, draws an idle grey rail across unedited clips, and fades Light-mode excluded spans to `#CCCCCB` (`1.61:1`, nearly invisible on white).

5. **Compact Footer Fit, `Edits` Ledger Typography, and `Encrypt ⓘ` Recovery (`compact-dark`, `limit-compact-dark`, `spec.md`):**
   - **Design U** drops the camera glyph in compact `[MP4 ▾]` (`58 px` vs V's `82 px`), keeping **`[Project archive · Shared link ▾]` completely unelided** at `1100×700`; aligns `Alt+← / →` cleanly over the `Edits` timestamp column (`x=1038` over `x=1036`) with readable spaced en-dashes (`0:02.6 – 0:29.4`); collapses `[Select]` (`81→32 px`) before falling back to a Band 1 overflow sub-bar; and anchors the `Encrypt ⓘ` refusal callout locally directly above `[Encrypt ⓘ]`.
   - **Design V** keeps `[🎬 MP4 ▾]` (`82 px`), forcing **`[Project arch… · Shared link ▾]` truncation** at `1100×700`; pins `Alt+← / →` over the trailing `↺` column (`36 px` right of timestamps) with cramped `0:02.6–0:29.4` spans; lacks Band 1 `[Select]` collapse; and routes `Encrypt ⓘ` clicks to Band 1, where they jump `650–850 px` and collide directly with active upload-limit warnings.

---

## 3. Concrete Remaining Findings

### Design U Findings (grouped by severity)

- **`[medium]` Items 4, 5, 10 — `U/export-dark.png` & `U/spec.md:21, 112` — `DestinationPopover` spec overclaims "zero video overlap" and "strictly below Band 3".**
  - *Observed:* `DestinationPopover` renders at `y=606..843` (`238 px` tall) above the `52 px` footer. Because Band 4 (`156 px`) + Band 3 (`44 px`) = `200 px`, it fully covers Band 3's right controls (`Skim`/`Snap`), enters Band 2's well by `40 px`, and overlaps `27 px` of the video frame's bottom edge (`y=606..632`).
  - *Qt 6 Widgets fix:* Either tighten vertical row padding (`36 px` compact radio rows, `28 px` header, `36 px` advisory = `~194 px` total) so `DestinationPopover` genuinely clears `FrameView` (`y ≥ 647`) on desktop, or correct `spec.md` honestly to state "stays clear of recorded video content (at most touching the bottom well/bezel) and never obscures Band 2 frames like a combined format+destination menu".

- **`[medium]` Item 10 — `U/spec.md:50, 134, 136` — Stale `DeliveryPopover` / "unified output popover" references contradict the split popover architecture.**
  - *Observed:* Lines 21, 33, 106, and 112 define separate `FormatPopover` and `DestinationPopover` panels, while line 50 references `DeliveryPopover`, line 134 lists `DeliveryPopover (QFrame + QScrollArea)`, and line 136 states `deliveryPopover controls the unified output popover`.
  - *Qt 6 Widgets fix:* Replace all three stale references with `FormatPopover` and `DestinationPopover` (and distinct `formatPopover` / `destinationPopover` handles or a single `outputPopover: "format" | "destination" | "closed"` state in `ReviewWindow`).

- **`[medium]` Items 2, 5, 11 — `U/limit-compact-dark.png` (Band 1) & `U/spec.md:50, 118` — Band 1 `[Upload to Litterbox instead]` omits the immediate-upload `↑` glyph and uses telegraphic phrasing.**
  - *Observed:* `recording.md:70-71` specifies that `Upload to … instead` starts an upload immediately. `U/export-dark.png` adds a leading `↑` glyph inside `DestinationPopover` specifically so immediate upload is unmistakable (`spec.md:118`), but `U/limit-compact-dark.png` omits `↑` on Band 1's `[Upload to Litterbox instead]` button and uses telegraphic `Catbox max 200 MB` (against `voice.md` rule 3).
  - *Qt 6 Widgets fix:* Add `Ui::icon("upload")` (`14–16 px` leading glyph) to Band 1's `[↑ Upload to <dest> instead]` button so both surfaces signal immediate upload identically, and phrase the compact copy as `May be about 416 MB. Catbox limit: 200 MB.` (full width: `May be about 416 MB. Catbox accepts up to 200 MB.`).

- **`[medium]` Item 2 — `U/edit-dark.png`, `U/edit-light.png`, `U/blur-light.png`, `U/compact-dark.png` (Band 3 `BoundaryControl`) — `[⇤]` / `[⇥]` glyphs inside `Starts` / `Ends` are ambiguous without hovering.**
  - *Observed:* Inside `Starts [|← | 0:08.2 | Here]` and `Ends [→| | 0:12.6 | Here]`, the media-style `|←` / `→|` glyphs commonly signify "jump/snap to clip start (`0:00`) or end", not "seek playhead to this edit edge (`0:08.2` / `0:12.6`)".
  - *Qt 6 Widgets fix:* Replace `|←`/`→|` with a playhead-seek glyph (e.g., `IconArt` playhead-diamond + inward arrow pointing toward the timestamp) or keep a consistent seek/go-to-edge glyph paired with an accessible name (`Jump playhead to start` / `Jump playhead to end`) and make clicking the `Starts`/`Ends` label or double-clicking the cover bar also seek cleanly.

- **`[medium]` Items 6, 10, 11 — Unrendered / unverified states (`FormatPopover`, `Encrypt ⓘ` local callout, `150%` text, pale video frames, error banners, keyboard focus rings).**
  - *Observed (unconfirmed risk per `design-manifesto.md`):* None of the 10 PNGs renders `FormatPopover`, the `268×64 px` `Encrypt ⓘ` callout `QFrame`, `150%` text scaling (`PUTGD_TEXT_SCALE=1.5`, required by `visual-language.md:716`), a bright/white video frame verifying dual-contrast mask rings, Band 1 error/recovery pills (`Export failed`, `Couldn't decode frame`), `Trim` selected, time-selection (non-placing) Band 3, `Skim`/`Snap` OFF state, or visible amber keyboard focus rings.
  - *Qt 6 Widgets fix:* Add synthetic catalog renders in `tests/gui/ui_catalog.cpp` (or next review pack) covering `format-popover-dark`, `encrypt-callout-dark`, `large-text-150-dark`, `pale-frame-edit-light`, `error-export-dark`, and `focus-ring-dark`, plus widget tests verifying `Ui::choiceBox()`/`Ui::wheelSafe<T>()` and `Tab`/`Esc` flows.

- **`[medium]` Items 9, 11 — `U/exporting-dark.png` (Band 5) & `U/spec.md:103` — Fixed `280 px` `ExportProgressBar` risks clipping upload progress strings.**
  - *Observed:* The progress bar in `exporting-dark.png` measures exactly `280 px` wide (`x=1080..1359`), which fits `Saving MP4 copy… 64%`, but `spec.md:103`'s upload label `Preparing MP4 for Project archive… 64%` needs `~315–330 px` at `14 px` IBM Plex Sans and will elide the destination name inside a fixed `280 px` box.
  - *Qt 6 Widgets fix:* Give `ExportProgressBar` `QSizePolicy(QSizePolicy::Expanding, QSizePolicy::Fixed)` with `setMinimumWidth(Ui::scaled(280))` and `setMaximumWidth(Ui::scaled(440))` inside Band 5's right `QHBoxLayout` (with left stretch), eliding only the destination profile prefix if width is still constrained at `1100 px` / `150%` text.

- **`[low]` Item 6 — `U/edit-dark.png`, `U/blur-light.png`, `U/compact-dark.png` & `U/spec.md:57, 78` — Band 3 and `Edits` trailing pointer targets dip below `visual-language.md:98` (`32–36 px`).**
  - *Observed:* Band 3 controls measure `30 px` high (`y=654..683`, spec cites `28–32×30 px` targets) and `Edits` trailing `↺`/`🗑` buttons are `28×28 px`, slightly below `visual-language.md:98`'s `32–36 px` pointer target baseline (Band 5 buttons are `34 px`).
  - *Qt 6 Widgets fix:* Raise Band 3 hit rects to `Ui::scaled(32)` height (fits comfortably inside `44 px` single-row and `38 px` compact rows with `6 px`/`3 px` vertical inset) and ensure `BoundaryControl` icon segments and `Edits` trailing buttons have minimum `32×30 px` (or `32×32 px`) click targets.

- **`[low]` Item 6 — `U/edit-light.png`, `U/blur-light.png` (Band 4 Continuity Rail) — Excluded span contrast (`2.47:1`) sits below `3:1` graphical UI target.**
  - *Observed:* On `#FFFFFF` background in Light mode, kept spans are `#8F5B20` (`5.70:1`) while excluded spans are `#A5A5A4` (`2.47:1`, below `appearance.md:82`'s `3:1` UI contrast floor).
  - *Qt 6 Widgets fix:* Increase Light-mode excluded rail alpha on `borderStrong` (`#8E8E87`) from `42%` to `~68%` (or use `textMuted` `#62625B` at `55%` → `~#959591` / `#8E8E87`, `≥ 3.3:1` on `#FFFFFF`) while keeping it visually subordinate to the solid amber kept span.

- **`[low]` Item 5 — `U/spec.md:7, 22, 54` & `U/open-dark.png` — Unqualified "0 px stage shift" claim and minor `Fit · 54%` rounding (`53.3%` actual).**
  - *Observed:* `spec.md:22` headlines `0 px stage shift across all edit and alert states`, whereas `spec.md:54` admits an anchored top sub-bar fallback when Band 1 overflows (e.g., `150%` text or long destination names + `Edits · N ▾` at `1100 px`), which shifts Band 2 downward. Also `Fit · 54%` / `34%` is `1%` above the actual rendered frame ratio (`576/1080 = 53.3%`, `358/1080 = 33.1%`).
  - *Qt 6 Widgets fix:* Compute the `Fit` percentage directly from `qRound(100.0 * frameRect.height() / sourceSize.height())` so label and pixels match exactly, and qualify the spec claim as "0 px stage shift across all `1.0×` edit/alert states (sub-bar fallback reserved strictly for overflow at enlarged text or extreme destination names)".

- **`[low]` Items 6, 9 — `U/export-dark.png` (DestinationPopover) & `U/compact-dark.png` (Band 3 Cut) — Minor visual consistency details.**
  - *Observed:* In `DestinationPopover`, `Fits` sits in a borderless `successSurface` badge while `Over limit` is plain amber text on the selected row's `warningSurface` wash (ensure unselected over-limit rows paint a matching borderless `warningSurface` badge so status tags stay visually consistent). In `compact-dark.png`, `Cut 6.5 s left out` omits the middle dot written in `spec.md:80` (`Cut · 6.5 s left out`).
  - *Qt 6 Widgets fix:* Paint `Over limit` with the same borderless badge component (`warningSurface` fill + `warning` text) on unselected rows and align `Cut · 6.5 s left out` between code and spec.

---

### Design V Findings (grouped by severity)

- **`[high]` Items 4, 5, 12 — `V/export-dark.png` & `V/spec.md:33, 106, 109, 112` — Oversized combined `Output & destination` popover (`395 px`) covers `188×288 px` of live video and breaks the Local │ Upload boundary.**
  - *Observed:* Anchored at `y=445..839`, the combined popover obscures the entire bottom-right quadrant of the recorded `kitty` terminal pane in `export-dark.png` (and would cover `>60%` of window height at `1100×700`). Worse, clicking `[MP4 · H.264 ▾]` on the Local side of the `│` divider opens upload destinations and upload-limit warnings.
  - *Qt 6 Widgets fix:* Split into focused `FormatPopover` (anchored to `[MP4 · H.264 ▾]`) and `DestinationPopover` (anchored to `[Destination · Sharing ▾]`), surfacing `[Try H.265]` conditionally inside `DestinationPopover` only when H.265 brings the estimate under the destination limit.

- **`[high]` Items 1, 11, 12 — `V/spec.md:110` & `V/limit-compact-dark.png` — Clicking unavailable `[Encrypt ⓘ]` routes refusal text into Band 1, colliding with active upload-limit warnings.**
  - *Observed:* When Catbox (`>64 MB`) is selected at `~416 MB`, Band 1 is already occupied by the higher-priority destination-limit warning + `[Upload to Litterbox instead]`. Routing `[Encrypt ⓘ]` clicks to Band 1 forces a `650–850 px` vertical eye jump and either clobbers the upload-limit recovery CTA or gets silently suppressed.
  - *Qt 6 Widgets fix:* Display the `encrypt_split_unavailable` explanation in a compact local `QFrame` callout anchored directly above `[Encrypt ⓘ]` (dismissible via `Esc` or outside click), never competing with Band 1.

- **`[high]` Item 6 — `V/blur-light.png` (Band 3, `x=516`) — Left Band 3 vertical divider collides within `1 px` of `💧 Blur 2`.**
  - *Observed:* Pixel measurement of `V/blur-light.png` shows the left Band 3 divider at `x=516` has only **`1 px`** right clearance before the `💧` icon of `Blur 2` (and only `8 px` before the right divider at `x=1183`), making Band 3 look broken/cramped at the default `1440×900` width.
  - *Qt 6 Widgets fix:* Remove the redundant leading cover-type icon before `Redaction N` / `Blur N` (the `[Redact | Blur]` segmented switch sits immediately beside it) and enforce `Ui::scaled(16)` minimum spacer margins on both sides of Band 3 dividers.

- **`[high]` Item 5 — `V/open-dark.png`, `V/export-dark.png`, `V/limit-compact-dark.png`, `V/spec.md:56` — `Fit · 83%` / `50%` zoom readout contradicts the `1080p60` clip resolution (and V's own spec).**
  - *Observed:* V renders `Fit · 83%` (`1440×900`; `spec.md:56` claims `84%`) and `Fit · 50%` (`1100×700`), which correspond to `720p` (`600/720`, `360/720`) while `V/export-dark.png` declares `1080p60` and the rendered frame is `1022×576 px` (`53.3%` of `1080p`) / `634×358 px` (`33.1%` of `1080p`).
  - *Qt 6 Widgets fix:* Derive the zoom percentage strictly from `frameRect.height() / decoderFrameSize.height()` (`53%` at `1440×900`, `33%` at `1100×700` for `1080p`) and sync `spec.md`.

- **`[medium]` Items 2, 11 — `V/placing-dark.png` (Band 3) & `V/spec.md:77` — Active `[Clear]` button in Band 3 competes with Band 1 `[Cancel]` during redaction placement.**
  - *Observed:* While `Draw the redaction · 0:08.2 – 0:12.6 [Cancel]` is armed in Band 1, Band 3 displays `Selected time 0:08.2 – 0:12.6 · 4.4 s [Clear]`, leaving it unclear whether `[Clear]` cancels placement or converts the armed redaction to whole-recording scope.
  - *Qt 6 Widgets fix:* Replace Band 3's center slot during armed placement with quiet read-only text (`Applies to 0:08.2 – 0:12.6 (4.4 s)`) and omit `[Clear]` so Band 1 `[Cancel]` / `Esc` is the single unambiguous exit.

- **`[medium]` Items 5, 6 — `V/open-dark.png`, `V/open-light.png` (Band 4, `x=16..29`) — `0:00` ruler tick and `0:00.0` playhead disagree by `12 px`, and Trim In obscures initial thumbnails.**
  - *Observed:* In `V/open-dark.png`, the `0:00` tick is painted at `x=16` (outer edge of Trim In) while the playhead at `0:00.0` sits at `x=28..29` (`12 px` right), and `V/edit-dark.png` reveals thumbnails at `x=17..26` that were previously hidden under the Trim In bracket.
  - *Qt 6 Widgets fix:* Reserve `11 px` outer trim gutters (`[stripLeft + 11, stripRight - 11]`) strictly outside the `[0, durationUs]` time axis and map the ruler ticks, continuity rail, Trim In inner edge, and playhead to that single shared coordinate space.

- **`[medium]` Items 6, 9 — `V/compact-dark.png` (Band 5) — Retaining the camera icon in `[🎬 MP4 ▾]` forces `[Project arch… · Shared link ▾]` elision at `1100×700`.**
  - *Observed:* `[🎬 MP4 ▾]` occupies `82 px` (`24 px` wider than an icon-free `[MP4 ▾]`), squeezing the destination trigger so `Project archive` truncates to `Project arch…` right at the supported `1100×700` compact size.
  - *Qt 6 Widgets fix:* Drop the leading icon on the format trigger below `1200 px` (`[MP4 ▾]`, `~58 px`) so standard destination names remain unelided at `1100×700`.

- **`[medium]` Items 2, 5, 8 — `V/export-dark.png` (Popover) & `V/limit-compact-dark.png` (Band 1) — Missing Litterbox Encrypt cap, missing `↑` glyph on immediate-upload buttons, and `[⇤]`/`[⇥]` glyph ambiguity.**
  - *Observed:* In `V/export-dark.png`, Litterbox's row (`Expires in 72 hours · Up to 1 GB`) omits its `Encrypt ≤ 64 MB` limit while Catbox and Project archive state theirs; neither Band 1 nor the popover puts a leading `↑` glyph on `[Upload to Litterbox instead]` despite it triggering immediate upload; and `[⇤]`/`[⇥]` inside `Starts`/`Ends` is ambiguous without hover.
  - *Qt 6 Widgets fix:* Show Encrypt eligibility consistently on every destination row, add `Ui::icon("upload")` to all immediate-upload recovery buttons, and replace `|←`/`→|` with an unambiguous seek-to-edge glyph.

- **`[medium]` Items 2, 3, 6, 10 — `V/open-dark.png`, `V/edit-dark.png`, `V/compact-dark.png`, `V/spec.md:74, 76` — Terminology drift (`Preview silent`), Band 3 keycap clutter, `Edits` popover misalignment, and Band 1 overflow shift.**
  - *Observed:* `🔇 Silent preview` mutates into awkward `🔇 Preview silent` once edited; Band 3 renders bordered keycap boxes `[I] [O] [C] [X]` contradicting `spec.md:76`; `Edits` popover pins `Alt+← / →` (`x=1011..1072`) `36 px` right of the cramped `0:02.6–0:29.4` timestamps; and Band 1 has no `[Select]` icon-collapse step before shifting Band 2 with a sub-bar at `1100 px`.
  - *Qt 6 Widgets fix:* Keep `Silent preview` invariant, use plain muted idle prose without keycap boxes, right-align `Alt+← / →` with spaced `m:ss.s – m:ss.s` timestamps clear of the `28–32 px` action column, and collapse `[Select]` to icon-only before invoking the Band 1 overflow sub-bar.

- **`[medium]` Items 6, 9, 11 — Shared craft & unverified-state gaps (`V/edit-light.png`, `V/exporting-dark.png`, static risks).**
  - *Observed:* Light-mode excluded continuity rail (`#CCCCCB` on `#FFFFFF` = `1.61:1`) is nearly invisible and an idle grey rail sits on unedited clips; `ExportProgressBar` is fixed at `280 px` (risks clipping `Preparing MP4 for Project archive… 64%`); Band 3 controls (`30 px`) and `Edits` buttons (`28 px`) dip below `32–36 px` targets; and `150%` text, pale video frames, error banners, and keyboard focus rings remain unrendered/unverified.
  - *Qt 6 Widgets fix:* Hide the continuity rail until trimmed/cut and raise Light-mode excluded contrast to `≥ 3:1`, make `ExportProgressBar` `QSizePolicy::Expanding` (`280–440 px`), raise Band 3/`Edits` targets to `≥ 32 px`, and add `150%`/pale-frame/error/focus renders to the catalog.
