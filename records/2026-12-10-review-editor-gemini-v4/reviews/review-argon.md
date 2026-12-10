# Independent UI/UX Critique: Recording Review Window (`ReviewWindow`) — Design R vs. Design S

**Reviewer:** Argon (`gemini-pro-orchestrator-argon`)  
**Standards evaluated against:**
- [`docs/design/design-manifesto.md`](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md)
- [`docs/design/visual-language.md`](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md)
- [`docs/design/voice.md`](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/voice.md)
- [`docs/design/recording.md`](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording.md)

---

## 1. Side-by-Side 12-Item + Overall Score Table

| # | Review Item | Design R | Design S | 1-Line Comparative Rationale |
| :- | :--- | :---: | :---: | :--- |
| **1** | **Useful** (Rams 2) | **8/10** | **9/10** | Both reclaim +41% video area with a 5-band zero-shift workbench, but **S** adds direct keyboard time entry (`QLineEdit` in `Starts`/`Ends`) and real determinate export progress (`64%`). |
| **2** | **Understandable** (Rams 4) | **7/10** | **9/10** | **S** cleanly separates `[System audio] [MP4 · H.264 ▾] [Save a copy…] │ [Destination ▾] [Encrypt] [Upload]` and reads `Preview silent`, whereas **R** merges format and destination to the left of `Save a copy…` and shortens `Silent preview` to `Silent`. |
| **3** | **As little design as possible** (Rams 10) | **8/10** | **9/10** | Both eliminate the 280 px sidebar, empty cover trough, and 7th warning strip; **S** also trims redundant `"output"` from the edited clock (`0:07.8 / 0:20.3 · source 0:10.4`), though both repeat the time span in Band 1 and Band 3 during placement. |
| **4** | **Unobtrusive** (Rams 5) | **8/10** | **9/10** | Both frame the recording in a calm `#121212` / `#EDEDEA` well with a single primary button, but **S** anchors `Output & destination` over the right upload cluster instead of **R**'s central placement over the active filmstrip and Band 3 inspector. |
| **5** | **Honest** (Rams 6) | **7/10** | **9/10** | **S** isolates Catbox limit warnings to the upload side of the `│` divider, names the exact export job (`Saving MP4 copy… 64%`), and previews real Gaussian blur; **R** puts the amber Catbox border next to `Save a copy…` and shows a generic indeterminate `Exporting MP4…`. |
| **6** | **Aesthetic and thorough** (Rams 3 & 8) | **7/10** | **9/10** | **S** renders crisp 1 px Band 3 dividers, matching dark translucent trim and cut scrims in Light mode, a 3-layer flush cover ring, and a labeled `[Select]` at `1100×700`; **R** drops the left Band 3 divider (colliding in `blur-light.png`) and washes out light-mode trims in pale grey. |
| **7** | **Long-lasting** (Rams 7) | **9/10** | **9/10** | Both use a timeless NLE screening-workbench hierarchy, IBM Plex typography, and crisp 1 px `Ui::paintRoundedBox` borders with zero fashionable blur shadows. |
| **8** | **Stewardship over choice** (Pragmatic 3) | **9/10** | **9/10** | Both unify format, codec, and destination into one popover, omit `[Try H.265]` when `~265 MB` still exceeds Catbox's `200 MB` cap, and preserve explicit user action for `Encrypt` and `Upload`. |
| **9** | **Purpose over art** (Pragmatic 4) | **8/10** | **9/10** | **S** adapts every band's density to the active task while keeping `[Select]` labeled at `1100×700`, whereas **R** prematurely collapses `[Select]` to an unlabeled icon next to 420 px of empty toolbar space. |
| **10** | **Realism and communication** (Pragmatic 2 & 1) | **8/10** | **9/10** | **S**'s rendered PNGs match every claim in `S/spec.md`, whereas `R/spec.md` contradicts itself on `[Set]` vs `[Here]` (`spec.md:34 vs 78`) and claims Band 3 cluster dividers that are missing on the left side of `R/edit-*.png` and `R/blur-light.png`. |
| **11** | **Feedback and recovery** (Nielsen 1, 5, 9; Raskin) | **7/10** | **9/10** | **S** preserves the canonical `[Upload to Litterbox instead]` label at `1100×700` and reports determinate `64%` export progress, while **R** truncates `"instead"` (`[Upload to Litterbox]`) and discards `progress.exportFraction`. |
| **12** | **Calm and posture** (Calm Tech; Cooper) | **8/10** | **9/10** | Both hold a rock-steady sovereign posture with `0 px` vertical stage shift across all 10 states, with **S** maintaining noticeably calmer spacing and light-mode contrast in Band 3 and Band 4. |
| **—** | **Overall (Holistic Judgment)** | **7/10** | **9/10** | **Design S is decisively stronger: it resolves footer causal grouping, export status honesty, light-mode filmstrip contrast, Band 3 spacing/dividers, editable boundary fields, and compact toolbar labeling.** |

---

## 2. Head-to-Head Verdict: Design S Wins Decisively (`9/10` vs. `7/10`)

**Design S** is the stronger design across every differentiating surface. While both designs share the same core 5-band full-width workbench architecture (eliminating the old 280 px permanent sidebar, the 7th horizontal upload-limit strip, and the empty `"No covers yet"` trough so the video stage remains locked at `604 px` on `1440×900` and `386 px` on `1100×700` with `0 px` layout shift), **Design S** succeeds on six concrete visual and behavioral details where **Design R** breaks down:

1. **Causal Footer Grouping (`Local Output │ Upload`) vs. Conflated Delivery Capsule (`open-dark.png`, `export-dark.png`, `limit-compact-dark.png`):**
   - **Design R** merges the format (`MP4 · H.264`) and the upload destination (`Project archive · Shared link` or `Catbox · Shared link`) into one capsule (`[⚠ MP4 · H.264 │ Catbox · Shared link ▾]`) placed to the *left* of `[Save a copy…]`. When Catbox exceeds its 200 MB limit (`R/export-dark.png`, `R/limit-compact-dark.png`), the amber warning border wraps the format and sits immediately before `[Save a copy…]`, falsely implying that local saving routes to Catbox or is blocked by Catbox's limit.
   - **Design S** places `[🔊 System audio]`, `[🎬 MP4 · H.264 ▾]`, and `[💾 Save a copy…]` to the *left* of the `│` divider, and `[Project archive · Shared link ▾]` (or `[⚠ Catbox · Shared link ▾]`), `[🔒 Encrypt]`, and `[↑ Upload]` to the *right* of the `│` divider. Format and audio clearly govern both local saves and uploads, while destination warnings, encryption, and uploading sit strictly on the upload side.
2. **Operation-Specific Determinate Export Progress vs. Generic Indeterminate Strip (`exporting-dark.png`):**
   - **Design R** (`R/exporting-dark.png`, `R/spec.md:102`) discards `progress.exportFraction` and displays an indeterminate `Exporting MP4...` strip that neither tells the user how far along the encode is nor whether completion will merely save a local file or upload to a remote destination.
   - **Design S** (`S/exporting-dark.png`, `S/spec.md:103`) renders a `34 px` `ExportProgressBar` backed by real `progress.exportFraction` with operation-specific text (`Saving MP4 copy... 64%` for local saves vs. `Preparing MP4 for Project archive… 64%` for uploads), honoring put.gd's strict privacy distinction between local export and upload.
3. **Band 3 Spacing, Cluster Dividers, and `Preview silent` Wording (`edit-dark.png`, `edit-light.png`, `blur-light.png`, `compact-dark.png`):**
   - **Design R** keeps the redundant word `"output"` in the edited clock (`0:13.0 / 0:20.3 output · source 0:22.1`), shortens `Silent preview` to `🔇 Silent` (which looks like an audio state contradicting `[🔊 System audio]` below it), and fails to render the promised left `1 px` cluster divider in `R/edit-dark.png`, `R/edit-light.png`, and `R/blur-light.png`—causing `🔇 Silent` to collide (`~4 px` gap) with `💧 Blur 2` in `R/blur-light.png`.
   - **Design S** drops redundant `"output"` once `"· source"` is shown (`0:13.0 / 0:20.3 · source 0:22.1`), writes `🔇 Preview silent` (unambiguously scoping silence to the preview), and visibly renders both left and right `1 px` vertical cluster dividers with comfortable breathing room even on the widest `Blur 2` inspector (`S/blur-light.png`).
4. **Light-Mode Filmstrip Trim Scrim Consistency (`edit-light.png`, `blur-light.png`):**
   - **Design R** (`R/edit-light.png`, `R/blur-light.png`) uses a dark translucent scrim (`rgba(20, 20, 20, 0.62)`) on the center hatched cut (`0:13.0–0:19.5`) but paints the trimmed-off left and right margins (`0:00–0:02.6` and `0:29.4–0:32.0`) with a chalky pale grey wash (`~#8C8C8A`) that washes out dark code thumbnails and clashes with the dark cut scrim on the same filmstrip.
   - **Design S** (`S/edit-light.png`, `S/blur-light.png`, `S/spec.md:95`) applies a matching dark translucent scrim (`rgba(18, 20, 23, 0.58)`) to trimmed-off margins in both Dark and Light modes, preserving thumbnail legibility and visual unity across all excluded spans.
5. **Compact `1100×700` Studio Tool Bar Labeling & Canonical Recovery Wording (`limit-compact-dark.png`, `compact-dark.png`):**
   - **Design R** (`R/compact-dark.png`, `R/limit-compact-dark.png`) collapses `[Select]` to an unlabeled icon (`36×32`) at `1100×700` even when 420 px of Band 1 is empty, and truncates `"instead"` from `[Upload to Litterbox]` (`R/limit-compact-dark.png`), violating `recording.md:71` (`Upload to … instead`).
   - **Design S** (`S/compact-dark.png`, `S/limit-compact-dark.png`) keeps `[↖ Select]` labeled at `1100×700` and preserves the full canonical `[Upload to Litterbox instead]` button inside a clean middle-dot pill (`⚠ May be about 416 MB · Catbox max 200 MB`).
6. **Inset Editable Boundary Timestamps & 3-Layer Flush Cover Ring (`edit-dark.png`, `edit-light.png`, `blur-light.png`):**
   - **Design S** provides inset editable `QLineEdit` timestamp fields inside `Starts [⇤ | 0:08.2 | Here]` and `Ends [⇥ | 0:12.6 | Here]`, a 3-layer flush dual-contrast selection ring (`1 px` `#121212` inner + `2 px` `#E8B66D` amber + `1 px` `#121212` outer) strictly outside the mask bounds, and a true Gaussian blur preview in `S/blur-light.png` (whereas `R/blur-light.png` shows blocky horizontal banding with unblurred top-edge character bleed).

---

## 3. Concrete Remaining Findings

### 3.1 Remaining Findings for Design S (Stronger Design)

- **`[medium]` Item 11 (Feedback and recovery) / Item 3 (As little design as possible) — `placing-dark.png` (Band 1 center pill vs. Band 3 center inspector, `S/spec.md:48, 77`):**
  - **Problem:** While cover placement mode is armed (`S/placing-dark.png`), Band 1 displays `Draw the redaction · 0:08.2 – 0:12.6 [Cancel]` and Band 3 simultaneously displays `Selected time · 0:08.2 – 0:12.6 · 4.4 s [Clear]`. This repeats the `0:08.2 – 0:12.6` time range in two horizontal bands at once and presents two competing dismissal buttons (`[Cancel]` vs. `[Clear]`) with different modal side effects (`[Cancel]` exits placement mode and keeps the selection; `[Clear]` drops the time range mid-placement so the armed cover silently switches to the whole recording).
  - **Concrete Qt 6 Widgets fix:** In `WorkbenchBar::syncState()`, when `placementMode != PlacementMode::None`, hide the `[Clear]` `QPushButton` in Band 3 (or replace Band 3's center slot with a quiet read-only scope note `Applies to selected 4.4 s` without repeating `0:08.2 – 0:12.6`), leaving Band 1's `[Cancel]` (and `Esc`) as the sole unambiguous exit from placement mode.

- **`[low]` Item 6 (Aesthetic and thorough) / Item 2 (Understandable) — `compact-dark.png` (Band 5 Delivery Footer destination button `[Project arch... · Shared link ▾]`, `S/spec.md:109`):**
  - **Problem:** At `1100×700` (`S/compact-dark.png`), the destination trigger elides `"Project archive"` to `"Project arch... · Shared link ▾"` even though the five adjacent footer buttons use generous horizontal padding (`14–16 px` per side) and `Not uploaded · 0:20.3 kept · ~14.2 MB` uses wide bullet gaps.
  - **Concrete Qt 6 Widgets fix:** In `DeliveryFooter::resizeEvent()`, when `width() < Ui::scaled(1200)`, reduce internal horizontal padding on footer buttons from `Ui::scaled(14)` to `Ui::scaled(10)` and inter-button spacing from `Ui::scaled(8)` to `Ui::scaled(6)`. That recovers `~44 px` in the right cluster so `"Project archive · Shared link ▾"` fits whole without elision at `1100×700`.

- **`[low]` Item 4 (Unobtrusive) / Item 6 (Aesthetic and thorough) — `export-dark.png` (`DeliveryPopover` vertical overlap over Band 3 right controls, `S/spec.md:112`):**
  - **Problem:** When `Output & destination` opens (`S/export-dark.png`), the `396 px`-tall popover overlays Band 4's right filmstrip (`1:55–3:00`), obscures Band 3's `[X] redact`, `[• Skim]`, `[• Snap]`, and `[−]` controls, and its top border bisects the `kitty — ctest --preset dev` title line inside the video preview frame.
  - **Concrete Qt 6 Widgets fix:** In `DeliveryPopover::updateGeometry()`, anchor the popover's bottom edge flush to `footer_->geometry().top() - Ui::scaled(4)` (currently floating `~12 px` above the footer) and tighten internal section vertical margins from `12 px` to `8 px`, reducing popover height by `~28 px` so it clears the terminal header line on the stage.

- **`[low]` Item 6 (Aesthetic and thorough) — `compact-dark.png` (`EditsLedgerPopup` right-edge timestamp alignment on idle rows, `S/spec.md:57`):**
  - **Problem:** In `Edits in recording` (`S/compact-dark.png`), reserving a blank `28×28 px` trailing action slot on unselected rows (`Trim`, `Redaction 1`, `Blur 2`) makes their timestamps (`0:02.6–0:29.4`) sit `36 px` inset from the right border while the header's `Alt+← / →` hint aligns to the far right edge, creating an uneven right margin on idle rows.
  - **Concrete Qt 6 Widgets fix:** In `EditsLedgerRow::paintEvent()`, either align the header's `Alt+← / →` label to the same right column as the timestamp text (`rect().right() - Ui::scaled(40)`) or render a low-contrast `textMuted` (`35%` alpha) `↺`/`🗑` glyph on idle rows that brightens to full `text` contrast on hover/selection/focus.

- **`[low]` Item 3 (As little design as possible) / Item 6 (Aesthetic and thorough) — `open-light.png`, `edit-light.png`, `blur-light.png` (`3 px` Output Continuity Rail visibility in Light mode, `S/spec.md:89`):**
  - **Problem:** On unedited clips (`S/open-light.png`, `S/open-dark.png`), the `3 px` neutral rail (`borderStrong` at 40% alpha) reads as an unexplained extra hairline between the ruler and filmstrip; on edited clips in Light mode (`S/edit-light.png`, `S/blur-light.png`), the excluded-span segments (`35%` alpha) nearly vanish into the `#F5F5F2` background.
  - **Concrete Qt 6 Widgets fix:** In `FilmstripTimeline::paintEvent()`, draw the Output Continuity Rail only when `hasTrimOrCuts()` is true, and in Light mode increase excluded-span rail opacity from `35%` to `55%` `borderStrong` so kept (`#8F5B20` accent) vs. excluded spans contrast clearly.

---

### 3.2 Remaining Findings for Design R

- **`[high]` Item 2 (Understandable) / Item 5 (Honest) — `open-dark.png`, `open-light.png`, `export-dark.png`, `limit-compact-dark.png` (Band 5 unified Delivery Capsule `[MP4 · H.264 │ Destination · Sharing ▾]` placed left of `[Save a copy…]`, `R/spec.md:21, 106`):**
  - **Problem:** Merging format (`MP4 · H.264`) and upload destination (`Catbox · Shared link`) into a single button to the left of `[Save a copy…]` wraps both in an amber warning border when Catbox is over limit (`R/export-dark.png`, `R/limit-compact-dark.png`), falsely implying that local `Save a copy…` routes to Catbox or is blocked by Catbox's 200 MB limit. It also anchors the `384 px` popover over the center of the window (`R/export-dark.png`), occluding the middle of the filmstrip and Band 3.
  - **Concrete Qt 6 Widgets fix:** Split the unified capsule into two separate `QPushButton` triggers separated by the local-vs-upload vertical divider (`[🔊 System audio] [🎬 MP4 · H.264 ▾] [💾 Save a copy…] │ [Destination · Sharing ▾] [🔒 Encrypt] [↑ Upload]`), applying destination limit borders solely to the destination button on the upload side and anchoring `DeliveryPopover` above the right cluster.

- **`[high]` Item 5 (Honest) / Item 11 (Feedback and recovery) — `exporting-dark.png` (Band 5 indeterminate `Exporting MP4…` strip, `R/spec.md:102`):**
  - **Problem:** `R/exporting-dark.png` replaces the delivery controls with an indeterminate `Exporting MP4...` box that omits `progress.exportFraction` percentage progress and fails to state whether the active job is a local save (`Save a copy…`) or an upload preparation (`Upload`).
  - **Concrete Qt 6 Widgets fix:** Replace the generic `Ui::ActivityStrip` in `DeliveryFooter` with a determinate `ExportProgressBar` driven by `progress.exportFraction` (falling back to indeterminate only when `exportFraction < 0`) and bind its label to the active command: `tr("record.review.saving_copy_progress")` (`"Saving MP4 copy… 64%"`) vs. `tr("record.review.preparing_upload_progress")` (`"Preparing MP4 for %{destination}… 64%"`).

- **`[high]` Item 6 (Aesthetic and thorough) / Item 10 (Realism and communication) — `blur-light.png`, `edit-dark.png`, `edit-light.png` (Band 3 missing left vertical divider and clock/inspector collision, `R/spec.md:19, 69, 73`):**
  - **Problem:** `R/spec.md:19, 69` claims Band 3's contextual inspector is *"separated by quiet `1 px` cluster dividers"*, yet `R/edit-dark.png`, `R/edit-light.png`, and `R/blur-light.png` render no left divider. Furthermore, keeping the redundant word `"output"` in the edited clock (`0:13.0 / 0:20.3 output · source 0:22.1 🔇 Silent`) causes the left cluster to collide (`~4 px` gap) with `💧 Blur 2` in `R/blur-light.png`.
  - **Concrete Qt 6 Widgets fix:** Omit `"output"` from the edited clock string once `"· source"` is displayed (`0:13.0 / 0:20.3 · source 0:22.1`) and explicitly paint both left and right `1 px` `controlOutline` vertical dividers in `WorkbenchBar::paintEvent()` at `leftClusterRect.right() + Ui::scaled(6)` and `rightClusterRect.left() - Ui::scaled(6)`.

- **`[medium]` Item 6 (Aesthetic and thorough) — `edit-light.png`, `blur-light.png` (Band 4 Light-mode pale grey trim scrim clashing with dark cut scrim, `R/spec.md:95`):**
  - **Problem:** In `R/edit-light.png` and `R/blur-light.png`, the center cut (`0:13.0–0:19.5`) uses a dark translucent scrim (`rgba(20, 20, 20, 0.62)`), but the trimmed-off margins (`0:00–0:02.6` and `0:29.4–0:32.0`) use a chalky light grey fill (`~#8C8C8A`) that washes out dark video thumbnails and visually contradicts the dark cut scrim on the same filmstrip.
  - **Concrete Qt 6 Widgets fix:** In `FilmstripTimeline::paintTrimOverlays()`, replace the theme-dependent light wash with a theme-invariant translucent dark scrim (`QColor(18, 20, 23, 148)`) in both Dark and Light palettes.

- **`[medium]` Item 9 (Purpose over art) / Item 11 (Feedback and recovery) — `limit-compact-dark.png`, `compact-dark.png` (Band 1 unlabeled `[Select]` icon at `1100×700` and truncated `[Upload to Litterbox]` button, `R/spec.md:43, 50`):**
  - **Problem:** At `1100×700`, `R/compact-dark.png` collapses `[Select]` to an icon-only button despite `~420 px` of empty center space in Band 1, and `R/limit-compact-dark.png` drops `"instead"` from `[Upload to Litterbox]`, diverging from `recording.md:71` (`Upload to … instead`).
  - **Concrete Qt 6 Widgets fix:** Keep `[Select]` labeled at all standard and compact widths unless `StudioToolBar::resizeEvent()` measures an actual overlap with `centerPill_->sizeHint()` at enlarged text, and format the compact limit pill as `⚠ May be about 416 MB · Catbox max 200 MB` with the full canonical button label `[Upload to Litterbox instead]`.

- **`[medium]` Item 1 (Useful) / Item 10 (Realism and communication) — `edit-dark.png`, `edit-light.png`, `blur-light.png`, `compact-dark.png` (Read-only boundary timestamps and `Set` vs. `Here` spec contradiction, `R/spec.md:34 vs 78`):**
  - **Problem:** `R/spec.md:34` specifies `[⇤ | 0:08.2 | Set]` while `R/spec.md:78` and the PNGs render `Here`, and the timestamp compartment inside `BoundaryControl` is a flat read-only label that prevents typing or pasting an exact timestamp.
  - **Concrete Qt 6 Widgets fix:** Replace the center `QLabel` inside `BoundaryControl` with a wheel-safe inset `QLineEdit` (`Ui::paintRoundedBox` with `pal.well` fill) accepting `m:ss.s` input on `Enter` and reverting on `Esc`, and reconcile `spec.md:34` to `Here`.

- **`[medium]` Item 5 (Honest) / Item 6 (Aesthetic and thorough) — `blur-light.png`, `edit-dark.png`, `edit-light.png` (Blocky blur preview with top-edge bleed and 2-layer offset cover ring, `R/spec.md:62`):**
  - **Problem:** In `R/blur-light.png`, `Blur 2` renders with coarse horizontal downsampling bands and unblurred top-edge glyph fragments rather than the export Gaussian blur kernel, and the `1.5 px` outward-offset amber outline lacks an inner dark contrast ring.
  - **Concrete Qt 6 Widgets fix:** Composite `Blur` cover regions in `FrameView::paintCovers()` using the exact multi-pass box/Gaussian approximation matching FFmpeg's `gblur` export sigma, and draw a 3-layer flush ring strictly outside `maskRect` (`1 px` `#121212` inner + `2 px` `#E8B66D` middle + `1 px` `#121212` outer).

- **`[low]` Item 2 (Understandable) — `edit-dark.png`, `edit-light.png`, `blur-light.png`, `compact-dark.png` (Band 3 `🔇 Silent` abbreviation, `R/spec.md:74`):**
  - **Problem:** Shortening `🔇 Silent preview` to `🔇 Silent` when an edit is selected makes the indicator read like an audio mute state, conflicting with `[🔊 System audio]` in the footer.
  - **Concrete Qt 6 Widgets fix:** Use `🔇 Preview silent` in edited states (saving the same width as removing `"output"` from the edited clock while keeping the meaning unmistakable).
