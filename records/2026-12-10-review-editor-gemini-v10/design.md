# Recording Review Window Redesign Specification

## 1. Design Thesis & Architecture

The recording review window (`ReviewWindow`) presents a **Full-Width, Five-Band Screening Workbench** that retires the permanent `280 px` right tutorial sidebar (`ReviewPanel`) and consolidates header and tool chrome into one calm strip. At `1440×900` client area, the 16:9 video canvas occupies **`564 px` height (`974×548 px`, `Fit · 51%`, `+41%` video area over the legacy sidebar layout)** while keeping every editing, accessibility, wheel-safety, keyboard, and `recording.review` agent capability in native Qt 6 Widgets (Qt 6.4.2+).

Every zone obeys strict **domain separation**, **calm sovereign posture**, and **honest put.gd Qt 6 implementation** (`src/ui/Theme.cpp`, `src/ui/Ui.cpp`, `src/ui/RoundedBox.h`, `src/ui/IconArt.h`):

1. **Band 1 — `StudioToolBar` (`48 px` @ `1.0×`, `64 px` @ `150%`):** Canvas tools (`Select`, one-shot action `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), a reserved center slot **exclusively for canvas, editing, and preview warnings** (reversible-blur warning, frame-decode error, `500 MB` recording cap, transient edit notes), and the viewer zoom `Ui::SegmentTrack` (`Fit · N% | 100%`). Uses normal `Ui::scaled(36)` controls (`36 px` @ `1.0×`, `54 px` @ `150%`). `Cut` is a non-checkable action button (`QToolButton`, `checkable = false`), honestly disabled whenever no time selection is active or while placing a cover (`overlay-and-review.md:158`). Tool labels stay visible across `1440×900`, `1100×700`, and `1100×700 @ 150%`, collapsing to `36×36 px` (`54×54 px` @ `150%`) icon-only buttons **only** when a Band 1 warning requires horizontal room at narrow widths (`< 1240 px` @ `1.0×` or `< 1440 px` @ `150%`), keeping the warning copy invariant.
2. **Band 2 — `FrameView` Video Stage (`flex`, min `320×180`):** Full-width `Theme::Palette::well` canvas. Because Band 4 holds an invariant fixed height per text scale, Band 2 has **`0 px` vertical stage shift across all editing, cover-lane (`0 → 1 → 2` lanes), and timeline-zoom states** (`564 px` `Fit · 51%` at `1440×900`, `364 px` `Fit · 33%` at `1100×700`). Only when a rare Band 4.5 `DeliveryNoticeBar` opens (`~5%` of clips: over-limit estimate, exact-size refusal, `> 64 MB` presigned-encrypt refusal, H.265 caveat, GIF `> 60 s` refusal) does Band 2 explicitly trade that strip height (`44 px` single-line, wrapping cleanly if needed) so delivery notices sit `0 px` above `Upload` without covering recorded video content.
3. **Band 3 — `WorkbenchBar` (`44 px` 1-row @ `1.0×`; invariant `96 px` 2-row @ `150%`):** Uses `uiDensity = "compact"` (`Ui::scaled(28)` → `28 px` @ `1.0×`, `42 px` @ `150%`) to pair Playback Transport & `Output` clock on the left with a **left-aligned Contextual Inspector** (`Time Selection`, `Trim`, `Redaction`, `Blur`, `Cut`, `Placing`, or `Exporting`) immediately above the filmstrip. At `150%` text scale (`1440×900` and `1100×700`), Band 3 Row 1's right slot holds active keyboard-ownership cues (`Arrows move the box · Esc for frames`) so mode cues never vanish on compact `150%` windows.
4. **Band 4 — Invariant-Height `FilmstripTimeline` + `QHBoxLayout` Sibling `EditsDrawer` (`192 px` @ `1.0×`, `212 px` @ `150%`):**
   - **Timeline Header (`36 px` @ `1.0×`, `47 px` @ `150%`, compact controls):** Far-left `[≡ Edits · N]` (hidden when `N == 0`), `Source m:ss.s` (shown only when trim or cuts diverge from source), `🔇 Silent preview` (hidden on silent captures), passive center keyboard-ownership cue (`Arrows move the box · Esc for frames`, or `↑/↓ browse edits · Enter focus inspector · Esc close` while `EditsDrawer` is open), and right-aligned calm `quiet` `[Skim]` & `[Snap]` toggles plus `[− | Fit all ▾ | +]` (`≥ 32 px` stepper targets).
   - **Invariant Vertical Budget (`0 px` stage shift):** Internally allocates `stripHeight` from `114 px` (`0` lanes) → `84 px` (`1` lane) → `58 px ≥ 56 px` (`2` lanes + `8 px` zoom overview) at `1.0×`, and `120 → 84 → 56 px` at `150%`.
   - **Horizontal Reflow `EditsDrawer` (`248 px` @ `1.0×`, `340 px` @ `150%`):** Placed in a `QHBoxLayout` as the left sibling of `FilmstripTimeline`'s body (`x = 0..248` for `EditsDrawer`; `x = 249..width` for ruler, rail, filmstrip, and cover lanes). Opening `EditsDrawer` reflows `FilmstripTimeline` beside it so **`Fit all` keeps `0:00` through end (`0:32`, including the `0:02.6` Trim In bracket) 100% visible**, with **`0 px` video overlap** and **`0 px` Band 3 overlap**.
5. **Band 4.5 — `DeliveryNoticeBar` (`min-height: 44 px` @ `1.0×`, `52 px` @ `150%`; wraps cleanly to 2 lines when needed; `0 px` hidden when clear):** Full-width wrapping notice strip docked **`0 px` directly above Band 5 (`DeliveryFooter`)**.
6. **Band 5 — `DeliveryFooter` (`52 px` 1-row @ `1.0×`; deterministic `124 px` 2-row `placeFooter()` @ `150%`):** Normal `Ui::scaled(36)` controls (`36 px` @ `1.0×`, `54 px` @ `150%`). Left: `Discard…` + status summary (`Not uploaded · m:ss.s · ~X MB`; **`Not uploaded` is invariant and never dropped at any width or text scale**, per `visual-language.md:441–442`). Right: Local save cluster (`[Audio]`, `[Format ▾]`, `[↓ Save a copy…]`) separated by a hairline divider from Remote upload (`[Destination · Mode ▾]`, `[Encrypt]`, `[↑ Upload]`).

---

## 2. Exact `Theme::Palette` Tokens & Honest Qt 6 Implementation Scope

All colors come verbatim from `src/ui/Theme.cpp` and `src/ui/Ui.cpp` `mix()` formulas. Every rounded box, outline, and clip uses `Ui::paintRoundedBox`, `Ui::roundedClip`, or `Ui::roundedPath` (`src/ui/RoundedBox.h` — solid `OddEvenFill` rings only, zero dashed rounded borders, zero `drawRoundedRect`, zero CSS `border-radius`).

| Token / Formula | Dark (`Theme::Palette::dark`) | Light (`Theme::Palette::light`) | Usage |
| --- | --- | --- | --- |
| `well` | `#121212` | `#EDEDEA` | Band 2 canvas, `TimecodeEdit` recessed input fill, progress & overview tracks |
| `bg` | `#191919` | `#FFFFFF` | Band 1, Band 4, primary button text (`onPrimary = bg`) |
| `surface` | `#202020` | `#F5F5F2` | Band 3, Band 5, `EditsDrawer` |
| `surfaceRaised` | `#2A2A2A` | `#FFFFFF` | `secondary` buttons, delivery triggers, stock `Ui::Style` `QMenu` (`PE_PanelMenu`) |
| `selected` | `#333230` | `#ECEBE6` | Checked `quiet` tools (`Select`, `Edits · N`, `Skim`, `Snap`), selected drawer/menu rows |
| `controlStroke` (`mix(border, borderStrong, 0.35)`) | `#464646` | `#C5C5C0` | `1 px` solid hairline on `secondary` buttons & delivery triggers (`Ui.h:77`) |
| `controlOutline` | `#7C7C78` | `#82827B` | `1 px` `≥ 3.3:1` input boundary on `TimecodeEdit` & focus/radio chrome (`Ui.h:80`) |
| `accent` / `onAccent` | `#E8B66D` / `#24201A` | `#8F5B20` / `#FFFFFF` | `SegmentTrack` `24×2 px` bar, active trim/cover/cut selection, indeterminate bar, focus rings |
| `uiAccentWhenOn` (`mix(selected, accent, 0.20)` / `mix(borderStrong, accent, 0.70)`) | `#574C3C` / `#C5A26F` | `#D9CEBE` / `#8F6A3F` | **Reserved strictly for opt-in `Encrypt` ON** (`Ui.cpp:190`, `PageComposer.cpp:1024–1027`) |
| `primary` | `#DEDED8` | `#292926` | `[↑ Upload]` primary action fill (text = `bg`) |
| `warning` / `warningSurface` | `#E8B66D` / `#332C22` | `#8F5B20` / `#EEE5D8` | Band 1 Blur warning, Band 4.5 `DeliveryNoticeBar`, armed tool highlight |
| `text` / `textSecondary` / `textMuted` / `textDisabled` | `#F0F0EC` / `#C4C4BF` / `#AAAAA6` / `#7B7B77` | `#292926` / `#484844` / `#62625B` / `#878780` | Exact put.gd ink hierarchy |

### Calm Toggle Restraint (Zero Idle Amber Clutter)
- **Opt-in `Encrypt` ON:** The **only** control using `uiAccentWhenOn` (`#574C3C` / `#C5A26F` Dark, `#D9CEBE` / `#8F6A3F` Light), matching `PageComposer.cpp:1024–1027`.
- **Always-on timeline utilities (`Skim`, `Snap`), canvas tools (`Select`), and `[≡ Edits · N]`:** Native `quiet` checkable (`selected` fill, `0 px` border, `QFont::Normal` when ON; transparent when OFF). Idle unedited clips open with **zero glowing amber boxes** competing with the recording.
- **Audio include toggle (`System audio` / `Microphone` / `System audio and microphone`):** Calm `secondary` (`surfaceRaised` + `1 px controlStroke` + active `volume-2`/`mic` icon) when ON; `quiet` transparent + `volume-x`/`mic-off` icon when OFF.
- **`Ui::SegmentTrack` (`Fit · N% | 100%`, `Redact | Blur`):** Transparent segments, `textMuted` OFF, `text` Medium + `24×2 px` `accent` bottom indicator bar ON (`Ui.cpp:1148–1158`).

### Explicit Qt 6 Implementation Boundaries (Stock `Ui::Style` vs. Local `ReviewWindow` Subclasses)
1. **Stock `Ui::Style` (zero custom style changes):** Band 1/5 buttons (`quiet`, `secondary`, `primary`, `textAction`, `uiAccentWhenOn`), Band 1 `Ui::SegmentTrack`, and **both `FormatMenu` and `DestinationMenu`** (`QMenu` painted by `Ui::Style::drawPrimitive(PE_PanelMenu)` in `surfaceRaised` with `10 px` radius and zero drop shadow, `QActionGroup` exclusive checked `7 px` `text` dot with empty unchecked gutter, and `\t`-separated right-aligned muted metadata via `Ui.cpp:1440–1488`).
2. **`ReviewWindow`-local helpers (all using `Ui::paintRoundedBox` & `Theme::Palette`):**
   - `TimecodeEdit` (`QLineEdit` subclass, `setFrame(false)`): paints recessed `well` fill + `1 px controlOutline` (`1.5 px accent` on keyboard focus) locally so global `Ui::Style::field()` (`surfaceRaised`) in Settings/Destinations remains untouched.
   - Band 3 compact `SegmentTrack`: explicitly overrides button heights to `Ui::scaled(Metric::controlCompact) - Metric::segmentInset` (`24 px` @ `1.0×`, `38 px` @ `150%`) after `addButton()`, since `Ui::SegmentTrack::addButton` (`Ui.cpp:2708`) defaults to `Metric::control`.
   - Band 1 `ReviewNoticeStrip` and Band 4.5 wrapping `DeliveryNoticeBar`: custom `QFrame`s painted via `Ui::paintRoundedBox` using `warningSurface` / `dangerSurface` / `successSurface`, with standard neutral `secondary` action buttons (`surfaceRaised` + `controlStroke`, never amber focus-mimicking borders).
3. **Wheel-safety (`tests/ci/test_wheel_input.py`):** Every Band 3/4/5 control that could mutate on wheel (`TimecodeEdit`, `Blur` strength stepper, speed button, zoom control) uses `Ui::wheelSafe<T>()`; Format and Destination triggers are `QPushButton`s (never raw `QComboBox`), so scrolling over closed controls never changes values.

---

## 3. Band 3 Hierarchy, Dual Timebases & Timeline/Cover Edge Craft

### 3.1 Four-Tier Control Hierarchy (`WorkbenchBar`)
- **Tier 1 — Editable `TimecodeEdit` (`Starts` / `Ends`):** Recessed `well` fill + `1 px controlOutline` (`4.47:1` Dark, `3.30:1` Light on `well`), `Qt::IBeamCursor`, `IBM Plex Mono` tabular numerals.
- **Tier 2 — Standalone Action Buttons (`[▶]`, `[Cut]`, `[Redact]`, `[Blur]`, `[▶ Play across]`, `[↺ Restore]`, `[↺ Reset]`, `[Cancel · Esc]`):** Raised `surfaceRaised` fill + `1 px controlStroke`.
- **Tier 3 — Inline Utility Controls (`[⇤]`, `[⇥]`, quiet `[Here]`, `[−]`, `[+]`, `[🗑 Remove]` / `[🗑]`, `[frame-back]`, `[frame-forward]`):** Borderless `quiet` (`Qt::transparent` at rest, `selected` on hover). Replacing cryptic `L`/`J` icons with plain quiet **`Here`** makes `Starts [⇤] [0:22.1] Here` immediately self-evident without hovering while fitting `1100×700` even at `99:59.9`. Subtle `1 px border` group dividers (`ctx-sep`) keep sections visually distinct.
- **Tier 4 — Read-Only Readouts & Labels (`16 px`, `Output`, `Source`, `Starts`, `Ends`, `Strength`):** Plain unboxed text. `Blur` strength renders as `Strength [ −  16 px  + ]` with no box around `16 px`.

### 3.2 Complete Band 3 Inspector States
- **Idle (unedited):** `0:00.0 / 0:32.0 | Drag filmstrip to select · I/O trim · X redact · B blur` (zero `Output` / `Source` prefixes when Output == Source).
- **Time Selection (`select-time-dark.png`):** `Selected 0:08.2 – 0:12.6 · 4.4 s | [✂ Cut] [■ Redact] [💧 Blur] Clear` (paired with dashed `1.5 px accent` timeline marquee and enabled Band 1 `[Cut]`).
- **Trim (`trim-dark.png`):** `Trim | Source Starts [⇤][0:02.6] Here | Ends [⇥][0:29.4] Here | [↺ Reset]`.
- **Redaction / Blur (`edit-dark.png`, `edit-light.png`, `blur-light.png`):** `Redaction 1` / `Blur 2` + compact `[Redact | Blur]` `SegmentTrack` + (`Strength − 16 px +` on Blur) + `Source Starts … Ends …` + `[🗑 Remove]` (`[🗑]` at `< 1200 px` or `150%`).
- **Cut (`compact-dark.png`):** `Cut · 6.5 s left out [▶ Play across] | Source Starts … Ends … [↺ Restore]`.
- **Placing (`placing-dark.png`, `arm-blur-dark.png`):** `Draw the redaction` / `Draw the blur · Source 0:08.2 – 0:12.6 (4.4 s) [Cancel · Esc]`.
- **Exporting (`exporting-dark.png`):** `MP4 (H.264) · System audio · 4 edits applied` (paired with honest indeterminate `Saving MP4 copy…` strip in Band 5 — matching `ReviewWindow::setExporting`, with no fabricated `%` progress and no destructive `cancelLocal()` button).

### 3.3 Honest Disabled Boundary States & Timeline/Cover Precision
- **Disabled at playhead (within `frameUs() / 2`):** `[⇤]` and `Here` disable (`textDisabled`) whenever the playhead already sits on `Starts` (`trim-dark.png` at `0:02.6`, `blur-light.png` at `0:22.1`); `[⇥]` and `Here` disable whenever the playhead sits on `Ends` (`compact-dark.png` at `0:19.5`).
- **Thin single-line covers (`height < 26 px`):** `5.5×5.5 px` corner handles + `4×9 px` `W`/`E` vertical pill handles; zero protruding `N`/`S` grips at rest so adjacent code lines (`STORAGE_ENDPOINT`) stay 100% clear (`±4 px` `SizeVerCursor` hit zones remain active).
- **Dual-contrast canvas rings & pale frames (`blur-light.png`):** `1.5–2 px #E8B66D` bounded by `1 px #121212` inner/outer halos keep covers and drag guides legible on bright white documents and dark terminals alike.
- **Coincident Cut edge + Playhead (`compact-dark.png`):** Inside `stripRect`, paints a `1 px #121212` separator + `2 px accent` edge immediately inside the Cut beside the `2 px #F5F5F2` playhead stem so neither erases the other.
- **Index-preserving narrow cover bars (`compact-dark.png`, `text-150-compact-dark.png`):** Whenever a cover bar's width cannot fit the full name (`Redaction 1` / `Blur 2`), switches cleanly to **`R1` / `B2`** (never clipping to `"Bl…"` or losing its index).
- **Right-pinned `[+N]` overflow chip (`zoomed-lanes-dark.png`):** Flush right of the bottom visible cover lane (`moreRect()`), opening `EditsDrawer` focused on the first hidden cover.

---

## 4. `EditsDrawer`, Native Menus & Delivery Contracts

### 4.1 `EditsDrawer` (`QHBoxLayout` Sibling inside Band 4)
- Toggled by `[≡ Edits · N]` (Band 4 Header left), `E`, or `[+N]`.
- Docks at `x = 0..248` (`340 px` @ `150%`) as the horizontal sibling of `FilmstripTimeline`, reflowing `FilmstripTimeline` into `x = 249..width` (`0 px` video overlap, `0 px` Band 3 overlap, `0:00..end` `Fit all` 100% visible).
- `↑/↓` and single-click immediately select that edit, seek the playhead, update Band 2 and Band 3 live, and keep `EditsDrawer` open. `Enter` closes the drawer and moves keyboard focus directly to Band 3's primary inspector control (`Enter focus inspector`); `Esc` / `E` / clicking Band 2 closes it; clicking Band 4's timeline closes and executes the click; `Delete` removes a focused cover (or shows `"Delete doesn't restore a cut — use Restore or Ctrl+Z"` on a cut). Zero unguarded inline row delete/reset icons.

### 4.2 Stock `Ui::Style` `FormatMenu` & `DestinationMenu`
- **`FormatMenu` (`format-dark.png`, `406×157 px` @ `1.0×`):** Flat 5-item radio `QMenu` (`MP4 (H.264)`, `MP4 (H.265)`, `WebM (VP9)`, separator, `GIF`, `WebP`) with `\t`-aligned compatibility/limit captions. Anchors `2 px` directly above `[🎬 MP4 · H.264 ▾]` (`0 px` Band 3 overlap when flipped upward; opens downward below Band 5 when screen space exists). Zero `1080p60` metadata leak (`overlay-and-review.md:149–150`).
- **`DestinationMenu` (`export-dark.png`, `386×98 px` for 3 destinations):** Flat radio `QMenu` (natively scrollable when 7–21 destinations exist) anchored **`2 px` directly above `[⚠ Catbox · Shared link ▾]`** (`right: 12 px`, genuine Wayland `xdg_positioner` anchor with zero floating detachment across `DeliveryNoticeBar`). Single-destination setups render a plain non-menu label with no dead `▾` chevron.

### 4.3 Provider Encryption (`#2145`/`#2118`/`#2079`), Audio Privacy & Format Caveats
- **Never-encrypting destinations (`#2145` — Catbox, Litterbox, Proton Drive, Nextcloud, Dropbox, Google Drive, SFTP without Link address, Imgur, Images-only HTTP, Uguu):** **`Encrypt` is hidden** (`shown == false`; never shows `"Encrypt ≤ 64 MB"` on Catbox/Litterbox). Turn-off exception keeps it visible only if `on == true` was inherited before link support disappeared.
- **Capable but setup/mode missing (`#2118` — untested Test check or `private` mode):** Visible clickable `secondary` button (`lock-open`, plain label `Encrypt`); clicking keeps it unchecked and surfaces exact `encryptReason_` in `DeliveryNoticeBar` (`tone = "info"`).
- **Capable & ready (`#2079`):** Public S3/R2/B2/GCS, plain WebDAV, and SFTP with Link address encrypt up to `2 GB`. Presigned S3/R2, Authorized B2, Signed GCS, and non-image Custom HTTP encrypt inline up to `64 MB`; above `64 MB`, `DeliveryNoticeBar` shows the exact plain-English catalog string (`record.toml:1620`): `"Encrypted, this recording uploads as a page with a data file beside it, which %{label}'s links can't serve. Turn off Encrypt or choose another destination."` plus `[↑ Upload to %{eligible} instead]`. On estimated sizes `[↑ Upload]` remains enabled; on exact exported sizes (`86.4 MB` in `zoomed-lanes-dark.png`), `[↑ Upload]` is honestly disabled (`uploadBlocked() == true`).
- **Audio-source privacy (`microphone-and-clicks.md`, `voice.md`):** Silent captures hide both `Silent preview` and the audio toggle. `Microphone` is invariant at every width and scale (never shortened to `Audio`). `System audio and microphone` stays unabbreviated at `≥ 1200 px` and on `150%` Row 1 (`Audio + mic` only at `< 1200 px @ 1.0×`). Selecting `GIF`/`WebP` disables the toggle while preserving its truthful source label and `audioIntent_` in memory.
- **Format caveats in `DeliveryNoticeBar`:** `MP4 (H.265)` surfaces non-blocking `"Use MP4 (H.264) for broader playback compatibility."` + `[Use MP4 (H.264)]`; `GIF`/`WebP` `> 60 s` kept duration blocks both `Save a copy…` and `Upload` with `[Keep the first 60 s]` (`trimToLimit`) + `[Use MP4 (H.264)]`.

---

## 5. Exact Qt Client-Area Geometry & Genuine `PUTGD_TEXT_SCALE=1.5` Budget

Heights measure the Qt client area inside the native OS title bar (`ReviewWindow::minimumSize()`). At `PUTGD_TEXT_SCALE=1.5`, Bands 1 and 5 scale to `Ui::scaled(36) = 54 px` (`21 px` body); Band 3 (`96 px` 2-row) and Band 4 Header (`47 px`) use `uiDensity = "compact"` (`Ui::scaled(28) = 42 px`, `20 px` technical). Band 5 deterministically switches to 2 rows (`124 px`, `placeFooter()`), preserving `Not uploaded` on Row 1 and `Discard…` + `Upload` on Row 2.

| Band / Client Metric | `1440×900 @ 1.0×` Open / Edit / Trim / Cut / Zoom (0–2L) | `1440×900 @ 1.0×` w/ `DeliveryNoticeBar` | `1100×700 @ 1.0×` Edit / Cut / Drawer | `1100×700 @ 1.0×` w/ `DeliveryNoticeBar` | `1440×900 @ 150%` Edit (0–2L) | `1100×700 @ 150%` Edit (0–2L) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Band 1 (`StudioToolBar`)** | `48 px` | `48 px` | `48 px` | `48 px` | **`64 px`** | **`64 px`** |
| **Band 2 (`FrameView`, min `180`)** | **`564 px`** (`Fit · 51%`, **`0 px` shift**) | **`520 px`** (`Fit · 47%`) | **`364 px`** (`Fit · 33%`, **`0 px` shift**) | **`320 px`** (`Fit · 29%`) | **`404 px`** (`Fit · 36%`) | **`204 px`** (`Fit · 18%`, `≥ 180`) |
| **Band 3 (`WorkbenchBar`)** | `44 px` | `44 px` | `44 px` | `44 px` | **`96 px`** (2 rows) | **`96 px`** (2 rows) |
| **Band 4 (`FilmstripTimeline`)** | **`192 px`** (invariant; `strip 114/84/58`) | **`192 px`** | **`192 px`** (invariant) | **`192 px`** | **`212 px`** (invariant; `strip ≥ 56`) | **`212 px`** (invariant; `strip ≥ 56`) |
| **Band 4.5 (`DeliveryNoticeBar`)** | `0 px` | `44 px` (wraps if long) | `0 px` | `44 px` (wraps if long) | `0 px` | `0 px` |
| **Band 5 (`DeliveryFooter`)** | `52 px` | `52 px` | `52 px` | `52 px` | **`124 px`** (2 rows) | **`124 px`** (2 rows) |
| **Client Height Sum** | **`900 px`** | **`900 px`** | **`700 px`** | **`700 px`** | **`900 px`** | **`700 px`** |

*Quadruple-stack safeguard (`1100×700 @ 150%` + wrapping `DeliveryNoticeBar`):* `FilmstripTimeline` caps visible cover lanes to `1` (`+N` chip) and relaxes the `FrameView` floor cleanly to `150 px` when a wrapped 2-line notice bar is active, keeping `stripHeight ≥ 56 px` and zero clipped recovery text.

---

## 6. Rendered State Index (18 States)

| Render | Viewport & Theme | Key Behaviors Verified |
| --- | --- | --- |
| `open-dark.png` / `open-light.png` | `1440×900` Dark / Light | Calm idle posture (zero glowing amber toggles), `Cut` disabled without selection, unboxed `Ui::SegmentTrack`, locked `564 px` (`Fit · 51%`) stage. |
| `select-time-dark.png` | `1440×900` Dark | Dashed `1.5 px` time-selection marquee, Band 1 `[Cut]` enabled, Band 3 Time Selection inspector (`Selected 0:08.2 – 0:12.6 · 4.4 s | Cut · Redact · Blur · Clear`). |
| `trim-dark.png` | `1440×900` Dark | Band 3 Trim inspector (`Starts [⇤ dis][0:02.6] Here | Ends [⇥][0:29.4] Here | Reset`), `0 px` stage shift vs `open-dark.png`. |
| `edit-dark.png` / `edit-light.png` | `1440×900` Dark / Light | `0 px` stage shift (`Fit · 51%`), 4-tier Band 3 with quiet `Here` + labeled `Remove`, thin-frame `W`/`E` handles, `uiAccentWhenOn` reserved strictly for `[🔒 Encrypt]`. |
| `placing-dark.png` / `arm-blur-dark.png` | `1440×900` Dark | Armed `[Redact]`/`[Blur]`, dual-contrast drag guide, calm neutral `[Switch to Redact]` in Band 1, `[Cancel · Esc]` in Band 3, `Save a copy…`/`Upload` disabled. |
| `blur-light.png` | `1440×900` Light | Pale light-theme web/docs frame proof (dual-contrast cover ring & two-tone playhead), unboxed `16 px` strength readout, honestly disabled `[⇤]` and `Here` at `0:22.1`. |
| `blur-compact-light.png` | `1100×700` Light | Adaptive icon-only Band 1 tools while Blur warning is active (preserving exact full warning copy), compact `Output 0:13.0`, full `Not uploaded · 0:20.3 kept · ~14.2 MB`. |
| `export-dark.png` | `1440×900` Dark | Stock `Ui::Style` `DestinationMenu` (`surfaceRaised`, zero drop shadow, checked dot only, anchored `2 px` directly above `[⚠ Catbox ▾]`), `DeliveryNoticeBar`, `Encrypt` hidden (`#2145`). |
| `format-dark.png` | `1440×900` Dark | Stock `Ui::Style` flat 5-item `FormatMenu` (`0 px` Band 3 overlap, 1-click H.264/H.265/WebM/GIF/WebP caveats). |
| `limit-compact-dark.png` | `1100×700` Dark | Simultaneous Band 1 full Blur warning + Band 4.5 Catbox limit `DeliveryNoticeBar`, `Encrypt` hidden, cover lane uncovered. |
| `exporting-dark.png` | `1440×900` Dark | Indeterminate `Saving MP4 copy…` strip (matching `ReviewWindow::setExporting`, zero fake `%`, zero destructive `Cancel`), locked editing controls. |
| `compact-dark.png` | `1100×700` Dark | `QHBoxLayout` sibling `EditsDrawer` reflowing `FilmstripTimeline` (`0:00–0:32` `Fit all` + `0:02.6` Trim In 100% visible!), coincident Cut-edge + playhead seam, index-preserving `B2` cover bar. |
| `zoomed-lanes-dark.png` | `1440×900` Dark | Exact `0:32.0` `2×` zoom (`0:04–0:20`, overview `12.5%–62.5%`), 2 cover lanes + right-pinned `[+1]`, exact exported `86.4 MB` Presigned S3 refusal with `[↑ Upload]` honestly disabled. |
| `text-150-dark.png` | `1440×900` Dark `150%` | Genuine `PUTGD_TEXT_SCALE=1.5` (`54 px` / `42 px` controls, 2-row Band 5 `124 px`, arrow-key cue in Band 3 Row 1, unabbreviated `System audio and microphone`). |
| `text-150-compact-dark.png` | `1100×700` Dark `150%` | Labeled Band 1 tools, preserved `Not uploaded · 0:20.3 kept · ~14.2 MB`, preserved `Arrows move the box · Esc for frames`, unabbreviated `Microphone`, index-preserving `R1`/`B2` bars, `Band 2 = 204 px ≥ 180 px`. |
