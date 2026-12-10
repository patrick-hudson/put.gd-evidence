# Recording Review Window Redesign Specification

## 1. Design Thesis & Architecture

The recording review window (`ReviewWindow`) presents a **Full-Width, Five-Band Screening Workbench** that retires the permanent `280 px` right tutorial sidebar (`ReviewPanel`) and consolidates header and tool chrome into one calm strip. At `1440×900` Qt client area, the 16:9 video canvas occupies **`564 px` height (`974×548 px`, `Fit · 51%`, `+41%` video area over the legacy sidebar layout)** while keeping every editing, accessibility, wheel-safety, keyboard, and `recording.review` agent capability in native Qt 6 Widgets (Qt 6.4.2+).

At **`150%` text scale (`PUTGD_TEXT_SCALE=1.5`)**, the layout automatically **merges Band 4's Timeline Header into Band 3 Row 1**, eliminating an entire `47 px` horizontal chrome row and lifting the `1100×700 @ 150%` video stage to **`268 px` (`448×252 px`, `Fit · 23%`)** — keeping `FrameView` above its `180 px` minimum even when a wrapped 2-line `DeliveryNoticeBar` is open.

1. **Band 1 — `StudioToolBar` (`48 px` @ `1.0×`, `64 px` @ `150%`):** Canvas tools (`Select`, one-shot action `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), a reserved center slot **exclusively for canvas, editing, and preview warnings** (reversible-blur warning, frame-decode error, transient edit notes, and compact `150%` arrow-key mode cues when no warning is active), and the viewer zoom `Ui::SegmentTrack` (`Fit · N% | 100%`). Uses normal `Ui::scaled(36)` controls (`36 px` @ `1.0×`, `54 px` @ `150%`). `Cut` is a non-checkable action button (`QToolButton`, `checkable = false`), honestly disabled whenever no time selection is active or while placing a cover (`overlay-and-review.md:158`). Because Band 3 already exposes `[Redact | Blur]` when a Blur cover is selected, Band 1 omits any duplicate convert button on selected Blurs (keeping `[Switch to Redact]` only while arming/placing a new Blur); consequently, Band 1 tool labels stay visible across **`1440×900`, `1100×700` (including Blur selection!), and `1100×700 @ 150%`**, collapsing to `54×54 px` icon-only buttons **only** at `1100×700 @ 150%` while a Band 1 warning is active (`text-150-blur-compact-dark.png`).
2. **Band 2 — `FrameView` Video Stage (`flex`, min `320×180`):** Full-width `Theme::Palette::well` canvas. Because Band 4 holds an invariant fixed height per text scale, Band 2 has **`0 px` vertical stage shift across all editing, cover-lane (`0 → 1 → 2` lanes), and timeline-zoom states** (`564 px` `Fit · 51%` at `1440×900`, `364 px` `Fit · 33%` at `1100×700`). Only when a Band 4.5 `DeliveryNoticeBar` opens (`export-dark`, `limit-compact-dark`, `zoomed-lanes-dark`, `exporting-dark`, `saved-audio-off-dark`) does Band 2 explicitly trade `44 px` (wrapping cleanly if needed) so delivery notices sit `0 px` above Band 5 without covering recorded video content. Covers rendered on Band 2 are strictly WYSIWYG for the active playhead timestamp (`overlay-and-review.md:163–164`).
3. **Band 3 — `WorkbenchBar` (`44 px` 1-row @ `1.0×`; invariant `96 px` 2-row @ `150%`):** Uses `uiDensity = "compact"` (`Ui::scaled(28)` → `28 px` @ `1.0×`, `42 px` @ `150%`) to pair Playback Transport & the full `Output m:ss.s / m:ss.s` clock (never dropping `/ <outputDuration>` at `1100×700`, and showing `· excluded` when the playhead rests on cut or trimmed footage) with a **left-aligned Contextual Inspector** (`Time Selection`, `Trim`, `Redaction`, `Blur`, `Cut`, `Placing`, or `Exporting`). At `150%`, Row 1's right side absorbs Band 4's `[≡ Edits · N]`, `[Skim]`, `[Snap]`, and `[Fit all ▾]` controls alongside `Output … · Source …`.
4. **Band 4 — Invariant-Height `FilmstripTimeline` + `QHBoxLayout` Sibling `EditsDrawer` (`192 px` @ `1.0×`, `148 px` @ `150%`):**
   - **Timeline Header (`36 px` @ `1.0×`; merged into Band 3 Row 1 at `150%`):** Far-left `[≡ Edits · N]` (hidden when `N == 0`), `Source m:ss.s` (shown only when trim or cuts diverge from source), `🔇 Preview is silent` (`record.review_window.preview_is_silent`, hidden on silent captures), passive center keyboard-ownership cue (`Arrows move the box · Esc for frames`, or `↑/↓ browse edits · Enter focus inspector · Esc close` while `EditsDrawer` is open), and right-aligned calm `quiet` `[Skim]` & `[Snap]` toggles plus `[− | Fit all ▾ | +]` (`≥ 32 px` stepper targets).
   - **Ruler (`recording time` caption per `overlay-and-review.md:195`):** Suppresses intermediate major labels past `79%` so `"recording time"` sits cleanly ahead of the right end timestamp with zero overlap on any duration or scale.
   - **Playhead Layering & Overview Mark (`FilmstripTimeline.cpp:1392–1406`):** The two-tone playhead stem paints **on top of** cover bars (`z-index > cover-bar`) so cover bars never erase the playhead, and zoomed overview tracks display the `2 px` playhead tick at the playhead's source fraction.
   - **Horizontal Reflow `EditsDrawer` (`248 px` @ `1.0×`, `340 px` @ `150%`):** Placed in a `QHBoxLayout` as the left sibling of `FilmstripTimeline`'s body so opening `EditsDrawer` reflows `FilmstripTimeline` into `x = 249..width`, keeping `0:00–end` (`Fit all`, including the `0:02.6` Trim In bracket) 100% visible with `0 px` video or Band 3 overlap.
5. **Band 4.5 — `DeliveryNoticeBar` (`min-height: 44 px` @ `1.0×`, `52 px` @ `150%`; wraps cleanly when long; `0 px` hidden when clear):** Full-width strip docked `0 px` above Band 5 for upload-limit estimates, exact post-export refusals, inline-only `> 64 MB` encryption refusals, H.265 browser caveats, `GIF`/`WebP` `> 60 s` duration refusals, `Other uploads go to` routing notices, indeterminate export progress (`Saving MP4 copy…`), export errors (`Export failed` + `[Details…]` + `[Try again]` + `[×]`), `Upload cancelled` notices, recording budget/disk-stop reasons, and saved-copy receipts (`Saved copy to …` + `[Show in folder]` + `[Copy path]` + `[×]`). Uses a quiet `1 px border` top hairline rather than a full-width amber line.
6. **Band 5 — `DeliveryFooter` (`52 px` 1-row @ `1.0×`; deterministic `124 px` 2-row `placeFooter()` @ `150%`):** Normal `Ui::scaled(36)` controls (`36 px` @ `1.0×`, `54 px` @ `150%`). Left: `Discard…` + status summary (`Not uploaded · m:ss.s · ~X MB`; **`Not uploaded` is invariant and never dropped at any width or scale**, `visual-language.md:441–442`). Right cleanly separates **Output Settings** (`[Audio]`, `[Format ▾]` — applying to both Save and Upload) by a vertical divider from **Delivery Actions** (`[↓ Save a copy…]`, `[Destination · Mode ▾]`, `[Encrypt]`, `[↑ Upload]`). At `150%`, Row 1 holds `Not uploaded` + Output Settings (`[Audio]`, `[Format ▾]`) and Row 2 holds `Discard…` + Delivery Actions (`[↓ Save a copy…] | [Destination ▾] [Encrypt] [↑ Upload]`). During export (`exporting-dark.png`), all Band 5 controls remain **visibly disabled in place** (`visual-language.md:202–203`).

---

## 2. Exact `Theme::Palette` Tokens & Honest Qt 6 Implementation Scope

All colors come verbatim from `src/ui/Theme.cpp` and `src/ui/Ui.cpp` `mix()` formulas. Every rounded fill, outline, and clip uses `Ui::paintRoundedBox`, `Ui::roundedClip`, or `Ui::roundedPath` (`src/ui/RoundedBox.h` — solid `OddEvenFill` rings only, zero dashed rounded borders, zero `drawRoundedRect`, zero CSS `border-radius`).

| Token / Formula | Dark (`Theme::Palette::dark`) | Light (`Theme::Palette::light`) | Usage |
| --- | --- | --- | --- |
| `well` | `#121212` | `#EDEDEA` | Band 2 canvas, `TimecodeEdit` & `BlurRadius` recessed input fill, progress & overview tracks |
| `bg` | `#191919` | `#FFFFFF` | Band 1, Band 4, primary button text (`onPrimary = bg`) |
| `surface` | `#202020` | `#F5F5F2` | Band 3, Band 5, `EditsDrawer`, Band 4.5 info notice |
| `surfaceRaised` | `#2A2A2A` | `#FFFFFF` | `secondary` buttons, delivery triggers, `Here` pills, `QMenu` surface |
| `selected` | `#333230` | `#ECEBE6` | Checked `quiet` toggles (`Select`, `Edits · N`, `Skim`, `Snap`, **Audio ON**), selected drawer/menu rows |
| `controlStroke` (`mix(border, borderStrong, 0.35)`) | `#464646` | `#C5C5C0` | `1 px` solid hairline on `secondary` buttons, delivery triggers, `QMenu` edges |
| `controlOutline` | `#7C7C78` | `#82827B` | `1 px` `≥ 3.3:1` input boundary on `TimecodeEdit` & `BlurRadius`, armed tool outline |
| `accent` / `onAccent` | `#E8B66D` / `#24201A` | `#8F5B20` / `#FFFFFF` | `SegmentTrack` `24×2 px` bar, active trim/cover/cut selection, indeterminate bar, overview playhead, focus rings |
| `uiAccentWhenOn` (`mix(selected, accent, 0.20)` / `mix(borderStrong, accent, 0.70)`) | `#574C3C` / `#C5A26F` | `#D9CEBE` / `#8F6A3F` | **Reserved strictly for opt-in `Encrypt` ON** (`Ui.cpp:190`, `PageComposer.cpp:1024–1027`) |
| `primary` | `#DEDED8` | `#292926` | `[↑ Upload]` primary action fill (text = `bg`) |
| `warning` / `warningSurface` | `#E8B66D` / `#332C22` | `#8F5B20` / `#EEE5D8` | Band 1 Blur warning, Band 4.5 warning notices, warning icon glyphs |
| `success` / `successSurface` | `#91BCA2` / `#29372E` | `#386A4B` / `#DFEDE3` | Band 4.5 saved-copy receipt |
| `text` / `textSecondary` / `textMuted` / `textDisabled` | `#F0F0EC` / `#C4C4BF` / `#AAAAA6` / `#7B7B77` | `#292926` / `#484844` / `#62625B` / `#878780` | Exact put.gd ink hierarchy |

### Unambiguous Toggle Polarity & Calm Posture
- **Opt-in `Encrypt` ON:** The **only** control using `uiAccentWhenOn` amber fill/stroke. `[⚠ Destination ▾]` uses standard neutral `secondary` styling with an amber `⚠` icon inside (never an amber button border/fill).
- **Audio toggle (`System audio` / `Microphone` / `System audio and microphone`), `Skim`, `Snap`, `Select`, `[≡ Edits · N]`:** Native **`quiet` checkable** (`selected` fill, `0 px` border, active icon when ON; transparent, muted icon, `textSecondary` when OFF — proven side by side in `open-dark.png` vs. `saved-audio-off-dark.png`). This guarantees **Audio ON never looks identical to `Encrypt` OFF** (`secondary` `surfaceRaised` + `1 px controlStroke`), and idle recordings open with **zero glowing amber boxes**.
- **Armed placement tools (`Redact`, `Blur` in `placing-dark.png` / `arm-blur-dark.png`):** `selected` fill + `1 px controlOutline` + Medium label (zero focus-mimicking amber borders on buttons).

### Explicit Qt 6 Implementation Scope (Stock `Ui::Style` vs. Local Helpers)
1. **Stock `Ui::Style`:** Band 1 & Band 5 `quiet`, `secondary`, `primary`, `textAction`, and `uiAccentWhenOn` buttons; Band 1 `Ui::SegmentTrack`; `QMenu` item painting (`CE_MenuItem` with `7 px` exclusive checked dot, empty unchecked gutter, and `\t`-separated muted metadata via `Ui.cpp:1440–1488`).
2. **Targeted `ReviewWindow` / `Ui` extensions (all painted with `Ui::paintRoundedBox` & `Theme::Palette`):**
   - **Window chrome:** Drop `WindowHeader::install` in `ReviewWindow.cpp:985` so `ReviewWindow` uses the native OS title bar and Band 1 sits directly at `y = 0` of the Qt client area.
   - **Menu edge hairline (`PE_PanelMenu`):** Add a `1 px controlStroke` outline to `PE_PanelMenu` (or on `FormatMenu`/`DestinationMenu`) so Light-mode `#FFFFFF` `surfaceRaised` menus stay cleanly bounded against `#FFFFFF` `bg` with zero drop shadows.
   - **`TimecodeEdit` & `putgd::BlurRadius`:** `TimecodeEdit` (`ReviewWindow`-local `QLineEdit`, `setFrame(false)`) paints recessed `well` fill + `1 px controlOutline` via `Ui::paintRoundedBox` without altering global `Ui::Style::field()`; `Blur` strength reuses `putgd::BlurRadius` (`src/ui/BlurRadius.h`) styled identically with direct numeric typing + up/down steppers.
   - **Compact `SegmentTrack` & 3-part Zoom cluster:** Band 3's compact `SegmentTrack` explicitly sets button heights to `Ui::scaled(Metric::controlCompact) - Metric::segmentInset` (`24 px` @ `1.0×`, `38 px` @ `150%`); Band 4's `[− | Fit all ▾ | +]` is a lightweight `ReviewWindow`-local composite widget with `≥ 32 px` stepper buttons.
   - **Trim click selection (`FilmstripTimeline.cpp:2145`):** Clicking a trim bracket body (without dragging past the drag threshold) selects `Trim` directly so `trim-dark.png` is reachable from the timeline even when `EditsDrawer` is closed.
   - **Notice strips:** Band 1 `ReviewNoticeStrip` and Band 4.5 wrapping `DeliveryNoticeBar` are custom `QFrame`s painted via `Ui::paintRoundedBox` with neutral `secondary` action buttons.
3. **Wheel-safety (`tests/ci/test_wheel_input.py`):** `TimecodeEdit`, `putgd::BlurRadius`, speed button, and timeline zoom use `Ui::wheelSafe<T>()`; Format and Destination triggers are `QPushButton`s (never raw `QComboBox`), so the mouse wheel over closed controls never changes values.

---

## 3. Band 3 Hierarchy, Boundary Controls & Timeline/Cover Precision

- **Four-Tier Surface Separation (`WorkbenchBar`):** (1) Recessed `well` + `1 px controlOutline` editable fields (`TimecodeEdit`, `BlurRadius`), (2) Raised `surfaceRaised` + `1 px controlStroke` buttons (`[▶]`, `[Here]`, `[Cut]`, `[Redact]`, `[Blur]`, `[▶ Play across]`, `[↺ Restore]`, `[↺ Reset]`, `[Cancel]`), (3) Borderless `quiet` utility icons (`[⇤]`, `[⇥]`, `[frame-back]`, `[frame-forward]`, `[🗑 Remove]`/`[🗑]`), and (4) Unboxed labels (`Output`, `Source`, `Starts`, `Ends`, `Strength`). Crisp `1 px` group dividers (`ctx-sep`) separate every section.
- **Half-Open `[start, end)` Boundary Honesty:** `[⇤]` and `Starts [Here]` disable within `frameUs() / 2` of `Starts` (`trim-dark.png`, `blur-light.png`). For half-open Cut `[0:13.0, 0:19.5)` (`compact-dark.png`), when the playhead sits on `0:19.5` (the first *kept* frame after the cut), `[⇥]` ("Kept frame after cut") disables as already there, while `Ends [Here]` stays **enabled** to allow a valid 1-frame cut extension (`shownFrameEnd()`); `Ends [Here]` disables only when the playhead sits on `end - 1 frame`.
- **Thin Single-Line Cover Handles & Pale Video Proof:** Covers `< 26 px` tall paint `5.5×5.5 px` corner handles + `4×9 px` `W`/`E` vertical pill handles with zero protruding `N`/`S` grips at rest (`STORAGE_ENDPOINT` stays 100% clear; `±4 px` `SizeVerCursor` hit zones remain active). Dual-contrast rings (`#E8B66D` + `#121212` inner/outer halos) prove legibility on bright light-theme frames (`blur-light.png`).
- **Coincident Cut Edge + Playhead (`compact-dark.png`) & Index-Preserving Narrow Bars:** Paints a `1 px #121212` separator + `2 px accent` edge beside the `2 px #F5F5F2` playhead stem so neither erases the other; narrow cover bars switch cleanly from `Redaction 1` / `Blur 2` to **`R1` / `B2`** (never clipping to `"Bl…"`).

---

## 4. `EditsDrawer`, Native Menus & Delivery Contracts

- **`EditsDrawer` (`QHBoxLayout` Sibling):** Docks at `x = 0..248` (`340 px` @ `150%`) beside `FilmstripTimeline`, reflowing the timeline horizontally so `Fit all` keeps `0:00–end` visible. `↑/↓` and single-click live-browse without closing; `Enter` closes and focuses Band 3's primary inspector control (`Enter focus inspector`); `Esc`/`E`/clicking Band 2 closes; `Delete` removes a focused cover (or reminds `"Delete doesn't restore a cut — use Restore or Ctrl+Z"` on a cut). Zero unguarded inline row delete/reset buttons.
- **`FormatMenu` (`format-dark.png`, `406×157 px`) & `DestinationMenu` (`export-dark.png`, `386×98 px`):** Flat radio `QMenu`s anchored `2 px` directly above their Band 5 triggers (native Wayland `xdg_positioner`, opening downward below Band 5 when monitor space permits). In `export-dark.png`, `DeliveryNoticeBar` packs `[↑ Upload to Litterbox instead]` directly beside the warning text on the left (`x ≈ 470..670`), so opening `DestinationMenu` on the right (`x = 1042..1428`) never occludes the recovery button.
- **Verbatim Catalog Copy (`core.toml` / `record.toml`):**
  - Estimated over-limit: `"This clip may be about %{size}. %{destination} accepts files up to %{limit}."` + `"Upload to %{label} instead"` (`core.destination_rules.subject_may_be`, `core.destination_rules.accepts`, `record.review_window.upload_to_label_instead`).
  - Exact over-limit: `"This clip is %{size}. %{destination} accepts files up to %{limit}."` + `"Upload to %{label} instead"` (`[↑ Upload]` disabled).
  - Inline-only `> 64 MB` encryption refusal (Presigned S3/R2, Authorized B2, Signed GCS, non-image Custom HTTP): `"Encrypted, this recording uploads as a page with a data file beside it, which %{label}'s links can't serve. Turn off Encrypt or choose another destination."` + `"Upload to %{eligible} instead"` (`record.review_window.encrypted_recording_uploads_as_a`; `[↑ Upload]` enabled on estimates, disabled on exact exported sizes like `86.4 MB` in `zoomed-lanes-dark.png`).
  - Never-encrypting destinations (`#2145` — Catbox, Litterbox, Proton Drive, Nextcloud, Dropbox, Google Drive, SFTP without Link address, Imgur, Images-only HTTP, Uguu): **`Encrypt` is hidden** (`shown == false`). Capable-but-untested / `private` destinations (`#2118`): clickable `secondary` `Encrypt` surfacing `encryptReason_` in `DeliveryNoticeBar`.
  - Audio privacy (`microphone-and-clicks.md`): Silent captures hide `Preview is silent` and the audio toggle; `Microphone` is invariant at every width/scale; `System audio and microphone` stays full at `≥ 1200 px` (including `1440×900 @ 150%`) and compresses to **`Audio + mic`** at `< 1200 px` (including `1100×700 @ 150%`, proven in `text-150-blur-compact-dark.png`); `GIF`/`WebP` disable the toggle while preserving its truthful source label and `audioIntent_` in memory.
  - Format caveats: `MP4 (H.265)` surfaces `"Use MP4 (H.264) for broader playback compatibility."` + `[Use MP4 (H.264)]`; `GIF`/`WebP` `> 60 s` kept duration blocks both `Save a copy…` and `Upload` with `[Keep the first 60 s]` (`trimToLimit`) + `[Use MP4 (H.264)]`.

---

## 5. Exact Qt Client-Area Geometry & Genuine `PUTGD_TEXT_SCALE=1.5` Budget

Heights measure the Qt client area inside the native OS title bar. At `150%` text scale, merging Band 4's Header into Band 3 Row 1 reduces fixed chrome by `64 px` (`496 → 432 px`), keeping `Band 2` at **`268 px` (`Fit · 23%`)** on `1100×700 @ 150%` and **`≥ 204 px ≥ 180 px`** even under a wrapped `64 px` `DeliveryNoticeBar`.

| Band / Client Metric | `1440×900 @ 1.0×` Open / Edit / Trim / Cut / Zoom | `1440×900 @ 1.0×` w/ `DeliveryNoticeBar` | `1100×700 @ 1.0×` Edit / Blur / Cut / Drawer | `1100×700 @ 1.0×` w/ `DeliveryNoticeBar` | `1440×900 @ 150%` Edit (Merged Header) | `1100×700 @ 150%` Edit & Blur (Merged Header) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Band 1 (`StudioToolBar`)** | `48 px` | `48 px` | `48 px` | `48 px` | **`64 px`** | **`64 px`** |
| **Band 2 (`FrameView`, min `180`)** | **`564 px`** (`Fit · 51%`, **`0 px` shift**) | **`520 px`** (`Fit · 47%`) | **`364 px`** (`Fit · 33%`, **`0 px` shift**) | **`320 px`** (`Fit · 29%`) | **`468 px`** (`Fit · 42%`) | **`268 px`** (`Fit · 23%`, `≥ 180`) |
| **Band 3 (`WorkbenchBar`)** | `44 px` | `44 px` | `44 px` | `44 px` | **`96 px`** (Row 1 + Timeline Header; Row 2 Inspector) | **`96 px`** (2 rows) |
| **Band 4 (`FilmstripTimeline`)** | **`192 px`** (invariant; `strip 114/84/58`) | **`192 px`** | **`192 px`** (invariant) | **`192 px`** | **`148 px`** (invariant; `strip ≥ 56`) | **`148 px`** (invariant; `strip ≥ 56`) |
| **Band 4.5 (`DeliveryNoticeBar`)** | `0 px` | `44 px` (wraps if long) | `0 px` | `44 px` (wraps if long) | `0 px` | `0 px` (up to `64 px` wrapped → `Band 2 = 204 px ≥ 180`) |
| **Band 5 (`DeliveryFooter`)** | `52 px` | `52 px` | `52 px` | `52 px` | **`124 px`** (2 rows: Output settings / Delivery actions) | **`124 px`** (2 rows) |
| **Client Height Sum** | **`900 px`** | **`900 px`** | **`700 px`** | **`700 px`** | **`900 px`** | **`700 px`** |

---

## 6. Rendered State Index (20 States)

| Render | Viewport & Theme | Key Behaviors Verified |
| --- | --- | --- |
| `open-dark.png` / `open-light.png` | `1440×900` Dark / Light | Calm idle posture (zero amber boxes), `Cut` disabled, `quiet active` Audio ON distinct from `secondary` Encrypt OFF, Output Settings `|` Delivery Actions grouping, `recording time` ruler caption. |
| `select-time-dark.png` | `1440×900` Dark | Dashed `1.5 px` time-selection marquee, Band 1 `[Cut]` enabled, Band 3 Time Selection inspector (`Selected 0:08.2 – 0:12.6 · 4.4 s | Cut · Redact · Blur · Clear`). |
| `trim-dark.png` | `1440×900` Dark | WYSIWYG `0:02.6` frame (zero out-of-range covers), Band 3 Trim inspector (`Starts` disabled at `0:02.6`), crisp Trim frame highlight, `0 px` stage shift vs `open-dark.png`. |
| `edit-dark.png` / `edit-light.png` | `1440×900` Dark / Light | `0 px` stage shift (`Fit · 51%`), 4-tier Band 3 (`well` inputs, raised `Here` buttons, labeled `Remove`), thin-frame `W`/`E` handles, playhead painted over cover bar, `uiAccentWhenOn` strictly on `[🔒 Encrypt]`. |
| `placing-dark.png` / `arm-blur-dark.png` | `1440×900` Dark | Calm neutral armed `[Redact]`/`[Blur]`, dual-contrast drag guide, Band 1 Blur warning with `[Switch to Redact]` during placement, `[Cancel]` in Band 3, `Save a copy…`/`Upload` disabled. |
| `blur-light.png` | `1440×900` Light | Pale light-theme desktop frame proof, `putgd::BlurRadius` (`16 px ▲▼`), zero duplicate Band 1 convert button, honestly disabled `[⇤]` and `[Here]` at `0:22.1`. |
| `blur-compact-light.png` | `1100×700` Light | Band 1 tools **stay 100% labeled** alongside full Blur warning (zero pointer jump!), full `Output 0:13.0 / 0:20.3`, `putgd::BlurRadius`, full `Not uploaded · 0:20.3 kept · ~14.2 MB`. |
| `export-dark.png` | `1440×900` Dark | Flat `DestinationMenu` anchored `2 px` above calm `[⚠ Catbox ▾]`, verbatim `core.toml` warning + left-packed `[↑ Upload to Litterbox instead]` 100% uncovered, `Encrypt` hidden (`#2145`). |
| `format-dark.png` | `1440×900` Dark | Flat 5-item `FormatMenu` anchored `2 px` above `[🎬 MP4 · H.264 ▾]` (`0 px` Band 3 overlap). |
| `limit-compact-dark.png` | `1100×700` Dark | Simultaneous Band 1 labeled tools + full Blur warning + Band 4.5 verbatim Catbox warning + full `Output 1:41.0 / 2:47.3` + consistent `Redaction 1` label. |
| `exporting-dark.png` | `1440×900` Dark | Indeterminate `Saving MP4 copy…` in Band 4.5 while all Band 5 delivery controls remain visibly disabled in place (`visual-language.md:202–203`, zero fake `%`, zero destructive `Cancel`). |
| `saved-audio-off-dark.png` | `1440×900` Dark | Audio-OFF (`quiet` transparent `🔇 System audio`), excluded playhead readout (`Output 0:10.4 / 0:20.3 · excluded` inside Cut), `successSurface` Saved-copy receipt (`Show in folder`, `Copy path`, `×`). |
| `compact-dark.png` | `1100×700` Dark | `QHBoxLayout` `EditsDrawer` reflowing `FilmstripTimeline` (`0:00–0:32` `Fit all` + `0:02.6` Trim In 100% visible), full `Output 0:10.4 / 0:20.3`, half-open `[⇥]` disabled & `[Here]` enabled at `0:19.5`, coincident Cut+playhead seam, `B2` label. |
| `zoomed-lanes-dark.png` | `1440×900` Dark | WYSIWYG active `Redaction 1` + `Blur 2` on frame at `0:10.4`, playhead painted over both cover bars, overview playhead tick at `32.5%`, right-pinned `[+1]`, exact `86.4 MB` Presigned S3 refusal with `[↑ Upload]` disabled. |
| `text-150-dark.png` | `1440×900` Dark `150%` | Merged Band 4 Header into Band 3 Row 1 (`Band 2 = 468 px`, `Fit · 42%`), `54 px`/`42 px` controls, Row 1 Output Settings (`System audio and microphone`, `MP4 · H.264`) / Row 2 Delivery Actions (`Save a copy… | Dest · Encrypt · Upload`). |
| `text-150-compact-dark.png` | `1100×700` Dark `150%` | Merged Header (`Band 2 = 268 px`, `Fit · 23%`), labeled Band 1 tools + arrow-key cue, `Source` preserved on Row 2, `Not uploaded` + unabbreviated `Microphone` on Band 5 Row 1, `R1`/`B2` bars. |
| `text-150-blur-compact-dark.png` | `1100×700` Dark `150%` | Worst-case `1100×700 @ 150%` Blur stress proof: adaptive icon-only `54 px` Band 1 tools + wrapped 2-line Blur warning, `putgd::BlurRadius` (`16 px ▲▼`) fitting Band 3 Row 2 with zero overflow, `Audio + mic` on Row 1, `Band 2 = 268 px ≥ 180 px`. |
