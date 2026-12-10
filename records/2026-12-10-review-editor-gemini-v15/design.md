# Review Window — Screening Workbench Specification

A desktop video-review window for screening, trimming, cutting, redacting, blurring, saving a local copy, and explicitly uploading a screen recording. Built on Qt 6.4.2+ Widgets using the existing `Theme::Palette` (`src/ui/Theme.h`), `Ui::Style` (`src/ui/Ui.cpp`), `IconArt`, `Ui::paintRoundedBox` / `Ui::roundedClip` (`src/ui/RoundedBox.h`), `putgd::BlurRadius` (`src/ui/BlurRadius.h`), `FormatBox` (`src/record/FormatBox.h`), and `FilmstripTimeline` (`src/record/FilmstripTimeline.cpp`).

## 1. Architecture & Layout Budgets

Retiring the permanent `280 px` right tutorial sidebar (`ReviewPanel`) and the duplicate `!customFrame()` `40 px` `reviewTitle` row (`ReviewWindow.cpp:1004–1009`) gives the full window width to the video stage (`FrameView`) and filmstrip (`FilmstripTimeline`). `Ui::WindowHeader::install(this, frame, nullptr, Ui::WindowHeader::Density::Compact)` stays installed so GNOME/Mutter Wayland keeps put.gd's themed client-side frame (never falling back to Qt's unthemed Bradient frame) and `inspect()["header"]` remains intact; on SSD desktops (`!customFrame()`, X11 / KDE / Cinnamon), the native desktop title bar carries `"Review recording — put.gd"` and the client area starts directly at Band 1 (`y = 0`).

### Vertical Band Stack

| Band | Widget | `1.0×` Height | `150%` Height (`PUTGD_TEXT_SCALE=1.5`) | Role & Behavior |
| --- | --- | ---: | ---: | --- |
| **Band 1** | `CanvasToolBar` | `48 px` | `56 px` (`uiDensity="compact"` `42 px` buttons) | Labeled tools (`Select`, non-checkable `Cut`, `Redact`, `Blur`), `Undo`/`Redo`, center priority message slot, right `Ui::SegmentTrack` (`Fit · N% \| 100%`). Tools stay labeled across all widths (`0 px` jump). |
| **Band 2** | `FrameView` | Flexible (`542 px` @ `1440×900`; `342–380 px` @ `1100×700`) | Flexible (`460 px` @ `1440×900`; `308 px` @ `1100×700`; `256 px` w/ Band 4.5) | Full-width `16:9` screening stage on `c.well` (`#121212` dark / `#EDEDEA` light). `0 px` vertical shift across editing, cover lanes, drawer, zoom, and local export progress at `1440×900`. Cover boxes, paused `dualOutline`, and `8×8 px` resize handles paint in unscaled view-space pixels over `FrameView::imageRect()`. |
| **Band 3** | `WorkbenchBar` | `80 px` (`40 px` Row 1 + `40 px` Row 2) | `94 px` (`46 px` Row 1 + `48 px` Row 2) | Unified 2-row deck directly above the filmstrip. Row 1: permanently mounted `[Edits · N]` (`Δx = 0 px`), `32×32 px` (`40×40 px` @ `150%`) `Play` and frame-step buttons, `Speed`, `Output` / `Source` timebase, `Preview is silent`, right-aligned `Skim`, `Snap`, `[Fit ▾]`/`[2× ▾]` zoom menu. Row 2: single contextual inspector (idle hint, Time Selection, Trim, Cover, Cut, Placement, or live local-save export progress + `[Cancel]`). |
| **Band 4** | `TimelineDeck` | `174 px` (`136 px` at `1100×700` unzoomed 1-lane w/ drawer closed) | `184 px` (`136 px` at `1100×700` unzoomed 1-lane w/ drawer closed) | Fixed-height filmstrip container hosting left-docked `EditsDrawer` (reflows timeline beside it rather than overlaying `0:00–0:07`) and `FilmstripTimeline` (fixed `64 px` @ `1.0×` / `60 px` @ `150%` thumbnail strip, up to 2 cover lanes + `[+N]` overflow chip, `6 px`-gapped overview scrollbar when zoomed). On compact window heights (`height <= 720 px`), unused second-lane/overview space collapses when unzoomed and `<= 1` cover lane is visible, reclaiming `+38–48 px` for `FrameView`. |
| **Band 4.5** | `DeliveryNoticeStrip` | `0 px` (hidden) or `42 px` | `0 px` (hidden) or `52 px` (inline wrapped) | Dedicated delivery/status rail immediately above Band 5 for `uploadNotice_`, over-limit warnings, split-encryption refusal, export errors, H.265 / GIF / WebP advisories, `frameError_` (`[Retry preview]` when too wide for Band 1), and completed local-copy receipts (`Saved …` in `c.successSurface` or stale `Earlier copy saved: …` in neutral `c.surface`). Never collides with Band 1 canvas warnings or Band 3 Row 2 inspectors. |
| **Band 5** | `DeliveryFooter` | `56 px` (`9–10 px` bottom inset around `36 px` controls) | `106 px` (2 rows, `9 px` bottom inset around `42 px` rows + `4 px` gap) | Passes `reviewFooterProblem()` (`inset >= 8 px`) on all 25 states (`9 px` measured). Separates `Discard…` + status/size readout from output settings (`Audio` `QCheckBox`, `FormatBox`) and delivery actions (`Save a copy…`, `uploadDestinationMenu` / `uploadDestinationChoice`, `Encrypt`, primary `Upload`). |

### Measured Stage, Video & Footer Geometry (1920×1080 Recording, SSD Frame)

| Viewport & State | Band 1 | Band 2 (`FrameView`) | Rendered Video (`16:9`) | `Fit` Readout | Footer Inset |
| --- | ---: | ---: | ---: | ---: | ---: |
| `1440×900 @ 1.0×` (open / edit / exporting) | `48 px` | `542 px` | `938×528 px` | `Fit · 49%` | `9 px` |
| `1440×900 @ 1.0×` + Band 4.5 (`42 px`) | `48 px` | `500 px` | `862×486 px` | `Fit · 45%` | `9 px` |
| `1100×700 @ 1.0×` (compact w/ drawer open) | `48 px` | `342 px` | `588×332 px` | `Fit · 31%` | `9 px` |
| `1100×700 @ 1.0×` (blur-compact, 1-lane compact) | `48 px` | `380 px` | `656×370 px` | `Fit · 34%` | `9 px` |
| `1100×700 @ 1.0×` + Band 4.5 (`limit-compact`) | `48 px` | `338 px` | `582×328 px` | `Fit · 30%` | `9 px` |
| `1440×900 @ 150%` (edit / zoomed-lanes) | `56 px` | `460 px` | `802×452 px` | `Fit · 42%` | `9 px` |
| `1100×700 @ 150%` (compact / blur / cut) | `56 px` | `308 px` | `532×300 px` | `Fit · 28%` | `9 px` |
| `1100×700 @ 150%` + Band 4.5 (`52 px` wrapped) | `56 px` | `256 px` | `440×248 px` | `Fit · 23%` | `9 px` |

`placeFooter()` wraps Band 5 dynamically by measured horizontal width (always wrapping cleanly to the 2-row `106 px` layout at `150%`, where a single row exceeds `1440 px`, and wrapping cleanly at `1100×700 @ 1.0×` if `"System audio and microphone"` plus a long destination name exceeds the single-row width).

---

## 2. Visual Language & Exact `Theme::Palette` / Qt 6 Fidelity

Every color derives strictly from `putgd::Theme::Palette` (`src/ui/Theme.h:14–31`) and `Ui::mix()` (`src/ui/Ui.cpp`). All rounded fills, borders, and clips use `Ui::paintRoundedBox`, `Ui::roundedClip`, or `Ui::roundedPath` (`src/ui/RoundedBox.h`); wheel-prone controls use `Ui::choiceBox()` or `Ui::wheelSafe<T>()`.

### Exact Token Mapping (`Theme::Palette`)

1. **Primary CTA (`Upload`, or `Save a copy…` in `local-only` mode):** `c.primary` fill, `c.primaryHover` hover, `c.onAccent` ink. Disabled when upload is refused by destination rules or while cover placement or local export is active.
2. **Editable Inputs (`TimecodeEdit : QLineEdit`, `putgd::BlurRadius` spinbox):** `Ui::Style::field()` — `c.surfaceRaised` fill with `1 px` `c.controlOutline` (`3.54:1` light / `4.1:1` dark) and tabular `IBMPlexMono`. `TimecodeEdit` reserves width for `"000:00.0"` (`82 px` @ `1.0×`, `98 px` @ `150%`; `80 px` in compact `150%` Blur) so timestamps `>= 10:00.0` never clip.
3. **Interactive Controls & Popups:**
   - Standard secondary buttons (`Save a copy…`, `Set to playhead`, `Play across`, `Restore`, `Cancel`, `Encrypt` OFF, Band 4.5 recovery buttons, `[Radius: 16 px ▾]` `QToolButton` at `150%` compact): `c.surfaceRaised` fill with `1 px` `Ui::mix(c.border, c.borderStrong, 0.35)` (dark) / `c.border` (light).
   - `QComboBox` choices (`FormatBox`, `uploadDestinationChoice`, `[Fit ▾]` timeline zoom): `Ui::choiceBox()` with `1 px` `c.controlOutline`.
   - `uploadDestinationMenu` (`QToolButton`, normal state when the clip fits its configured destination): `c.bg` fill with `1 px` `Ui::mix(c.border, c.borderStrong, 0.35)` (dark) / `c.border` (light), visually distinct from `QComboBox` switchers and retaining `ReviewWindow.cpp:127–128` name-only elision so `"· Shared link"` / `"· Private upload"` never truncates (`ReviewLayout.h:51–59`).
   - Quiet utility / tool buttons (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`, `Edits · N`, `Skim`, `Snap`, `Remove`, `Discard…`): borderless at rest, `c.selected` fill + `1 px` border when checked/active.
   - Seek links (`Shows from →`, `Until →` on covers; `Starts →`, `Ends →` on Trim): `c.link` ink (`>= 4.5:1` AA in both themes), enabled whenever the boundary lies in kept output (`ReviewPanel.cpp:853–858`), disabled only when `"Excluded from output"`.
   - Segmented mode switches (`Fit · N% | 100%` in Band 1, `Redact | Blur` in Band 3): genuine `Ui::SegmentTrack` (`24×2 px` `c.accent` underline on the active segment, muted during `Ui::setLocked()`).
   - Output audio toggle: native `QCheckBox` (`System audio`, `Microphone`, or `System audio and microphone`). Disabled and unchecked for `Animated GIF` / `Animated WebP`; hidden for silent captures.
   - `Encrypt` toggle: `uiAccentWhenOn` (`Ui::mix(c.surfaceRaised, c.accent, 0.22)` fill, `c.link` / `c.text` ink, `1 px` `Ui::mix(c.borderStrong, c.accent, 0.70)` stroke) with closed lock when ON; `secondary` with open lock when OFF; hidden entirely on destinations without client-side encryption (`#2145`, e.g., Catbox / Litterbox).
4. **Read-Only Metadata & `Ui::setLocked()` (`Ui.h:83–90`, `Ui.cpp:155–162`):**
   - Read-only text (`Output` / `Source` clock, `Preview is silent` with `Ui::chromeIcon("muted-speaker")`, `Not uploaded · ~14.2 MB`, `recording time` at full `c.textMuted` `5.75:1` AA light, `No covers yet`): borderless text.
   - During local `Save a copy…` (`exporting-dark.png`): `Ui::setLocked()` (`c.textMuted` ink, `1 px` `c.borderStrong`, no dropdown chevrons) marks ONLY active local-export settings (`Select`, `1×`, `Fit · 49%`, `Skim`, `Snap`, `Fit`, `System audio`, `MP4 (H.264)`). All unavailable actions — **including `uploadDestinationMenu` (`Project archive · Shared link`)**, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`, `Edits · 4`, `Play`, frame steppers, `Discard…`, `Save a copy…`, `Encrypt`, and `Upload` — render disabled in `c.textDisabled`, because destination is not an active setting of a local copy save.

---

## 3. Contextual Editing, Timebases & Timeline Contracts

### Band 1 Center Priority Stack (`toolMessages_`) & Arrow-Key Mode Visibility

Band 1's center slot displays at most one non-shifting message in strict priority order:
1. `frameError_` (short decode failure; if `frameError_` + `[Retry preview]` exceeds Band 1's center slot at compact/`150%` widths, it promotes cleanly into Band 4.5 so it never truncates)
2. `toolNote_` (transient placement/tool note)
3. `blurBanner_` (`"Blurred text can sometimes be recovered. Use Redact for secrets."` in `c.warningSurface` whenever Blur is armed or selected)
4. `arrowsClaimedCue` (`"Arrows move the box · Esc for frames"`) — shown in Band 3 Row 2's right edge at `1440×900` (`edit`, `blur`, `text-150`), promoted to Band 1's center slot at `1100×700 @ 150%` Redact (`text-150-compact`, `text-150-limit-compact`), and shown in Band 3 Row 1's center-right spacer when `blurBanner_` occupies Band 1 at `1100×700 @ 1.0×` (`blur-compact-light`, `limit-compact-dark`). When `EditsDrawer` holds keyboard focus (`text-150-zoomed-lanes-dark.png`), `arrowsClaimed_` is `false` and box-nudge handles are suppressed on the canvas so there is zero mode ambiguity.

### Band 3 Row 1 & Row 2

- **`[Edits · N]`** stays mounted at `x = 12` (disabled when `N = 0`, enabled for `N >= 1`) so `Play` shifts `0 px` on the first edit.
- **Playhead & Timebase:** `Output <out> / <outTotal>` (`IBMPlexMono`), appending `· Source <src>` once trimmed or cut (and `· excluded` in `c.warning` when inside a cut/trimmed span), followed by `Ui::chromeIcon("muted-speaker")` + `"Preview is silent"`.
- **Contextual Row 2 Modes (`0 px` height change):**
  - **Idle (`0` edits):** `"Drag the filmstrip to select time · I/O trim · X redact · B blur"`
  - **Idle (`>= 1` edit):** `"Select an edit on the timeline, or drag the filmstrip to select time"`
  - **Time Selection (`select-time-dark.png`):** `Selected 0:08.2 – 0:12.6 · 4.4 s` + immediate `[Cut]`, `[Redact]`, `[Blur]`, `[Clear]` (Band 1's `Cut` remains enabled as the global toolbar/shortcut mirror).
  - **Trim (`trim-dark.png`):** `Trim` + `Starts → [0:02.6] [Set to playhead]` + `Ends → [0:29.4] [Set to playhead]` + `[trim-reset Reset]`.
  - **Cover (`edit-*`, `blur-*`, `text-150-*`):** Name (`Redaction 1` / `Blur 2`) + `Ui::SegmentTrack` `[Redact | Blur]` + verbatim `record.toml:2963–2967` seek links **`Shows from →`** / **`Until →`** + `TimecodeEdit` + verbatim **`Set to playhead`** + `[Remove]` (labeled everywhere except `1100×700 @ 150%` Blur, where it uses a full `40×40 px` `c-icon` button with a `20×20 px` scaled glyph).
    - **Blur Radius:** At `1.0×` (`1440×900` and `1100×700`), renders unmodified `putgd::BlurRadius` (`32×32 px` steppers passing `checkSteppers()`, joined `px` suffix). At `1440×900 @ 150%`, `48 px` Row 2 accommodates inline `putgd::BlurRadius` or the popup; at `1100×700 @ 150%`, folds into a `secondary` `QToolButton` (`[Radius: 16 px ▾]`) that opens a flat `Qt::Popup` hosting the full `putgd::BlurRadius` spinbox and linked `QSlider`.
  - **Cut (`compact-dark.png`, `text-150-cut-compact-dark.png`):** `[cut] Cut · 6.5 s left out` (`· 6.5 s` at `1100×700 @ 150%`) + `[Play across]` + `Starts [0:13.0] [Set to playhead]` + `Ends [0:19.5] [Set to playhead]` + `[undo Restore]`. Enforces `RecordSession.cpp:1015` (no zero-length cuts): at playhead `0:19.5`, `Starts [Set to playhead]` disables while `Ends [Set to playhead]` stays enabled for 1-frame extension.
  - **Cover Placement (`placing-dark.png`, `arm-blur-dark.png`):** `"Drag on the video, or press Enter, to place a redaction"` / `"…a blur"` + span + `[Switch to Redact]` (when arming Blur) + `[Cancel]`.
  - **Active Local Export (`exporting-dark.png`):** Strictly for **`Save a copy…`** (`"Saving MP4 copy…"`) — **`Upload` closes the review window immediately** to background tray progress (`RecordingService`). Renders native `CE_ProgressBar` (`8 px` `c.surfaceRaised` groove, `c.text` fill) + percentage + safe `[Cancel]` button.

### Band 4 (`TimelineDeck` & `EditsDrawer`)

- **Fixed-Height Filmstrip & View-Space Covers:** Thumbnail strip stays `64 px` (`1.0×`) / `60 px` (`150%`). Empty cover lanes read `"No covers yet"`. Idle cover bars use `1 px` `c.controlOutline` (`>= 3.54:1` light / `4.1:1` dark). On `FrameView`, unselected active covers paint `1 px` `dualOutline` (`16.8:1` on dark frames), and selected covers paint `8×8 px` (`7×7 px` corner + `5×11 px` side pills on thin single-line covers) handles in unscaled view-space pixels so handles remain legible at `Fit · 23%–28%`.
- **Cover Order & `EditsDrawer`:** `FilmstripTimeline::layoutCovers()` packs lanes first-fit-by-start (`Redaction 1` `0:08.2` → Lane 1; `Blur 2` `0:09.0` → Lane 2; `Redaction 3` `0:09.4` → `[+1]`), matching `EditsDrawer`'s `(start, order)` list (`Trim`, `Redaction 1`, `Blur 2`, `Redaction 3`, `Cut`). `EditsDrawer` reflows `FilmstripTimeline` beside it (`268 px` @ `1.0×`, `384 px` @ `150%`), labels its header `"Edits (N)"` with a `28×28 px` `[×]` close button (never overriding global `↑/↓` `stepEditPoint` at `ReviewWindow.cpp:4223–4224`; `↑/↓` navigates drawer rows only while the drawer list holds keyboard focus, and `Esc` closes the drawer), and renders `36 px` rows at `150%` with a visible non-transient `Ui::Style` `CC_ScrollBar` thumb (`SH_ScrollBar_Transient = 0`).

---

## 4. Delivery Menus, Multi-Banner Routing & Footer States

- **`FormatBox` (`format-dark.png`):** Exact `FormatBox.h:18–98` two-line `FormatDelegate` (`title` in `c.text`, `tradeoff` in `c.textSecondary`) with verbatim `record.toml:549–567` strings (`Recommended for browser sharing`, `Smaller files · Limited browser compatibility`, `Browser playback · Older Safari unsupported`, `Silent animation · Larger files`, `Silent animation · Smaller than GIF`) and closed `FormatPurposeRole` text (`MP4 (H.264)`, compacting to `H.264` if narrow).
- **`uploadDestinationMenu` vs `uploadDestinationChoice` (`ReviewLayout.h:40–60`):**
  - **Normal (fits configured destination):** `uploadDestinationMenu` (`QToolButton`, name-only elision preserving `Shared link` / `Private upload`, opening read-only destination info + Settings link).
  - **Over-limit or encryption refusal (`export-*`, `limit-compact-dark`, `zoomed-lanes-dark`, `text-150-limit-compact-dark`):** `uploadDestinationChoice` (`Ui::choiceBox()` `QComboBox`, no prepended icon inside `SC_ComboBoxEditField` so full text fits without cutting) offering IPC-honest capability rows (`Up to 200 MB · Over limit`, `Up to 1 GB · Fits`, `Fits`).
  - **Single destination:** `uploadDestinationMenu` shows the destination and sharing mode without switcher items.
  - **`local-only` (no upload destinations configured):** Hides `uploadDestinationMenu`, `Encrypt`, and `Upload`, and promotes `Save a copy…` to the sole `c.primary` button.
- **Multi-Banner Precedence in Band 4.5 (`ReviewWindow::statusEntries()`, `ReviewWindow.cpp:2926–3000`):**
  1. `uploadNotice_` (e.g., cancelled upload or `showEncryptReason()` info) stays on its own line above other entries when present.
  2. Below it, Band 4.5 shows the highest-priority single entry in exact live precedence:
     - `error` (export/save failure in `c.dangerSurface`, e.g., `"Couldn't save the MP4 copy because the encoder failed to start. Try again or use WebM (VP9)."` with `[Details…]`, `[Try again]`, `[×]`)
     - `message_` (transient/persistent refusal or `setNotice()`, including over-limit `"This clip may be about …"` + `[Upload to … instead]` or split-encryption refusal + `[Upload to … instead]`)
     - Completed local-copy receipt (`Saved <name>` in `c.successSurface` when current, or `Earlier copy saved: <name>` in neutral `c.surface` Info tone when edited/audio-changed, with `[Show in folder]`, `[Copy path]`, `[×]`)
     - H.265 broader-compatibility warning (`use_mp4_h_264_broader` + `[Use MP4 (H.264)]`)
     - GIF/WebP duration or max-edge limit warning (`format_is_limited_to_seconds` / `format_is_limited_to_animation` + `[Keep the first 60 s]` / `[Use MP4 (H.264)]`)
     - Promoted `frameError_` + `[Retry preview]` when too wide for Band 1.

---

## 5. Implementation Delta (Catalog Keys & IPC Hooks)

Implementing this layout requires keeping existing `tests/ci/test_strings.py` and `tests/gui/ui_catalog.cpp` gates green via two bounded additions:

1. **Proposed `src/strings/en/record.toml` keys** (for labels not already in `record.toml`):
   - `record.review_window.edits_count` (`"Edits · %{count}"`) and `record.review_window.edits_header` (`"Edits (%{count})"`)
   - `record.review_window.idle_hint_unedited` (`"Drag the filmstrip to select time · I/O trim · X redact · B blur"`) and `record.review_window.idle_hint_edited` (`"Select an edit on the timeline, or drag the filmstrip to select time"`)
   - `record.review_window.output_time_label` (`"Output"`) and `record.review_window.source_time_label` (`"Source %{time}"`)
   - `record.review_window.radius_compact_button` (`"Radius: %{px} px"`)
   - `record.review_window.saving_format_copy` (`"Saving %{format} copy…"`)
   - `record.review_window.upload_to_destination_instead` (`"Upload to %{destination} instead"`) and `record.review_window.switch_to_redact` (`"Switch to Redact"`)
2. **Required Backend / IPC Hooks (2 additions):**
   - `cancelSaveCopyRequested` / `cancelExport` RPC on `RecordSession` / `RecordingService`: sets `RecordSession::exportCancel_ = true` (leaving `workingClip_` intact) and suppresses `error.code == "cancelled"` in `RecordingService.cpp:1176` so cancelling a local copy save returns cleanly to idle without raising `showExportError` or marking `lastExport.status = "failed"`.
   - Forward `RecordSession` `exportFraction` progress events (`RecordSession.cpp:1067`) to `ReviewWindow` to drive Band 3 Row 2's `CE_ProgressBar`.

---

## 6. Rendered States (25 Verified PNGs)

1. `open-dark.png` (`1440×900`, Dark, `1.0×`) — Unedited clip, `[Edits · 0]` disabled, `"No covers yet"`, distinct `FormatBox` vs `uploadDestinationMenu`.
2. `open-light.png` (`1440×900`, Light, `1.0×`) — Light-theme parity, `c.controlOutline` combo borders, `5.75:1` AA `"recording time"`.
3. `select-time-dark.png` (`1440×900`, Dark, `1.0×`) — Dragged range (`0:08.2–0:12.6`) with Band 3 Row 2 Time Selection inspector.
4. `trim-dark.png` (`1440×900`, Dark, `1.0×`) — Trim selected with `Starts →` / `Ends →` inputs and `[trim-reset Reset]`.
5. `edit-dark.png` (`1440×900`, Dark, `1.0×`) — `Redaction 1` selected, `Ui::SegmentTrack` `[Redact | Blur]`, `Shows from →` / `Until →`, view-space handles, `Encrypt` ON.
6. `edit-light.png` (`1440×900`, Light, `1.0×`) — Light-theme `Redaction 1` selected with `Encrypt` ON.
7. `placing-dark.png` (`1440×900`, Dark, `1.0×`) — Armed Redact placement with canvas guide and `[Cancel]`.
8. `arm-blur-dark.png` (`1440×900`, Dark, `1.0×`) — Armed Blur placement with Band 1 warning, `[Switch to Redact]`, and `[Cancel]`.
9. `blur-light.png` (`1440×900`, Light, `1.0×`) — Light pale-frame Blur cover with `32×32 px` `putgd::BlurRadius`, `Shows from →` / `Until →`, Band 1 warning.
10. `blur-compact-light.png` (`1100×700`, Light, `1.0×`) — Compact 1-lane Blur (`Band 2 = 380 px`, `Fit · 34%`), `32×32 px` `BlurRadius`, Band 3 Row 1 arrow-key cue, labeled `[Remove]`.
11. `export-dark.png` (`1440×900`, Dark, `1.0×`) — Open `uploadDestinationChoice` popup (`Catbox` over `200 MB`, no icon in combo text field) + Band 4.5 `[Upload to Litterbox instead]`.
12. `export-light.png` (`1440×900`, Light, `1.0×`) — Light-theme `uploadDestinationChoice` popup + Band 4.5 warning.
13. `format-dark.png` (`1440×900`, Dark, `1.0×`) — Open `FormatBox` authentic two-line `FormatDelegate` popup with verbatim `record.toml:549–567` rows.
14. `limit-compact-dark.png` (`1100×700`, Dark, `1.0×`) — Simultaneous Band 1 Blur warning + Band 3 Row 1 arrow-key cue + Band 4.5 Catbox `200 MB` warning (`Band 2 = 338 px`, `Fit · 30%`, `Encrypt` hidden).
15. `exporting-dark.png` (`1440×900`, Dark, `1.0×`) — Live local-save `64%` progress + safe `[Cancel]`, `Ui::setLocked()` on active local settings only, `uploadDestinationMenu` honestly disabled (`c.textDisabled`), muted continuity rail.
16. `saved-audio-off-dark.png` (`1440×900`, Dark, `1.0×`) — `System audio` unchecked, playhead in cut (`excluded`), neutral `Info` Band 4.5 `"Earlier copy saved"` leaving Band 3 free.
17. `error-dark.png` (`1440×900`, Dark, `1.0×`) — Band 4.5 `c.dangerSurface` export failure (`"use WebM (VP9)"`) with `[Details…]`, `[Try again]`, `[×]`.
18. `compact-dark.png` (`1100×700`, Dark, `1.0×`) — Cut selected at `0:19.5` (`Starts [Set to playhead]` disabled), docked `EditsDrawer` (`"Edits (4)"` + `28×28 px` `[×]`).
19. `zoomed-lanes-dark.png` (`1440×900`, Dark, `1.0×`) — `2×` zoom, 2 cover lanes + `[+1]`, `dualOutline` on all 3 active covers, `> 64 MB` presigned S3 split-encryption refusal.
20. `text-150-dark.png` (`1440×900`, Dark, `150%`) — Full `PUTGD_TEXT_SCALE=1.5` workbench (`Band 2 = 460 px`, `Fit · 42%`, 2-row `106 px` footer with `9 px` bottom inset).
21. `text-150-compact-dark.png` (`1100×700`, Dark, `150%`) — Compact 1-lane `150%` Redaction (`Band 2 = 308 px`, `Fit · 28%`, view-space handles, Band 1 arrow-key cue, `9 px` footer inset).
22. `text-150-blur-compact-dark.png` (`1100×700`, Dark, `150%`) — Compact 1-lane `150%` Blur (`Band 2 = 308 px`, `Fit · 28%`, `[Radius: 16 px ▾]`, `Shows from →`/`Until →`, `40×40 px` `[Remove]` icon, zero overflow).
23. `text-150-cut-compact-dark.png` (`1100×700`, Dark, `150%`) — Compact 1-lane `150%` Cut at `0:19.5` (`Band 2 = 308 px`, `Fit · 28%`, `Starts [Set to playhead]` disabled).
24. `text-150-zoomed-lanes-dark.png` (`1440×900`, Dark, `150%`) — `150%` `2×` zoom + 2 lanes + `[+1]` + docked `EditsDrawer` (`"Edits (5)"`, `36 px` rows, visible `CC_ScrollBar`, `28×28 px` `[×]`, box-nudge handles suppressed while drawer holds focus).
25. `text-150-limit-compact-dark.png` (`1100×700`, Dark, `150%`) — Worst-case `1100×700 @ 150%` + split-encryption refusal (`Band 2 = 256 px`, `440×248 px` video `Fit · 23%`, crisp view-space handles, inline `[Upload to Project archive instead]`, `9 px` footer inset).
