# Video Review Window — Full-Width Screening Workbench

This specification defines a full-width, five-band screening workbench for the `putgd-record` review window (`ReviewWindow`, `src/record/`). It retires the permanent `280 px` right tutorial sidebar and double top header bar so the recorded video commands the window across desktop and compact viewports, Light and Dark themes, and `100%` through `150%` text scaling (`PUTGD_TEXT_SCALE=1.5`).

All visual chrome, palette roles, control states, copy, and layout contracts align with `docs/design/design-manifesto.md`, `docs/design/visual-language.md`, `docs/design/voice.md`, `docs/design/recording.md`, `docs/design/recording/overlay-and-review.md`, `docs/design/storage-providers.md`, and the live Qt 6.4.2+ Widgets codebase (`src/ui/Theme.h`, `src/ui/Ui.h`, `src/ui/Ui.cpp`, `src/ui/RoundedBox.h`, `src/record/`).

---

## 1. Architecture & Window Geometry

The review window uses a single top-to-bottom five-band `QVBoxLayout` with zero permanent sidebars and zero vertical stage jump (`Δy = 0 px`) across editing states, cover-lane growth, timeline zoom, `EditsRail` toggling, export progress, and delivery notices.

| Band | Qt Widget / Container | `1440×900 @ 1.0×` | `1100×700 @ 1.0×` | `1440×900 @ 1.5×` | `1100×700 @ 1.5×` | Purpose |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Band 1** | `Ui::WindowHeader(Density::Toolbar)` | `48 px` | `48 px` | `56 px` | `56 px` | Unified CSD toolbar + window chrome: 3 editing modes (`Select`, `Redact`, `Blur`), `Undo`/`Redo`, center `toolMessages_` (`blurBanner_`), `Fit · XX% \| 100%`, and minimize/maximize/close controls (`!customFrame()` fallback hides CSD buttons when `PUTGD_SYSTEM_DECORATIONS=1`). |
| **Band 2** | `Band2Host` (`QHBoxLayout`: `[EditsRail \| FrameView]`) | `556 px` | `366 px` | `483 px` | `291 px` | Full-width cinema stage (`c.well`) with optional left pillar-rail `EditsRail` (`304 px` @ `1.0×`, `424 px` @ `1.5×`), invariant top-left `QPoint(10, 10)` keyboard-focus HUD pill, and zero-shift bottom `StageNoticeTray` inside reserved `c.well` framing. |
| **Band 3** | `WorkbenchBar` (unified 2-row `QWidget`, `c.surface`) | `72 px` (`36+36`) | `72 px` (`36+36`) | `92 px` (`46+46`) | `92 px` (`46+46`) | Row 1: `[≡ Edits · N]`, `Play/Pause`, `Speed`, `Prev/Next frame`, truthful `clip`/`rec` clock, `Preview is silent` indicator, `Skim`, `Snap`, `Timeline zoom`. Row 2: contextual inspector (`Selected`, `Trim`, `Redaction`, `Blur`, `Cut`, placement prompt, or in-place determinate `Save a copy…` progress + `Cancel`). |
| **Band 4** | `FilmstripTimeline` (full-width invariant height) | `168 px` | `158 px` | `169 px` | `161 px` | Always `100%` window width (`Δx = 0 px` when `EditsRail` opens). Ruler (`recording time`), continuity rail, fixed-height filmstrip (`64 px` @ `1.0×`, `60 px` @ `1.5×`), 1–2 cover lanes (`+N` overflow chip), and zoom overview bar. |
| **Band 5** | `DeliveryFooter` (`reviewActions` direct container) | `56 px` (1 row, `10 px` inset) | `56 px` (1 row, `10 px` inset) | `100 px` (2 rows, `8 px` inset) | `100 px` (2 rows, `8 px` inset) | Output settings (`System audio`, `FormatBox`) and delivery actions (`Discard…`, `Not uploaded · ~size`, `Save a copy…`, destination trigger, `Encrypt`, `Upload`). Bottom inset stays `>= 8 px` on all states (`reviewFooterProblem()` compliant). |

### Measured `16:9` Stage Dimensions (1920×1080 Source)

| Viewport & Scale | Band 2 Height | Rendered `16:9` Video | `Fit` Label | `EditsRail` Open Video (`Δw × Δh`) | Notice Active (`Δy`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1440×900 @ 1.0×` | `556 px` | `894 × 504 px` | `Fit · 47%` | — | `0 px` (`0 px` overlap) |
| `1100×700 @ 1.0×` | `366 px` | `568 × 320 px` | `Fit · 30%` | `568 × 320 px` (`0 × 0 px`) | `0 px` (`0 px` overlap) |
| `1440×900 @ 1.5×` | `483 px` | `750 × 423 px` | `Fit · 39%` | `750 × 423 px` (`0 × 0 px`) | `0 px` (`0 px` overlap) |
| `1100×700 @ 1.5×` | `291 px` | `402 × 227 px` | `Fit · 21%` | — | `0 px` (`9 px` gap to 2-line alert) |

---

## 2. Band-by-Band Specification

### Band 1 — Unified `Ui::WindowHeader(Density::Toolbar)`
- **Unified CSD Chrome (`src/ui/Ui.cpp:2784–2889`):** `WindowHeader::customFrame()` returns `true` on both `xcb` and `wayland*` Linux sessions. Unifying the toolbar into `Ui::WindowHeader(Density::Toolbar)` (`48 px` @ `1.0×`, `56 px` @ `1.5×`) eliminates a second OS title bar while retaining `inspect()["header"]`, drag-to-move whitespace across the center strip, and `minimize` / `maximize` / `close` controls (`32×32 px` @ `1.0×`, `42×42 px` @ `1.5×`). Under `PUTGD_SYSTEM_DECORATIONS=1` (`!customFrame()`), the CSD buttons hide cleanly and Band 1 stays an identical toolbar.
- **Three Pure Mode Tools (`Select`, `Redact`, `Blur`):** Labels never collapse to icon-only at any width or scale (`0 px` pointer jump). `Cut` is retired from Band 1 because cutting acts on a timeline range selection and is directly surfaced in Band 3 Row 2 (`Selected → [✂ Cut]`) and via `C`; retiring it reclaims `+80 px` of center drag chrome and eliminates a permanently disabled header button at idle.
- **History Cluster:** `Undo` (`Ctrl+Z`) and `Redo` (`Ctrl+Shift+Z`) sit beside the mode cluster separated by a `1 px` `c.border` divider, truthfully disabled when empty.
- **Center `toolMessages_` Slot:** Hosts priority canvas tool warnings (`frameError_ > toolNote_ > blurBanner_`), such as `"Blurred text can sometimes be recovered. Use Redact for secrets."` on `c.warningSurface` when `Blur` is armed or selected. It never hosts keyboard-nudge hints.
- **Right Preview Zoom & Window Controls:** Authentic `Ui::SegmentTrack` (`Fit · XX%` | `100%`) with `c.textSecondary` inactive ink and fixed `24×2 px` `c.accent` active underline (unscaled at `150%` per `Ui.cpp:1148–1158`), followed by a `1 px` divider and CSD window buttons.

### Band 2 — `[EditsRail | FrameView]`, Invariant HUD Pill & Zero-Shift `StageNoticeTray`
- **Band 2 Left Pillar-Rail (`EditsRail`):**
  - Mounted beside `FrameView` inside `Band2Host` (`QHBoxLayout`), toggled from Band 3 Row 1 `[≡ Edits · N]` or the timeline `+N` overflow chip.
  - Opening `EditsRail` causes **`0 px` horizontal or vertical shift on `FilmstripTimeline`** (`Band 4` stays `100%` full width) and **`0 × 0 px` video shrink** on `16:9` viewports (`304 px` @ `1.0×` leaves `776 px >= 568 px` at `1100×700`; `424 px` @ `1.5×` leaves `996 px >= 750 px` at `1440×900`).
  - Header (`40 px` @ `1.0×`, `48 px` @ `1.5×`) shows `Edits (N)` and a scaled `[×]` close button (`32×32 px` @ `1.0×`, `42×42 px` @ `1.5×`, `Esc` closes).
  - Rows (`40 px` @ `1.0×`, `50 px` @ `1.5×`) follow chronological `(startUs, order)` matching `FilmstripTimeline::layoutCovers()` (`Trim`, then covers/cuts by start time). Every row reserves a fixed trailing action slot (`28 px` @ `1.0×`, `34 px` @ `1.5×`) so right-aligned tabular timestamps stay aligned (`Δx_span = 0 px`) when the selected row reveals `[Undo Restore]` or `[🗑 Remove]`. When `EditsRail` holds keyboard focus, the selected row paints `Ui::paintSelection(..., keyboardFocused=true)` (`1.5 px` `c.accent` focus ring + `3 px` left accent bar). All 5 rows fit at `1440×900 @ 150%` without scrolling.
- **Invariant Top-Left `FrameView` HUD Pill:**
  - Whenever a cover is selected and `FrameView` holds keyboard focus, `"Arrows move the box · Esc for frames"` paints at a fixed `QPoint(10, 10)` inside `FrameView` using `Theme::mediaScrim()` (`rgba(0, 0, 0, 150)`) and `Theme::onMedia()` (`#FFFFFF`, contrast `>= 10:1` over both Dark and Light wells).
  - Never migrates across Band 1 or Band 3; sits inside the left `c.well` letterbox gutter with `0 px` video overlap on all `16:9` viewports, and automatically hides when `EditsRail` holds keyboard focus.
- **WYSIWYG Stage Covers (`FrameView::paintEvent`):**
  - **Armed Placement (`placing`, `arm-blur`, `drag_ == Drag::None`):** `FrameView` switches to crosshair cursor and renders **no pre-drawn dashed box** (`ReviewWindow.cpp:642–673`). Existing committed covers keep paused `dualOutline` (`QColor(0,0,0,170)` outer halo + `QColor(255,255,255,235)` inner line, `16.8:1` on dark frames).
  - **Selected Covers:** Paint view-space `dualOutline` + `c.accent` ring and all **8 sharp `8×8 px` square handles** (`tl, tc, tr, ml, mr, bl, bc, br`) with `1.5 px` `c.bg` outer contrast halo (`tc`/`bc` stay visible on wide thin covers like `Redaction 1` where width `>= 128 px`, and stay visible when `EditsRail` is open so direct mouse drag remains immediate).
  - **Blur Covers:** Render pure Gaussian blur (`background: transparent`) with zero grey or tinted wash over pale/light frames (`blur-light.png`).
- **Zero-Shift `StageNoticeTray` (Non-Shifting Delivery Notices):**
  - Floats inside `FrameView`'s reserved bottom `c.well` margin (`42 px` @ `1.0×`, `54 px` @ `1440 @ 1.5×`, `62 px` @ `1100 @ 1.5×`), keeping `Band 2` height, `FrameView` rect, and `Band 3–5` positions strictly invariant (`Δy = 0 px`, `0 px` video overlap). At rest, the reserved margin is quiet `c.well` framing with zero empty chrome bar.
  - Supports three semantic tones with verbatim `record.toml` copy and left-packed recovery actions:
    1. **Warning (`c.warningSurface`):** Over-limit size refusal (`"This clip may be about 416 MB. Catbox accepts files up to 200 MB."` + `[Upload to Litterbox instead]`) and presigned split-encryption refusal (`"Encrypted, this recording uploads as a page with a data file beside it, which Shared review (presigned)'s links can't serve. Turn off Encrypt or choose another destination."` + `[Upload to Project archive instead]`).
    2. **Info (`c.surface`, `Ui::icon("info")`, per `ReviewWindow.cpp:2931–2932`):** Completed local-save receipt (`"Earlier copy saved: putgd-2026-12-10.mp4"` + `[Show in folder]` `[Copy path]` `[×]`) so editing inspectors in Band 3 Row 2 stay unobstructed.
    3. **Danger (`c.dangerSurface`):** Export failure (`"Couldn't save the MP4 copy because the encoder failed to start. Try again or use WebM (VP9)."` + `[Details…]` `[Try again]` `[×]`).

### Band 3 — Unified Two-Row `WorkbenchBar` (`72 px` @ `1.0×`, `92 px` @ `1.5×`)
Both rows share one calm `c.surface` background with a subtle `1 px` hairline divider (no alternating zebra stripes).
- **Row 1 (Transport, Timebase Clock & Timeline Controls):**
  - `[≡ Edits · N]` stays permanently anchored at `x = 12` (disabled when `N = 0` so `Play` never jumps horizontally when the first edit is made), followed by `Play/Pause`, `Speed (1× ▾)`, `Previous frame (,)`, and `Next frame (.)` (disabled at `0:00.0`).
  - **Live Timebase Clock (`ReviewWindow.cpp` contract):**
    - Unedited clip: `0:00.0 / 0:32.0 clip time`
    - Edited clip on kept frame: `0:07.8 / 0:20.3 clip · rec 0:10.4`
    - Playhead inside an excluded cut (`outputTimeUs == null`): `rec 0:15.2 · excluded · clip 0:20.3` (never fabricates an output timestamp).
  - **Permanent Silent-Preview Cue:** `· [muted-speaker] Preview is silent` stays visible across all viewports and `150%` scaling so muted playback is never confused with Band 5's output-audio checkbox.
  - **Right Controls:** `Skim` (`S`), `Snap` (`N`), and `Timeline zoom` (`Fit ▾` / `2× ▾`, `Ui::wheelSafe<QComboBox>()`).
- **Row 2 (Full-Width Contextual Inspector & In-Place Export Progress):**
  - **Idle:** Quiet `c.textMuted` whisper (`"Drag the filmstrip to select time · I/O trim · X redact · B blur"` or `"Select an edit on the timeline, or drag the filmstrip to select time"`).
  - **Time Selection (`select-time`):** `Selected  0:08.2 – 0:12.6 · 4.4 s  |  [✂ Cut]  [Redact]  [Blur]  Clear`
  - **Trim (`trim`):** `Trim  |  Starts → [0:02.6] [Set to playhead]  |  Ends → [0:29.4] [Set to playhead]  |  [Reset]` (`Starts →` stays active because the trim start is a kept frame; its `Set to playhead` is disabled when already at `0:02.6`).
  - **Redaction / Blur (`edit`, `blur`, `blur-compact`, `limit-compact`, `text-150*`):**
    - `Redaction 1` / `Blur 2` + `Ui::SegmentTrack` (`Redact` | `Blur`).
    - **Width-Adaptive `putgd::BlurRadius`:** Real unmodified inline `putgd::BlurRadius` (`Blur radius [16 | − | +] px`, `32×32 px` steppers @ `1.0×`, `40×40 px` steppers @ `1440×900 @ 1.5×`) everywhere it fits cleanly (`blur`, `blur-compact`, `limit-compact`, `text-150-blur`). Only at `1100×700 @ 1.5×` (`text-150-blur-compact`) does it fold to a labeled secondary `[Radius: 16 px ▾]` button opening a `Qt::Popup` hosting the full `putgd::BlurRadius` + slider.
    - **Unmodified `TimecodeEdit` (`87 px` @ `1.0×`, `118 px` @ `1.5×`)** on recessed `c.well` fill with `1 px` `c.controlOutline` (`>= 3.3:1` in Light and Dark), paired with active `Shows from →` / `Until →` seek links and `Set to playhead` buttons. At `1100×700 @ 1.5×` (`compactPlayhead`), the two `Set to playhead` buttons deterministically switch to `36×36 px` secondary icon buttons (`[→|]`, tooltip `"Set to playhead"`) so `TimecodeEdit` stays full width and `[🗑 Remove]` stays **always labeled** across every viewport and scale.
  - **Cut (`compact`, `text-150-cut-compact`):** `[✂] Cut · 6.5 s left out` (`· 6.5 s` at `1100×700 @ 1.5×`) + `[▶ Play across]` + plain `Starts` / `Ends` `TimecodeEdit` (`Starts` `Set to playhead` truthfully disabled when playhead is at/past cut end per `RecordSession.cpp:1015`) + `[Undo Restore]`.
  - **Armed Placement (`placing`, `arm-blur`):** Concise one-line instruction (`"Drag on the video, or press Enter, to place a redaction / blur"`), selected range, `[Switch to Redact]` (for Blur), and `[Cancel]`.
  - **In-Place Local Export Progress (`exporting`):** `"Saving MP4 copy…"` + borderless `CE_ProgressBar` (`c.surfaceRaised` groove, `c.text` fill, `64%`) + non-destructive `[Cancel]`.

### Band 4 — Full-Width Invariant `FilmstripTimeline`
- **Zero Shift:** Always `100%` window width (`Δx = 0 px` when `EditsRail` opens) and fixed height keyed solely by `(windowHeight <= 720, textScale)` (`168 / 158 / 169 / 161 px`), so toggling edits, cover lanes, or zoom never jumps thumbnails (`64 px` @ `1.0×`, `60 px` @ `1.5×`).
- **Ruler:** Clear timestamp ticks with flush-right end duration (`0:32`, `3:14`, `0:20`) and `"recording time"` positioned `50 px` (`62 px` @ `1.5×`) to its left with zero text collision.
- **Empty Cover Track:** Renders a calm `1 px` dashed `c.border` rounded-box dock reading `"No covers yet"` when `0` covers exist.
- **Cut Span & Selected Cut Grips (`FilmstripTimeline.cpp:1399`):** Diagonal hatched exclusion band with a borderless rounded pill `"Cut · 6.5 s"` (`"Cut · 15.0 s"` on long clips). When selected, both left and right Cut edge grips (`10×26 px` `c.bg` contrast halo + `8×24 px` `c.accent` bar) paint **above** the playhead line (`z-order > playhead`) so an edge under the playhead remains visible and draggable.
- **Multi-Lane Overlap & Zoom (`zoomed-lanes`, `text-150-zoomed-lanes`):** Strict first-fit-by-start packing (`Redaction 1` lane 1, `Blur 2` lane 2, `[+1]` overflow chip for `Redaction 3` opening `EditsRail`) above the `10 px` zoom overview bar with thumb and playhead tick.

### Band 5 — `DeliveryFooter` & Provider Contracts
- **Strict Layout Contract (`tests/fixtures/ReviewLayout.h:17–60`):** Direct child `reviewActions` leaves with bottom inset `10 px` (`1.0×`, single `56 px` row) and `8 px` (`1.5×`, two-row `100 px` layout: Row 1 `Not uploaded · ~size` + `System audio` + `FormatBox`; Row 2 `Discard…` + `Save a copy…` + destination trigger + `Encrypt` + `Upload`).
- **Output Audio Checkbox:** Native `Ui::Style` `QCheckBox` (`PE_IndicatorCheckBox`) reflecting real recorded tracks (`System audio`, `Microphone`, or `System audio and microphone`), never a pill button.
- **`FormatBox` Contract (`src/record/FormatBox.h:18–99`):**
  - Closed trigger displays `FormatPurposeRole` (`"Compatible video"`) with **no leading icon** and `Ui::wheelSafe` protection.
  - Popup `FormatDelegate` renders plain two-line rows (`FormatTitleRole` + verbatim `record.toml:549–567` tradeoffs) with **no selection dot, no `22 px` icon gutter, and no synthetic separator**:
    - `Compatible video — MP4 (H.264)` / `Recommended for browser sharing`
    - `Smaller video — MP4 (H.265)` / `Smaller files · Limited browser compatibility`
    - `Browser video — WebM (VP9)` / `Browser playback · Older Safari unsupported`
    - `Animated GIF` / `Silent animation · Larger files`
    - `Animated WebP — silent` / `Silent animation · Smaller than GIF`
  - Real animation caps remain `60 s / 1280 px` per `RecordingModel.h:96`.
- **Destination Controls & Provider Honesty (`docs/design/storage-providers.md`, `ReviewWindow.cpp:1303–1346`):**
  - When the clip fits the configured destination, `uploadDestinationMenu` renders as a borderless transparent `autoRaise`/`quiet` `QToolButton` (`"Project archive · Shared link ▾"`) opening the read-only destination summary popup (no synthetic Settings link).
  - When the clip exceeds a destination limit or triggers a refusal, `uploadDestinationChoice` (`Ui::choiceBox()`, `c.controlOutline`, no leading icon) replaces it and opens plain `"<label> · <sharingName>"` rows (`Up to 200 MB · Over limit`, `Up to 1 GB · Fits`, `Fits`) with no selection dot or gutter.
  - `Encrypt` is **hidden** when Catbox or Litterbox is selected (`#2145`, `storage-providers.md`), shown as secondary (`lockOpen`) when off, and `uiAccentWhenOn` (`c.accentOnFill`, `c.accentOnBorder`) when on.
- **Exact `Ui::setLocked()` vs. Plain Disabled Scope (`src/ui/Ui.cpp:157–162, 241–247`):**
  - During local `Save a copy…` (`exporting-dark.png`), **only** `System audio` (`QCheckBox`: `c.textMuted` box fill/stroke + `c.bg` tick) and `FormatBox` (`c.borderStrong`, `c.textMuted`, chevron hidden) enter `Ui::setLocked()`.
  - Every other control (`Encrypt`, `uploadDestinationMenu`, `Discard…`, `Save a copy…`, `Upload`, Band 1 `Select`/`Fit|100%`, Band 3 `Edits`/`Play`/`Speed`/`Skim`/`Snap`/`Fit ▾`) enters plain Qt disabled (`c.textDisabled`, preserving disabled chevrons).

---

## 3. Token & Palette Grounding (`src/ui/Theme.h`)

Every surface, border, and ink role maps directly to `Theme::Palette` tokens (all rounded fills, outlines, and clips drawn via `Ui::paintRoundedBox` / `Ui::roundedClip` / `Ui::roundedPath`):

| Role | Dark Token | Light Token | Usage |
| :--- | :---: | :---: | :--- |
| Window chrome / header / footer / timeline | `bg` `#1A1A1A` | `bg` `#FFFFFF` | Band 1, Band 4, Band 5 |
| Stage letterbox / recessed inputs | `well` `#121212` | `well` `#EDEDEA` | Band 2 stage, `TimecodeEdit`, `BlurRadius` |
| Unified workbench / `EditsRail` / info notice | `surface` `#202020` | `surface` `#F5F5F2` | Band 3 (`WorkbenchBar`), `EditsRail`, Info notice |
| Buttons / popups / progress groove | `surfaceRaised` `#282828` | `surfaceRaised` `#FFFFFF` | Secondary buttons, `FormatBox`, popups, progress track |
| Primary / secondary / muted / disabled ink | `#EFEFEF` / `#B4B4B4` / `#9E9E9E` / `#5E5E5E` | `#1C1C1B` / `#5A5A57` / `#666662` / `#A8A8A4` | Labels, metadata, `setLocked` (`textMuted`), disabled (`textDisabled`) |
| Selection / focus / active accent | `accent` `#E8B66D` (`onAccent` `#121212`) | `accent` `#8F5B20` (`onAccent` `#FFFFFF`) | `SegmentTrack` underline, handles, trim/cut grips, `EditsRail` focus ring |
| Canvas HUD scrim | `mediaScrim` `rgba(0,0,0,0.588)` / `onMedia` `#FFFFFF` | `mediaScrim` `rgba(0,0,0,0.588)` / `onMedia` `#FFFFFF` | Fixed `QPoint(10, 10)` `FrameView` keyboard-focus pill |
| Warning / danger notice surfaces | `warningSurface` `#2B2316` / `dangerSurface` `#2E1B1A` | `warningSurface` `#F6EFE2` / `dangerSurface` `#F9EAE8` | `blurBanner_`, `StageNoticeTray` refusals and export errors |

---

## 4. Codebase & Catalog Implementation Delta

### String Catalog (`src/strings/en/record.toml`)
- **Reused verbatim (already in `record.toml`):** `upload_to_label_instead` (`"Upload to {label} instead"`), `blurred_text_warning`, `preview_is_silent`, `format_*` two-line descriptions (`record.toml:549–567`), presigned split-encryption refusal (`record.toml:1620`), `earlier_copy_saved`, `show_in_folder`, `copy_path`, `set_to_playhead`, `play_across`, `restore`, `arrows_move_box_esc_frames`.
- **New keys required only for genuinely new strings:**
  - `edits_button_count = "Edits · {count}"`
  - `edits_rail_title = "Edits ({count})"`
  - `edits_rail_close_tooltip = "Close edits list (Esc)"`
  - `no_covers_yet = "No covers yet"`
  - `workbench_idle_shortcuts = "Drag the filmstrip to select time · I/O trim · X redact · B blur"`
  - `workbench_idle_select = "Select an edit on the timeline, or drag the filmstrip to select time"`
  - `radius_compact_button = "Radius: {px} px"`
  - `saving_format_copy_progress = "Saving {format} copy…"`
  - `cancel_export = "Cancel"`
  - `cancel_export_tooltip = "Cancel export (keeps recording)"`

### Non-Destructive Export Cancellation Contract
- `ReviewWindow` emits `cancelExportRequested()` from Band 3 Row 2's `[Cancel]` button during local `Save a copy…`.
- `RecordSession::onCancelExport()` (`src/record/RecordSession.cpp:1080`) triggers `exportCancel_->store(true)` and invokes `RecordingService::cancelExport()` (`src/record/RecordingService.cpp:1176`), which aborts the active transcode cleanly, deletes the partial destination file, preserves the source recording and edit plan (`RecordingModel.cpp:196–221`), clears `Ui::setLocked()` on `System audio` and `FormatBox`, and returns Band 3 Row 2 to the prior inspector/idle state.

---

## 5. Rendered States Included (26 PNGs)

| File | Viewport | Scale | Theme | Verified Scenario |
| :--- | :---: | :---: | :---: | :--- |
| `open-dark.png` / `open-light.png` | `1440×900` | `100%` | Dark / Light | Unedited open state, `WindowHeader` CSD chrome, `No covers yet` dock, `clip time` clock, `10 px` footer inset |
| `select-time-dark.png` | `1440×900` | `100%` | Dark | Range selection on filmstrip + Band 3 Row 2 `Selected` inspector (`Cut`, `Redact`, `Blur`, `Clear`) |
| `trim-dark.png` | `1440×900` | `100%` | Dark | Trim selection frame + Band 3 Row 2 `Trim` inspector (`Starts →`, `Ends →`, `Reset`) |
| `edit-dark.png` / `edit-light.png` | `1440×900` | `100%` | Dark / Light | Selected `Redaction 1` with 8 square `8×8 px` handles, fixed `QPoint(10, 10)` HUD pill, `Encrypt` on |
| `placing-dark.png` / `arm-blur-dark.png` | `1440×900` | `100%` | Dark | Armed placement (`drag_ == Drag::None`): crosshair cursor, zero pre-drawn box, committed `dualOutline`, blur warning |
| `blur-light.png` / `blur-compact-light.png` | `1440×900` / `1100×700` | `100%` | Light | Pure transparent blur over pale frame, inline `putgd::BlurRadius`, `blurBanner_` + fixed HUD pill |
| `export-dark.png` / `export-light.png` | `1440×900` | `100%` | Dark / Light | Catbox `200 MB` refusal in zero-shift `StageNoticeTray` + `uploadDestinationChoice` popup (`Encrypt` hidden per `#2145`) |
| `format-dark.png` | `1440×900` | `100%` | Dark | `FormatBox` closed `"Compatible video"` + authentic two-line `FormatDelegate` popup |
| `limit-compact-dark.png` | `1100×700` | `100%` | Dark | Simultaneous Band 1 `blurBanner_`, inline `putgd::BlurRadius`, fixed HUD pill, and zero-shift `StageNoticeTray` |
| `exporting-dark.png` | `1440×900` | `100%` | Dark | In-place borderless `CE_ProgressBar` (`64%`) + `[Cancel]`; `Ui::setLocked()` ONLY on `System audio` and `FormatBox` |
| `saved-audio-off-dark.png` | `1440×900` | `100%` | Dark | Neutral `Info` `StageNoticeTray` receipt, unchecked `System audio`, truthful `rec 0:15.2 · excluded · clip 0:20.3` |
| `error-dark.png` | `1440×900` | `100%` | Dark | `Danger` `StageNoticeTray` export failure with `[Details…]`, `[Try again]`, and `[×]` |
| `compact-dark.png` | `1100×700` | `100%` | Dark | Band 2 `EditsRail` (`304 px`, `0×0 px` video shrink, `0 px` timeline shift), `Cut` focus ring, cut grips painted above playhead |
| `zoomed-lanes-dark.png` | `1440×900` | `100%` | Dark | `2×` timeline zoom, 2 cover lanes + `[+1]`, 3 active stage covers, presigned split-encryption refusal in `StageNoticeTray` |
| `text-150-dark.png` | `1440×900` | `150%` | Dark | `PUTGD_TEXT_SCALE=1.5` full desktop layout, `Redaction 1` inspector, 2-row `100 px` footer (`8 px` inset) |
| `text-150-blur-dark.png` | `1440×900` | `150%` | Dark | Full inline `putgd::BlurRadius` (`40×40 px` steppers) + labeled `Set to playhead` + labeled `Remove` at `150%` |
| `text-150-compact-dark.png` | `1100×700` | `150%` | Dark | Compact `150%` `Redaction 1` with unmodified `118 px` `TimecodeEdit`, `36×36 px` playhead-snap icons, labeled `Remove` |
| `text-150-blur-compact-dark.png` | `1100×700` | `150%` | Dark | Compact `150%` `Blur 2` with `[Radius: 16 px ▾]` + playhead-snap icons + labeled `Remove` + wrapped `blurBanner_` |
| `text-150-cut-compact-dark.png` | `1100×700` | `150%` | Dark | Compact `150%` `Cut` inspector + cut grips painted above playhead |
| `text-150-zoomed-lanes-dark.png` | `1440×900` | `150%` | Dark | Band 2 `EditsRail` (`424 px`, all 5 `50 px` rows visible without scroll, `0×0 px` video shrink, `0 px` timeline shift) |
| `text-150-limit-compact-dark.png` | `1100×700` | `150%` | Dark | Worst-case `1100×700 @ 150%` presigned split-encryption refusal with `9 px` gap to video (`0 px` overlap, `0 px` shift) |
