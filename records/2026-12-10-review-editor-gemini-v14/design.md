# Review Window — Screening Workbench Specification

A desktop video-review window for screening, trimming, cutting, redacting, blurring, saving locally, and explicitly uploading a screen recording. Built on Qt 6.4.2+ Widgets using the existing `Theme::Palette`, `Ui::Style`, `IconArt`, `Ui::RoundedBox`, `Ui::BlurRadius`, `FormatBox`, and `FilmstripTimeline` primitives.

## 1. Architecture & Layout Budgets

Retiring the permanent `280 px` right tutorial sidebar and double top header gives the full window width to the video stage (`FrameView`) and filmstrip (`FilmstripTimeline`). The native desktop title bar carries the window title (`Review recording — put.gd`), and the Qt client area begins at `y = 0` (omitting `WindowHeader::install()` in `ReviewWindow` and updating the `91-review-chrome` catalog gate accordingly).

### Vertical Band Stack (Zero-Shift Editing Workbench)

| Band | Widget | `1.0×` Height | `150%` Height (`PUTGD_TEXT_SCALE=1.5`) | Role & Stability |
| --- | --- | ---: | ---: | --- |
| **Band 1** | `CanvasToolBar` | `48 px` | `56 px` (`uiDensity="compact"` `42 px` buttons) | Labeled tools (`Select`, `Cut`, `Redact`, `Blur`), `Undo`/`Redo`, center priority message slot, right `Ui::SegmentTrack` (`Fit · N% \| 100%`). Tools stay labeled across all widths (`0 px` jump). |
| **Band 2** | `FrameView` | Flexible (`546 px` @ `1440×900`; `346 px` @ `1100×700`) | Flexible (`466 px` @ `1440×900`; `266 px` @ `1100×700`; `214 px` w/ Band 4.5) | Full-width `16:9` screening stage on `c.well` (`#121212` dark / `#EDEDEA` light). `0 px` vertical shift across every editing, cover-lane, drawer, zoom, and export-progress state. |
| **Band 3** | `WorkbenchBar` | `76 px` (`36 px` Row 1 + `40 px` Row 2) | `90 px` (`44 px` Row 1 + `46 px` Row 2) | Unified 2-row deck directly above the filmstrip. Row 1: left-anchored `[Edits · N]`, `Play/Pause`, `Speed`, frame steppers, `Output` / `Source` timebase, `Preview is silent`, right-aligned `Skim`, `Snap`, `[Fit ▾]`/`[2× ▾]` zoom menu. Row 2: single contextual inspector (idle hint, Time Selection, Trim, Cover, Cut, Placement, or live determinate Export Progress + `[Cancel]`). |
| **Band 4** | `TimelineDeck` | `174 px` (constant) | `184 px` (constant) | Fixed-height filmstrip container hosting left-docked `EditsDrawer` (collapsible, reflows timeline beside it rather than overlaying `0:00–0:07`) and `FilmstripTimeline` (fixed `68 px` @ `1.0×` / `62 px` @ `150%` thumbnail strip, up to 2 cover lanes + `[+N]` overflow chip, and `6 px`-gapped overview scrollbar when zoomed). |
| **Band 4.5** | `DeliveryNoticeStrip` | `0 px` (hidden) or `42 px` | `0 px` (hidden) or `52 px` (wrapped) | Dedicated delivery-domain rail immediately above Band 5 for over-limit warnings, split-encryption refusal, export errors (`Details…`, `Try again`, `×`), and completed local-copy receipts (`Saved …` in `successSurface` or `Earlier copy saved: …` in neutral `surface` Info tone). Never collides with Band 1 canvas warnings or Band 3 Row 2 inspectors. |
| **Band 5** | `DeliveryFooter` | `56 px` (1 row, `10 px` top/bottom insets around `36 px` controls) | `104 px` (2 rows, `8 px` top/bottom insets around `42 px` compact rows + `4 px` gap) | Passes `reviewFooterProblem()` (`inset >= 8 px`) in every state. Separates destructive `Discard…` + status/size readout from output settings (`Audio` checkbox, `Format` dropdown) and delivery actions (`Save a copy…`, `Destination` dropdown, `Encrypt` toggle, primary `Upload`). |

### Measured Stage & Video Geometry (1920×1080 Recording)

| Viewport & State | Band 1 | Band 2 (`FrameView`) | Rendered Video (`16:9`) | `Fit` Readout | Below Band 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `1440×900 @ 1.0×` (open / edit / exporting) | `48 px` | `546 px` | `944×532 px` | `Fit · 49%` | `306 px` (`76+174+56`) |
| `1440×900 @ 1.0×` + Band 4.5 (`42 px`) | `48 px` | `504 px` | `870×490 px` | `Fit · 45%` | `348 px` (`76+174+42+56`) |
| `1100×700 @ 1.0×` (compact / blur-compact) | `48 px` | `346 px` | `596×336 px` | `Fit · 31%` | `306 px` (`76+174+56`) |
| `1100×700 @ 1.0×` + Band 4.5 (`42 px`) | `48 px` | `304 px` | `522×294 px` | `Fit · 27%` | `348 px` (`76+174+42+56`) |
| `1440×900 @ 150%` (edit / zoomed-lanes) | `56 px` | `466 px` | `812×458 px` | `Fit · 42%` | `378 px` (`90+184+104`) |
| `1100×700 @ 150%` (compact / blur / cut) | `56 px` | `266 px` | `458×258 px` | `Fit · 24%` | `378 px` (`90+184+104`) |
| `1100×700 @ 150%` + Band 4.5 (`52 px` wrapped) | `56 px` | `214 px` | `364×206 px` | `Fit · 19%` | `430 px` (`90+184+52+104`) |

At `150%` text scale (`1440×900`), a single footer row (`Discard…` `108` + `Not uploaded · ~14.2 MB` `244` + `System audio and microphone` `290` + `MP4 · H.264 ▾` `166` + `Save a copy…` `162` + `Project archive · Shared link ▾` `278` + `Encrypt` `122` + `Upload` `120` + gaps/margins `112` = `1602 px > 1440 px`) cannot fit without clipping. `placeFooter()` therefore uses the clean two-row `104 px` layout across `150%` viewports (Row 1: status/size on the left, `Audio` checkbox + `Format` dropdown on the right; Row 2: `Discard…` on the left, `Save a copy…`, `Destination`, `Encrypt`, `Upload` on the right), guaranteeing zero overflow and `8 px` vertical margins.

---

## 2. Visual Language & Qt 6 Control Fidelity

All chrome colors come strictly from `Theme::Palette` (`src/ui/Theme.cpp`), all rounded fills/strokes/clips from `Ui::paintRoundedBox` / `Ui::roundedClip` (`src/ui/RoundedBox.h`), all wheel-prone controls from `Ui::choiceBox()` or `Ui::wheelSafe<T>()`, and all user-facing strings from `src/strings/en/record.toml` and `src/strings/en/editor.toml`.

### Four-Tier Control Hierarchy

1. **Primary CTA:** `Upload` (`c.accentButton` fill, `c.accentButtonText` ink). Disabled when the destination refuses the upload (over limit, split-encryption unsupported) or while an export/placement is active.
2. **Recessed Editable Inputs (`TimecodeEdit : QLineEdit`, `BlurRadius` spinbox):** `c.well` fill (`#121212` dark / `#EDEDEA` light) with `1 px` `c.controlOutline` (`#7C7C78` `4.1:1` dark / `#82827B` `3.54:1` light) and tabular `IBMPlexMono`.
3. **Interactive Controls & Dropdowns:**
   - Standard secondary buttons (`Save a copy…`, `Set to playhead`, `Play across`, `Restore`, `Cancel`, `Encrypt` OFF, Band 4.5 recovery buttons): `c.surfaceRaised` fill with `1 px` `c.controlStroke` (dark) / `c.border` (light).
   - Dropdown triggers (`FormatBox`, `DestinationBox`, `Fit ▾` zoom, `Radius: 16 px ▾` at `150%`): `Ui::choiceBox()` with `1 px` `c.controlOutline` (`3.54:1` light / `4.1:1` dark) for clear interactive affordance in both themes.
   - Quiet utility / tool buttons (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`, `Edits · N`, `Skim`, `Snap`, `Remove`, `Discard…`, `Starts →` / `Ends →` seek links): borderless at rest, revealing fill/stroke on hover or checked state (`c.selected` + `1 px` `c.controlStroke`).
   - Segmented mode switches (`Fit · N% | 100%` in Band 1, `Redact | Blur` in Band 3): genuine `Ui::SegmentTrack` (`24×2 px` `c.accent` underline on the active segment, muted during `Ui::setLocked()`).
   - Output audio toggle: native `QCheckBox` (`System audio`, `Microphone`, or `System audio and microphone` per captured tracks). Disabled and unchecked when `Animated GIF` or `Animated WebP` is selected; hidden when the recording has no audio track.
   - `Encrypt` toggle: `uiAccentWhenOn` (`c.accentSurface` fill, `c.accentText` ink, `1 px` `mix(borderStrong, accent, 0.70)` stroke) with closed-lock glyph when ON; `secondary` with open-lock glyph when OFF. Hidden entirely on destinations that do not support client-side encryption (e.g. Catbox, Litterbox — `#2145`).
4. **Read-Only Metadata & Locked Values (`Ui::setLocked()`):**
   - Metadata (`Output` / `Source` clock, `Preview is silent` with `Ui::chromeIcon("muted-speaker")`, `Not uploaded · ~14.2 MB`, `recording time` at full `textMuted` AA contrast `5.9:1` light, `No covers yet` in empty cover lanes): borderless plain text.
   - During active export (`exporting-dark.png`): `Ui::setLocked()` marks active read-only settings (`Select`, `1×`, `Fit · 49%`, `Skim`, `Snap`, `Fit`, `System audio`, `MP4 · H.264`, `Project archive · Shared link`) with `textMuted` ink, `1 px` `borderStrong` outline, and **no dropdown chevrons**, while unavailable action triggers (`Cut`, `Redact`, `Blur`, `Undo`, `Redo`, `Edits · 4`, `Play`, frame steppers, `Discard…`, `Save a copy…`, `Encrypt`, `Upload`) render in ordinary `textDisabled`.

---

## 3. Contextual Editing, Timebases & Timeline Contracts

### Band 1 Center Priority Stack (`toolMessages_`)

Band 1's center slot shows at most one non-shifting status/warning item in strict priority order:
1. `frameError_` (decode failure)
2. `toolNote_` (transient placement/tool error)
3. `blurBanner_` (`"Blurred text can sometimes be recovered. Use Redact for secrets."` in `warningSurface` whenever the Blur tool is armed or a Blur cover is selected)
4. `arrowsClaimedCue` (`"Arrows move the box · Esc for frames"`) — shown in Band 3 Row 2's right edge on `1440×900` (`edit`, `blur`, `text-150`) and promoted to Band 1's center slot at `1100×700 @ 150%` (`text-150-compact`, `text-150-limit-compact`) when Band 3 Row 2 is full and no higher-priority Band 1 message is active. Never shown when `EditsDrawer` is open (because `EditsDrawer` owns `↑/↓` list browsing).

### Band 3 Row 1 (Transport & Timebase)

- **`[Edits · N]`** stays permanently mounted at `x = 12` (disabled at `N = 0`, enabled for `N ≥ 1`) so adding the first edit causes `0 px` horizontal shift of `Play` and transport controls.
- **Playhead Readout:** Always displays `Output <out> / <outTotal>` (in `IBMPlexMono`). Once any trim or cut exists, appends `· Source <src>` (plus `· excluded` in `warning` ink when the playhead sits inside a cut or trimmed-out region, as in `saved-audio-off-dark.png`).
- **Silent Preview Honesty:** Displays `Ui::chromeIcon("muted-speaker")` + `"Preview is silent"` (explicitly distinguishing muted review playback from Band 5's `"System audio"` output checkbox).
- **Timeline Zoom:** Single `[Fit ▾]` / `[2× ▾]` menu (`"Timeline zoom (= and -, Shift+Z fits)"`) beside `Skim` and `Snap`.

### Band 3 Row 2 (Single Contextual Inspector)

Band 3 Row 2 switches cleanly in-place with `0 px` height change:
- **Idle (0 edits):** `"Drag the filmstrip to select time · I/O trim · X redact · B blur"`
- **Idle (`≥ 1` edit):** `"Select an edit on the timeline, or drag the filmstrip to select time"`
- **Time Selection (`select-time-dark.png`):** `Selected 0:08.2 – 0:12.6 · 4.4 s` + `[Cut]`, `[Redact]`, `[Blur]`, `[Clear]`
- **Trim (`trim-dark.png`):** `Trim` + `Starts → [0:02.6] [Set to playhead]` + `Ends → [0:29.4] [Set to playhead]` + `[trim-reset Reset]`
- **Cover (`edit-*`, `blur-*`, `text-150-*`):**
  - Name (`Redaction 1` / `Blur 2`) + `Ui::SegmentTrack` `[Redact | Blur]`
  - When Blur: real `putgd::BlurRadius` (`QSpinBox` with `32×32 px` steppers + joined `px` unit label, passing `checkSteppers()`) at `1.0×`; folded to explicitly labeled `[Radius: 16 px ▾]` (opening a `Qt::Popup` with full `54 px` `BlurRadius` + slider) at `1100×700 @ 150%`.
  - `Starts → [t1] [Set to playhead]` + `Ends → [t2] [Set to playhead]`. Seek links (`Starts →` / `Ends →`) stay enabled (`accentText` AA contrast) whenever the boundary lies in kept output (`ReviewPanel.cpp:853–858`), and disable only when `"Excluded from output"`. `[Set to playhead]` disables when the playhead already sits on that boundary or would invert/zero the span.
  - `[Remove]` stays labeled at `1440×900` and `1100×700 @ 1.0×` (`blur-compact-light.png`, `limit-compact-dark.png`) and collapses to icon-only `[trash]` only at `1100×700 @ 150%` Blur (`text-150-blur-compact-dark.png`).
- **Cut (`compact-dark.png`, `text-150-cut-compact-dark.png`):** `[cut] Cut · 6.5 s left out` (`· 6.5 s` at `1100×700 @ 150%`) + `[Play across]` + `Starts [0:13.0] [Set to playhead]` + `Ends [0:19.5] [Set to playhead]` + `[undo Restore]`. Enforces `RecordSession.cpp:1015` (no zero-length cut): when playhead is at `0:19.5` (the cut's end), `Starts [Set to playhead]` is disabled while `Ends [Set to playhead]` remains enabled for 1-frame extension.
- **Cover Placement (`placing-dark.png`, `arm-blur-dark.png`):** `"Drag on the video, or press Enter, to place a redaction"` / `"…a blur"` + range span + `[Switch to Redact]` (when arming Blur) + `[Cancel]`.
- **Active Export (`exporting-dark.png`):** `"Saving MP4 copy…"` (or `"Preparing MP4 upload…"`) + native `CE_ProgressBar` (`8 px` `surfaceRaised` groove with `1 px` `controlStroke`, `c.text` fill driven by `RecordSession` `exportFraction`) + `"64%"` + safe `[Cancel]` button wired to `RecordSession::exportCancel_` (aborts the export worker and removes only the partial export file, leaving the working recording and all edits intact).

### Band 4 (`TimelineDeck` & `EditsDrawer`)

- **Fixed-Height Filmstrip:** Thumbnail track stays `68 px` (`1.0×`) / `62 px` (`150%`) regardless of cover lane count or zoom. Empty cover space calmly states `"No covers yet"` (`open-*`, `select-time-dark`, `export-*`, `format-dark`).
- **Cover Order Parity:** `FilmstripTimeline::layoutCovers()` packs lanes first-fit-by-start (`Redaction 1` `0:08.2` → Lane 1; `Blur 2` `0:09.0` → Lane 2; `Redaction 3` `0:09.4` → `[+1]` overflow chip), matching `EditsDrawer`'s `(start, order)` list (`Trim`, `Redaction 1`, `Blur 2`, `Redaction 3`, `Cut`).
- **WYSIWYG Unselected Covers (`FrameView::paintEvent`):** Every unselected active cover while paused paints `1 px` `dualOutline` (outer `rgba(0,0,0,0.67)` halo + inner `rgba(255,255,255,0.90)` border, `16.8:1` on dark frames) so covers are never invisible on dark terminal footage (`zoomed-lanes-dark.png`, `exporting-dark.png`, `error-dark.png`).
- **Docked `EditsDrawer`:** Reflows the timeline beside it (`268 px` @ `1.0×`, `384 px` @ `150%`), never covering `0:00–0:07`. Header carries `"↑/↓ browse edits · Esc close"` and a mouse `[×]` close button. At `150%`, `35 px` rows show 4 complete rows with zero mid-glyph clipping plus a visible non-transient `Ui::Style` `CC_ScrollBar` thumb (`SH_ScrollBar_Transient = 0`) when `N > 4`.
- **Zoom Overview:** When zoomed (`2×`), renders below Lane 2 / `[+1]` with a `6 px` top gap and `6–7 px` bottom clearance.

---

## 4. Delivery Menus, Provider Contracts & Error/Receipt States

- **`FormatBox` (`format-dark.png`):** `Ui::choiceBox()` + `QListView` item delegate (no `QMenu` `\t` AT-SPI shortcut misannouncement). Verbatim catalog rows:
  - `MP4 (H.264)` — `Recommended for browser sharing`
  - `MP4 (H.265)` — `Smaller files · Limited browser compatibility`
  - `WebM (VP9)` — `Browser playback · Older Safari unsupported`
  - Separator
  - `Animated GIF` — `No sound · at most 60 s, 800 px`
  - `Animated WebP` — `No sound · at most 60 s, 800 px`
- **`DestinationBox` (`export-dark.png`, `export-light.png`):** 100% IPC-honest capability rows (`Up to 200 MB · Over limit`, `Up to 1 GB · Fits`, `Fits`) using the destination's configured delivery mode (`Shared link` / `Direct`). When the selected destination is over its size limit (`limit-compact-dark.png`, `export-*`) or refuses split-file encryption (`zoomed-lanes-dark.png`, `text-150-limit-compact-dark.png`), Band 4.5 explains why in verbatim `record.toml` copy and offers a one-click left-packed fallback button (`[Upload to Litterbox instead]` / `[Upload to Project archive instead]`). When the recording exceeds an explicit rule limit and falls back, copy follows `"Other uploads go to …"` routing.
- **Completed Local Copy (`saved-audio-off-dark.png`):** Lives in Band 4.5 (leaving Band 3 Row 2 completely free for inspecting edits). Uses `Saved <name>` in `successSurface` when current, and `Earlier copy saved: <name>` in neutral `surface` (`Info` tone with `Ui::icon("info")`, matching `ReviewWindow.cpp:2931–2932`) whenever edits or audio settings changed after saving — never green success for a stale copy.
- **Export Failure (`error-dark.png`):** Lives in Band 4.5 in `dangerSurface` with honest verb matching the failed action (`"Couldn't save the MP4 copy because the encoder failed to start. Try again or choose WebM (VP9)."` for local save; `"Couldn't prepare the MP4 upload because…"` for upload), `[Details…]`, `[Try again]`, and `[×]` dismiss.

---

## 5. Rendered States (25 Verified PNGs)

1. `open-dark.png` (`1440×900`, Dark, `1.0×`) — Unedited clip on open, `[Edits · 0]` disabled, `"No covers yet"`.
2. `open-light.png` (`1440×900`, Light, `1.0×`) — Light-theme parity, `controlOutline` dropdowns, AA `"recording time"`.
3. `select-time-dark.png` (`1440×900`, Dark, `1.0×`) — Dragged time range (`0:08.2–0:12.6`) with Band 3 Row 2 Time Selection inspector.
4. `trim-dark.png` (`1440×900`, Dark, `1.0×`) — Trim selected on timeline with `Starts →` / `Ends →` inputs and `[trim-reset Reset]`.
5. `edit-dark.png` (`1440×900`, Dark, `1.0×`) — `Redaction 1` selected, `Ui::SegmentTrack` `[Redact | Blur]`, `Encrypt` ON, arrow-key cue.
6. `edit-light.png` (`1440×900`, Light, `1.0×`) — Light-theme `Redaction 1` selected with `Encrypt` ON.
7. `placing-dark.png` (`1440×900`, Dark, `1.0×`) — Armed Redact placement with canvas preview and `[Cancel]`.
8. `arm-blur-dark.png` (`1440×900`, Dark, `1.0×`) — Armed Blur placement with Band 1 warning, `[Switch to Redact]`, and `[Cancel]`.
9. `blur-light.png` (`1440×900`, Light, `1.0×`) — Light pale-frame Blur cover with `32×32 px` `BlurRadius` and Band 1 warning.
10. `blur-compact-light.png` (`1100×700`, Light, `1.0×`) — Compact Blur inspector with `32×32 px` `BlurRadius` and labeled `[Remove]`.
11. `export-dark.png` (`1440×900`, Dark, `1.0×`) — Open `DestinationBox` popup (`Catbox` over `200 MB`) + Band 4.5 `[Upload to Litterbox instead]`.
12. `export-light.png` (`1440×900`, Light, `1.0×`) — Light-theme `DestinationBox` popup + Band 4.5 warning.
13. `format-dark.png` (`1440×900`, Dark, `1.0×`) — Open `FormatBox` `QListView` popup including GIF/WebP `60 s, 800 px` limits.
14. `limit-compact-dark.png` (`1100×700`, Dark, `1.0×`) — Simultaneous Band 1 Blur warning + Band 4.5 Catbox `200 MB` limit warning (`Encrypt` hidden).
15. `exporting-dark.png` (`1440×900`, Dark, `1.0×`) — Live `64%` progress + safe `[Cancel]` in Band 3 Row 2 (`0 px` stage shift), `Ui::setLocked()` values, muted continuity rail.
16. `saved-audio-off-dark.png` (`1440×900`, Dark, `1.0×`) — `System audio` unchecked, playhead in cut (`excluded`), neutral `Info` Band 4.5 `"Earlier copy saved"` leaving Band 3 free.
17. `error-dark.png` (`1440×900`, Dark, `1.0×`) — Band 4.5 `dangerSurface` export failure with `[Details…]`, `[Try again]`, `[×]`.
18. `compact-dark.png` (`1100×700`, Dark, `1.0×`) — Cut selected at `0:19.5` (`Starts [Set to playhead]` disabled), docked `EditsDrawer` reflowing timeline beside it.
19. `zoomed-lanes-dark.png` (`1440×900`, Dark, `1.0×`) — `2×` zoom, 2 cover lanes + `[+1]`, `dualOutline` on all 3 active covers, `> 64 MB` presigned S3 split-encryption refusal.
20. `text-150-dark.png` (`1440×900`, Dark, `150%`) — Full `PUTGD_TEXT_SCALE=1.5` workbench with 2-row `104 px` footer (`8 px` insets).
21. `text-150-compact-dark.png` (`1100×700`, Dark, `150%`) — Compact `150%` Redaction inspector with arrow-key cue promoted to Band 1 center.
22. `text-150-blur-compact-dark.png` (`1100×700`, Dark, `150%`) — Compact `150%` Blur with `[Radius: 16 px ▾]`, 2-line Band 1 warning, icon-only `[Remove]`.
23. `text-150-cut-compact-dark.png` (`1100×700`, Dark, `150%`) — Compact `150%` Cut inspector at `0:19.5` (`Starts [Set to playhead]` disabled, `· 6.5 s`, zero overflow).
24. `text-150-zoomed-lanes-dark.png` (`1440×900`, Dark, `150%`) — `150%` `2×` zoom + 2 lanes + `[+1]` + docked `EditsDrawer` (`35 px` rows, visible scroll thumb, `[×]` close, aligned `Redaction 1 → Blur 2 → Redaction 3` order).
25. `text-150-limit-compact-dark.png` (`1100×700`, Dark, `150%`) — Worst-case `1100×700 @ 150%` + split-encryption refusal (`Band 2 = 214 px`, `Fit · 19%`, inline `[Upload to Project archive instead]`).
