# Recording Review Window Redesign Specification

## 1. Design Thesis & Architecture

The recording review window (`ReviewWindow`) presents a **Full-Width, Five-Band Screening Workbench** that retires the permanent `280 px` right tutorial sidebar (`ReviewPanel`) and merges header/tool chrome into a single calm band. On initial open at `1440×900`, the 16:9 video canvas expands by **`+45%` area** (`1031×580 px`, `Fit · 54%`, `596 px` stage height) while preserving every editing, accessibility, keyboard, and `recording.review` agent capability in native Qt 6 Widgets (Qt 6.4.2+).

Every surface follows strict **domain separation** and **native put.gd visual grammar** (`src/ui/Theme.cpp`, `src/ui/Ui.cpp`, `src/ui/RoundedBox.h`, `src/ui/IconArt.h`):

1. **Band 1 — `StudioToolBar` (`48 px` @ `1.0×`, `64 px` @ `150%`):** Canvas tools (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), a reserved center slot **exclusively for canvas/editing/preview warnings** (reversible-blur warning, frame-decode error, 500 MB recording cap, transient edit notes), and the viewer zoom `Ui::SegmentTrack` (`Fit · N% | 100%`). Normal `Ui::scaled(36)` controls (`36 px` @ `1.0×`, `54 px` @ `150%`).
2. **Band 2 — `FrameView` Video Stage (`flex`, min `320×180`):** Full-width `Theme::Palette::well` canvas. Switching between Idle, Trim, Cut, Placing, Redaction, Blur, and Exporting produces **`0 px` stage shift**. Dual-contrast cover rings (`#E8B66D` + `#121212` inner/outer halos) and Figma-style thin-frame `W`/`E` vertical pill handles keep single-line covers legible on both dark IDE frames and pale white web/docs frames without protruding over adjacent lines.
3. **Band 3 — `WorkbenchBar` (`44 px` 1-row @ `1.0×`; invariant `96 px` 2-row @ `150%`):** Uses `uiDensity = "compact"` (`Ui::scaled(28)` → `28 px` @ `1.0×`, `42 px` @ `150%`) to pair Playback Transport & `Output` clock on the left with a **left-aligned Contextual Inspector** (`Redaction`, `Blur`, `Cut`, `Trim`, `Placing`, or `Exporting`) immediately above the filmstrip. Enforces a 4-tier visual hierarchy (`TimecodeEdit` recessed `well` input vs. `surfaceRaised` standalone buttons vs. borderless `quiet` utility icons vs. unboxed text readouts).
4. **Band 4 — `FilmstripTimeline` + Left-Docked `EditsDrawer` (`160 px` @ `0` lanes, `184 px` @ `1` lane, `212 px` @ `2` lanes + zoom overview; `stripHeight >= 56 px` invariant):**
   - **Timeline Header (`36 px` @ `1.0×`, `47 px` @ `150%`, compact controls):** Far-left `[≡ Edits · N]` (hidden when `N == 0`), `Source m:ss.s` (shown only when trim or cuts diverge from source), `🔇 Silent preview` (hidden on silent captures), passive center keyboard-ownership cue (`Arrows move the box · Esc for frames`, or `↑/↓ browse edits · Enter edit · Esc close` while `EditsDrawer` is open), and right-aligned `[Skim]`, `[Snap]`, and `[− | Fit all ▾ | +]`.
   - **Left-Docked `EditsDrawer` (`262 px` wide @ `1.0×`, `360 px` @ `150%`):** Opens flush inside Band 4's left body (`0 px` video overlap, `0 px` Band 3 overlap), unifying `↑/↓` and click live-browsing without closing and omitting unguarded inline delete/reset buttons (Band 3 sits directly above with full labeled `Reset` / `Play across` / `Restore` / `Remove`).
5. **Band 4.5 — `DeliveryNoticeBar` (`44 px` @ `1.0×`, `52 px` @ `150%`; `0 px` hidden on ~95% of clips):** Dedicated full-width bar docked **`0 px` directly above Band 5 (`DeliveryFooter`)** for upload-limit estimates, post-export exact-size refusals, inline-only `> 64 MB` encryption notices, H.265 browser compatibility advisories, `GIF`/`WebP` `> 60 s` duration refusals, export failures, and saved-copy receipts. Eliminates domain collision with Band 1's Blur warning, eliminates `800 px` separation from `Upload`, and prevents overflow on long exact-size refusals at `1100×700` and `150%` text.
6. **Band 5 — `DeliveryFooter` (`52 px` 1-row @ `1.0×`; deterministic `124 px` 2-row `placeFooter()` @ `150%`):** Normal `Ui::scaled(36)` controls (`36 px` @ `1.0×`, `54 px` @ `150%`). Left: `Discard…` + status summary (`Not uploaded · m:ss.s · ~X MB`). Right: Local cluster (`[Audio]`, `[Format ▾]`, `[↓ Save a copy…]`) cleanly separated by a hairline divider from Remote Upload (`[Destination · Mode ▾]`, `[Encrypt]`, `[↑ Upload]`).

---

## 2. Exact `Theme::Palette` & `Ui::Style` Tokens (`src/ui/Theme.cpp` & `src/ui/Ui.cpp`)

All fills, outlines, typography, and controls map 1-to-1 onto put.gd's actual `Theme::Palette` and `Ui::Style` implementation. Zero invented colors, zero dashed borders (`Ui::paintRoundedBox` fills solid `OddEvenFill` rings with `Qt::NoPen`), and zero `border-radius` QSS or `QPainter::drawRoundedRect` calls.

| Token / Formula | Dark (`Theme::Palette::dark`) | Light (`Theme::Palette::light`) | Usage |
| --- | --- | --- | --- |
| `well` | `#121212` | `#EDEDEA` | Band 2 canvas, Band 3 `TimecodeEdit` recessed input fill, progress & overview grooves |
| `bg` | `#191919` | `#FFFFFF` | Band 1, Band 4, primary button text (`onPrimary` = `bg`) |
| `surface` | `#202020` | `#F5F5F2` | Band 3, Band 5, `EditsDrawer`, native `FormatMenu` / `DestinationMenu` |
| `surfaceRaised` | `#2A2A2A` | `#FFFFFF` | `secondary` buttons, delivery triggers, radio circles |
| `selected` | `#333230` | `#ECEBE6` | Checked `quiet` tools (`Select`, `Edits · N`), selected drawer/menu rows |
| `controlStroke` (`mix(border, borderStrong, 0.35)`) | `#464646` | `#C5C5C0` | `1 px` solid hairline on `secondary` buttons & delivery triggers (`Ui.h:77`) |
| `controlOutline` | `#7C7C78` | `#82827B` | `1 px` `≥ 3.3:1` input boundary on `TimecodeEdit`, menu/drawer borders, radio circles (`Ui.h:80`) |
| `accent` / `onAccent` | `#E8B66D` / `#24201A` | `#8F5B20` / `#FFFFFF` | `SegmentTrack` `24×2 px` active bar, trim/cover selection, progress fill, focus rings |
| `uiAccentWhenOn` fill (`mix(selected, accent, 0.20)`) | `#574C3C` | `#D9CEBE` | Active stateful toggles (`Encrypt`, Audio, `Skim`, `Snap` — `Ui.cpp:190`) |
| `uiAccentWhenOn` stroke (`mix(borderStrong, accent, 0.70)`) | `#C5A26F` | `#8F6A3F` | `1 px` solid border on active `uiAccentWhenOn` toggles (`6.9:1` Dark, `4.6:1` Light) |
| `primary` | `#DEDED8` | `#292926` | `[↑ Upload]` primary action fill (text = `bg`) |
| `warning` / `warningSurface` | `#E8B66D` / `#332C22` | `#8F5B20` / `#EEE5D8` | Band 1 Blur warning, Band 4.5 `DeliveryNoticeBar`, armed tool highlight |
| `text` / `textSecondary` / `textMuted` / `textDisabled` | `#F0F0EC` / `#C4C4BF` / `#AAAAA6` / `#7B7B77` | `#292926` / `#484844` / `#62625B` / `#878780` | Exact put.gd ink hierarchy |

### Canonical Checkable Idioms (`src/ui/Ui.cpp` Only — Zero Competing Styles)
1. **Quiet Tool Checkable (`visualRole = "quiet"`):** `Select`, `Cut`, `Redact`, `Blur`, `[≡ Edits · N]`. Transparent when OFF; `selected` fill (`0 px` border, `QFont::Normal`) when ON; `warningSurface` + `1 px warning` when armed for placement.
2. **`Ui::SegmentTrack` (`Ui.cpp:1148-1158, 2696-2711`):** `[Fit · N% | 100%]` (Band 1) and `[Redact | Blur]` (Band 3). Zero outer pill container; transparent segments, `textMuted` when OFF, `text` Medium + crisp **`24×2 px` `accent` bottom indicator bar** when ON.
3. **Stateful Toggle (`uiAccentWhenOn = true`, `Ui.cpp:190`, `PageComposer.cpp:1024-1027`):** `Encrypt`, Audio include toggle, `Skim`, `Snap`. `secondary` (`surfaceRaised` + `1 px controlStroke`) when OFF; `quiet` + `uiAccentWhenOn` (`accentOnFill` + `1 px accentOnStroke` + `accent`-tinted glyph, `QFont::Normal`) when ON. Zero `✓` text prefixes, zero font-weight shift, zero dashed borders.

---

## 3. Band 3 Hierarchy, Dual Timebases & Timeline/Cover Edge Craft

### 3.1 Four-Tier Control Hierarchy on `surface` (`WorkbenchBar`)
- **Tier 1 — Editable `TimecodeEdit` (`QLineEdit`, `Starts` / `Ends`):** Recessed **`well`** fill (`#121212` Dark / `#EDEDEA` Light) + **`1 px` solid `controlOutline`** (`4.47:1` Dark, `3.30:1` Light on `well`), `1.5 px` `accent` keyboard focus ring, `Qt::IBeamCursor`, `IBM Plex Mono` tabular numerals. Immediately distinct from buttons in both Light and Dark themes.
- **Tier 2 — Standalone Action Buttons (`[▶]`, `[▶ Play across]`, `[↺ Restore]`, `[Reset]`, `[Cancel]`):** Raised **`surfaceRaised`** fill + `1 px` `controlStroke`.
- **Tier 3 — Inline Utility Icons (`[⇤]`, `[⇥]`, `[pin-start]`, `[pin-end]`, `[−]`, `[+]`, `[🗑]`, `[frame-back]`, `[frame-forward]`):** Borderless `quiet` (`Qt::transparent` at rest, `selected` on hover, `32×28 px` @ `1.0×`, `42×42 px` @ `150%`).
- **Tier 4 — Read-Only Values & Labels (`16 px`, `Output`, `Source`, `Starts`, `Ends`, `Strength`):** Plain unboxed text. `Blur` strength renders as `Strength [ −  16 px  + ]` with zero button box around `16 px`.

### 3.2 Unambiguous Dual Timebases (`Output` vs. `Source`)
- **Unedited clips (`Output == Source`):** Zero extra prefixes (`0:00.0 / 0:32.0` on Band 3 Left; Band 4 Header hides `Source`).
- **Edited clips (`trim` or `cuts` active):**
  - **Band 3 Left** explicitly names **`Output`**: `Output 0:13.0 / 0:20.3` (`≥ 1200 px` and `150%`), or concise `Output 0:13.0` (`< 1200 px` @ `1.0×`, since Band 5 shows `0:20.3 kept` below; tooltip gives full kept & source time). On excluded footage: `Output Excluded`.
  - **Band 3 Right** prefixes edit boundaries with **`Source`** (`Source Starts … Ends …`; omitted only at `< 1140 px @ 150%` where `Source m:ss.s` sits `4 px` below in Band 4 Header).
  - **Band 4 Header** keeps **`Source m:ss.s`** directly above the Source time ruler.

### 3.3 `BoundaryControl` (`pin-start` / `pin-end` & Honest Disabled States)
- Replaces boxed `[▼| Here]` buttons with mirrored `IconArt` **`pin-start`** and **`pin-end`** quiet icon buttons (`32×28 px` @ `1.0×`, `42×42 px` @ `150%`), featuring a ruler-matching pentagon playhead cap separated by a **`2.5`-unit air gap** from the vertical stem + span bracket (`└`/`┘`), eliminating any `T` silhouette and reclaiming `62 px` per inspector.
- **Honest disabled states (within `frameUs() / 2`):** `[⇤]` and `[pin-start]` disable (`textDisabled`, borderless) whenever the playhead already sits on `Starts` (e.g., `Blur 2` at `0:22.1`); `[⇥]` and `[pin-end]` disable whenever the playhead already sits on `Ends` (e.g., `Cut` at `0:19.5`).

### 3.4 Timeline & Cover Canvas Edge Precision
- **Thin single-line covers (`height < 26 px` in view px):** Paint `5.5×5.5 px` corner handles plus **`4×9 px` `W`/`E` vertical pill handles** centered on left/right edges. Zero protruding `N`/`S` pills at rest (keeping adjacent text lines like `STORAGE_ENDPOINT` 100% clear); full `±4 px` `Qt::SizeVerCursor` hit zones remain active with a flush grip on hover.
- **Drag-placement guides & pale video legibility:** Active drag previews draw `1.5 px #E8B66D` bounded by `1 px #121212` inner and outer halos, maintaining `> 10:1` edge legibility on both dark terminals and bright white documents (`blur-light.png`).
- **Selected `Cut` edge coincident with playhead (`compact-dark.png`):** Inside `stripRect`, when `|xAt(edge) - playheadX| <= 3`, paint a `1 px #121212` separator + `2 px accent` vertical edge immediately inside the Cut beside the `2 px #F5F5F2` playhead stem so both remain side by side without erasing the Cut boundary.
- **Right-pinned `[+N]` overflow chip (`zoomed-lanes-dark.png`):** Pinned flush to the right edge of the bottom visible cover lane (`FilmstripTimeline::moreRect()`), clipping adjacent bars at `moreRect.left() - 4 px`. Clicking opens `EditsDrawer` focused on the first hidden cover.

---

## 4. `EditsDrawer`, Lean Native Menus & `DeliveryNoticeBar`

### 4.1 Band 4 Left-Docked `EditsDrawer`
- Toggled by `[≡ Edits · N]` (far-left of Band 4 Header), `E`, or `[+N]`.
- Docks flush inside Band 4's body (`x = 0..262`, `y = headerBottom + 1 .. band4Bottom` at `1.0×`; `360 px` at `150%`), leaving **100% of Band 2 video** and **100% of Band 3** uncovered and keeping `75–82%` of the filmstrip visible to its right.
- **Unified browsing:** Both `↑/↓` and single-click immediately select that edit, seek the playhead, update Band 2 and Band 3 live, and keep `EditsDrawer` open for multi-edit review. `Enter` or double-click closes the drawer while keeping the edit selected; `Esc` / `E` / clicking Band 2 closes it; clicking Band 4's uncovered timeline closes and executes the timeline click. `Delete` removes a focused cover (or shows `"Delete doesn't restore a cut — use Restore or Ctrl+Z"` on a cut).
- **Zero unguarded row delete/reset icons:** Band 3 sits directly above with full labeled actions.

### 4.2 Native Flat `FormatMenu` & `DestinationMenu` (`Qt::Popup`)
- **`FormatMenu` (replaces tabbed `FormatPopover`):** Native flat 5-item radio `QMenu` (`MP4 (H.264)` · `Most compatible`, `MP4 (H.265)` · `Smaller files · Limited browser support`, `WebM (VP9)` · `Browser playback · Older Safari unsupported`, separator, `GIF` · `Up to 60 s, 1280 px, no audio`, `WebP` · `Up to 60 s, 1280 px, no audio`). 1-click switching, invariant height (`408×157 px` @ `1.0×`), zero `1080p60` metadata leak (`overlay-and-review.md:149-150`), and `0 px` overlap with Band 3 or Band 2 even when flipped upward in maximized windows.
- **`DestinationMenu` (replaces card `DestinationPopover`):** Native flat radio `QMenu` (scrollable `QScrollArea` capped at 6 visible rows when 7–21 destinations exist). Zero `1080p60` header and zero duplicated warning footer (`392×98 px` for 3 destinations @ `1.0×`). When flipped upward with `DeliveryNoticeBar` active (`export-dark.png`), anchors `2 px` above `DeliveryNoticeBar` (`y = 704..802`), clearing the ruler ticks (`704`), Band 4 Header (`680`), Band 3 (`644`), Band 2 (`600`), and `DeliveryNoticeBar`'s `[↑ Upload to Litterbox instead (72 h)]` button with **`0 px` overlap**. When only 1 destination exists, the footer shows a plain non-menu label with no dead `▾` chevron.

### 4.3 Dedicated `DeliveryNoticeBar` (Band 4.5)
Sits full-width `0 px` above Band 5 whenever a delivery condition applies (`0 px` hidden otherwise):
- **Estimated over-limit:** `⚠ May be about 416 MB. Catbox max is 200 MB.` + `[↑ Upload to Litterbox instead (72 h)]` (plus optional `[Try H.265]` when H.265 fits). `[↑ Upload]` stays enabled on estimates.
- **Post-export exact-size refusal:** `⚠ Exported file is 214 MB. Catbox max is 200 MB.` + `[↑ Upload to Litterbox instead (72 h)]` (`[↓ Save a copy…]` sits `8 px` below in Band 5, avoiding duplicate buttons; `[↑ Upload]` disables until destination or format changes).
- **Inline-only `> 64 MB` encryption refusal (Presigned S3/R2, Authorized B2, V4-Signed GCS, non-image Custom HTTP):** Uses the exact plain-English catalog string (`record.toml:1620`): `"Encrypted, this recording uploads as a page with a data file beside it, which %{label}'s links can't serve. Turn off Encrypt or choose another destination."` + `[↑ Upload to %{eligible} instead]` when a split-capable encrypting destination exists (`zoomed-lanes-dark.png`).
- **H.265 browser caveat:** Non-blocking warning `"Use MP4 (H.264) for broader playback compatibility."` + `[Use MP4 (H.264)]`.
- **GIF / WebP `> 60 s` kept duration:** Blocking refusal `"%{format} is limited to 60 s and the clip is %{kept}. Trim or cut it to 60 s or less before exporting."` + `[Keep the first 60 s]` (`trimToLimit`) + `[Use MP4 (H.264)]`; disables both `[↓ Save a copy…]` and `[↑ Upload]`.
- **Capable-but-untested / private Encrypt click (`#2118`):** Displays exact `encryptReason_` (`tone = "info"`) in `DeliveryNoticeBar` without opening Settings blindly.
- **Export failure & Saved-copy receipt:** `⚠ Export failed.` + `[Details…]` + `[Try again]` (when retryable); `✓ Saved copy` (`successSurface`) + `[Show in folder]` + `[Copy path]` + `[×]`.

---

## 5. Provider Encryption Truth & Audio-Source Privacy Contracts

### 5.1 Four-State `Encrypt` Contract (`storage-providers.md`, `#2145` / `#2118` / `#2079`)
1. **No upload destination:** `Encrypt` hidden.
2. **Never-encrypting destination (`#2145` — Catbox, Litterbox, Proton Drive, Nextcloud, Dropbox, Google Drive, SFTP without Link address, Imgur, Images-only HTTP, Uguu):** **`Encrypt` is hidden** (`shown == false`; never shows `"Encrypt ≤ 64 MB"` on Catbox/Litterbox rows and never renders a disabled/dashed button). Turn-off exception: if `on == true` was inherited before link support was removed, stays visible solely so the user can turn it off.
3. **Capable type, setup/mode missing (`#2118` — untested Test check or `private` mode on S3/R2/B2/GCS/WebDAV):** Visible and clickable in standard solid `secondary` style (`lock-open`, plain label `Encrypt`, zero dashed borders); clicking keeps it unchecked and displays `encryptReason_` in `DeliveryNoticeBar`.
4. **Capable & ready (`#2079`):** Standard `secondary` (OFF, `lock-open`) ↔ `quiet` + `uiAccentWhenOn` (ON, `lock`). Public S3/R2/B2/GCS, plain WebDAV, and SFTP with Link address encrypt up to `2 GB`; Presigned S3/R2, Authorized B2, V4-Signed GCS, and non-image Custom HTTP encrypt inline up to `64 MB` and trigger the exact `record.toml` `DeliveryNoticeBar` notice above `64 MB`.

### 5.2 Five-State Audio-Source Privacy Contract (`microphone-and-clicks.md`, `voice.md`)
- **Silent capture:** Both Band 4 `Silent preview` and Band 5 audio toggle are hidden.
- **System audio only:** `System audio` (`volume-2` / `volume-x`).
- **Microphone only:** **`Microphone`** (`mic` / `mic-off`) — invariant at every window width and at `150%` text scale (**never** shortened to `Audio`).
- **System audio + Microphone mixed:** **`System audio and microphone`** (`mic`; stays full at `≥ 1200 px` and on `150%` Row 1; compresses to `Audio + mic` only at `< 1200 px @ 1.0×`).
- **`GIF` / `WebP` selected while audio was recorded:** Retains the exact source-truthful label, disables the toggle (`effectiveAudio == false`), and preserves `audioIntent_` in memory for when the user returns to `MP4`/`WebM`.

---

## 6. Exact Qt 6 Geometry & Genuine `PUTGD_TEXT_SCALE=1.5` Budget

At `PUTGD_TEXT_SCALE=1.5`, `Ui::scaled(36) = 54 px` (`21 px` body, `26–30 px` icons) governs Bands 1 and 5, while `uiDensity = "compact"` (`Ui::scaled(28) = 42 px`, `20 px` technical, `22–24 px` icons) governs Band 3 (`96 px` invariant 2-row) and Band 4 Header (`47 px`). Band 5 deterministically switches to 2 rows (`124 px`, `placeFooter()`) whenever `innerWidth < footerOneRowMinWidth()`, keeping Row 1 (status + Local save cluster) and Row 2 (`Discard…` + Share/Upload cluster) cleanly grouped with zero truncation.

| Band / Metric | `1440×900 @ 1.0×` Open | `1440×900 @ 1.0×` Edit (1L) | `1440×900 @ 1.0×` Zoom+2L+Notice | `1100×700 @ 1.0×` Edit (1L) | `1100×700 @ 1.0×` Limit+Blur | `1440×900 @ 150%` Edit (1L) | `1100×700 @ 150%` Edit (1L) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Band 1 (`StudioToolBar`)** | `48 px` | `48 px` | `48 px` | `48 px` | `48 px` | **`64 px`** | **`64 px`** |
| **Band 2 (`FrameView`, min `180`)** | **`596 px`** (`Fit · 54%`) | **`572 px`** (`Fit · 51%`) | **`500 px`** (`Fit · 45%`) | **`372 px`** (`Fit · 33%`) | **`328 px`** (`Fit · 29%`) | **`430 px`** (`Fit · 38%`) | **`230 px`** (`Fit · 20%`) |
| **Band 3 (`WorkbenchBar`)** | `44 px` | `44 px` | `44 px` | `44 px` | `44 px` | **`96 px`** (2 rows) | **`96 px`** (2 rows) |
| **Band 4 (`FilmstripTimeline`)** | `160 px` (`strip 92`) | `184 px` (`strip 84`) | `212 px` (`strip 68`) | `184 px` (`strip 84`) | `184 px` (`strip 84`) | **`186 px`** (`strip 66`) | **`186 px`** (`strip 66`) |
| **Band 4.5 (`DeliveryNoticeBar`)** | `0 px` | `0 px` | `44 px` | `0 px` | `44 px` | `0 px` | `0 px` |
| **Band 5 (`DeliveryFooter`)** | `52 px` | `52 px` | `52 px` | `52 px` | `52 px` | **`124 px`** (2 rows) | **`124 px`** (2 rows) |
| **Window Height Sum** | **`900 px`** | **`900 px`** | **`900 px`** | **`700 px`** | **`700 px`** | **`900 px`** | **`700 px`** |

*Quadruple-stack safeguard (`1100×700 @ 150%` + Zoomed + `2` cover lanes + `DeliveryNoticeBar`):* `FilmstripTimeline` caps visible lanes to `1` (`+N` chip) and `DeliveryNoticeBar` uses `44 px`, preserving `stripHeight >= 56 px` and `Band 2 >= 180 px` so `minimumSizeHint().height()` never exceeds `700 px`.

---

## 7. Rendered State Index (16 States)

| Render | Viewport & Theme | Key Behaviors Verified |
| --- | --- | --- |
| `open-dark.png` / `open-light.png` | `1440×900` Dark / Light | Full-width `596 px` stage (`Fit · 54%`), unboxed `Ui::SegmentTrack`, no `Edits` or `Source` on unedited clips, `uiAccentWhenOn` toggles. |
| `edit-dark.png` / `edit-light.png` | `1440×900` Dark / Light | 4-tier Band 3 surface separation (`well` `TimecodeEdit` vs. `surfaceRaised` vs. `quiet` icons), Figma thin-frame `W`/`E` handles with zero `N`/`S` text overlap, `Output`/`Source` clocks, `[🔒 Encrypt]` ON (`uiAccentWhenOn`). |
| `placing-dark.png` | `1440×900` Dark | Armed `[Redact]`, dual-contrast drag guide (`#E8B66D` + `#121212` inner/outer halos), single `[Cancel]` exit in Band 3, `Save a copy…`/`Upload` disabled. |
| `arm-blur-dark.png` | `1440×900` Dark | Joined `36 px` Band 1 Blur warning (`Switch to Redact`) with `+112 px` extra clearance after moving `Edits` to Band 4. |
| `blur-light.png` | `1440×900` Light | **Pale light-theme desktop frame proof** (dual-contrast cover ring & two-tone playhead on bright frames), unboxed `16 px` strength readout, honestly disabled `[⇤]` and `[pin-start]` at `0:22.1`. |
| `blur-compact-light.png` | `1100×700` Light | Compact `Output 0:13.0`, full `Strength` + `Source` + `[System audio]` + `Not uploaded · 0:20.3 kept · ~14.2 MB` with zero clipping. |
| `export-dark.png` | `1440×900` Dark | Lean `DestinationMenu` (`392×98 px`, zero `1080p60`, zero false Catbox encryption claim, `0 px` ruler/Band-3/video/`DeliveryNoticeBar` overlap), `DeliveryNoticeBar` `0 px` above Band 5, `Encrypt` hidden on Catbox (`#2145`). |
| `format-dark.png` | `1440×900` Dark | Native flat 5-item `FormatMenu` (`408×157 px`, `0 px` Band 3 overlap, 1-click H.264/H.265/WebM/GIF/WebP caveats). |
| `limit-compact-dark.png` | `1100×700` Dark | Simultaneous Band 1 Blur warning + Band 4.5 Catbox limit `DeliveryNoticeBar` (`0 px` collision, cover lane uncovered, `Encrypt` hidden). |
| `exporting-dark.png` | `1440×900` Dark | Cleanly disabled editing chrome, factual Band 3 export summary, `ExportProgressBar` (`64%`) + `[Cancel]`. |
| `compact-dark.png` | `1100×700` Dark | Band 4 left-docked `EditsDrawer` (`262 px`, `0 px` video overlap, zero unguarded delete icons), coincident Cut-edge + playhead side-by-side seam at `0:19.5`, honestly disabled `[⇥]` and `[pin-end]`. |
| `zoomed-lanes-dark.png` | `1440×900` Dark | Exact `0:32.0` `2×` zoom (`0:04..0:20`, overview `12.5%..62.5%`), 2 cover lanes + right-pinned `[+1]` chip (`moreRect()`), Presigned S3 `> 64 MB` `DeliveryNoticeBar` with exact `record.toml` plain-English wording. |
| `text-150-dark.png` | `1440×900` Dark `150%` | Genuine `PUTGD_TEXT_SCALE=1.5`: `54 px` Band 1/5 controls, `42 px` Band 3/4 compact controls, 2-row Band 5 (`124 px`), unabbreviated `System audio and microphone`. |
| `text-150-compact-dark.png` | `1100×700` Dark `150%` | Worst-case `1100×700 @ 150%`: icon-only `54 px` Band 1 tools, `Band 2 = 230 px ≥ 180 px`, `stripHeight = 66 px ≥ 56 px`, unabbreviated `Microphone` disclosure. |
