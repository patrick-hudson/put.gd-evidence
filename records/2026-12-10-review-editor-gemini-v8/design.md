# Recording Review Window (`ReviewWindow`) — Specification

## 1. Architectural Thesis: The Unified Screening Workbench

The legacy `ReviewWindow` stacks 6–7 horizontal slabs beside a permanent `280 px` right sidebar (`~224,000 px²`) filled with a 6-row keyboard cheat sheet on initial open, squeezing the recorded video to ~36% of the window (and ~28% when an upload-limit banner appears) and clipping rows in a dual-scrollbox compact overlay.

This design replaces that stacked form layout with a **Full-Width Screening Workbench**: five disciplined, edge-to-edge horizontal bands under the native desktop title bar, built strictly on **`src/ui/Theme.cpp` (`Theme::Palette`)** and **`src/ui/Ui.cpp`** native controls, with **zero permanent sidebar**, **zero video layout shift** across every editing and operational state, **one single `48 px` Mid-Deck Workbench row at both `1440×900` and `1100×700`**, and **footer popovers (`FormatPopover`, `DestinationPopover`, `EncryptInfoCallout`) that stay strictly below Band 2 (video) and Band 3 (`WorkbenchBar`) with full `32–36 px` touch/click targets**.

### Native Desktop Window Chrome & `Theme.cpp` Token Fidelity
- Following `visual-language.md` ("Recording review keeps the desktop title bar to preserve frame area and fit at enlarged text sizes; its Not uploaded state lives in the footer"), `ReviewWindow` uses the **desktop's own title bar** (`Review recording — put.gd`) and puts `Not uploaded` once in the bottom Delivery Footer.
- Every surface, hairline, outline, radio indicator, and focus/active token maps directly to `src/ui/Theme.cpp` (`well`, `bg`, `surface`, `surfaceRaised`, `selected`, `lead`, `border`, `borderStrong`, **`controlOutline` `#7C7C78` Dark / `#82827B` Light**, `text`, `textSecondary`, `textMuted`, `textDisabled`, `accent`, `onAccent`, `primary`, `onPrimary`, `warning`, `warningSurface`, `success`, `danger`) with zero bespoke off-palette hex overrides. All interactive borders meet WCAG 1.4.11 (`≥ 3.43:1` Dark, `≥ 3.55:1` Light), and checked radio buttons paint in `Theme::Palette::text` per `src/ui/Ui.cpp:264-270` (never amber).

### Exact Vertical & Horizontal Geometry (Client Area)

All primary toolbar, workbench, and footer controls share one uniform **`36 px` (`1.0×`)** baseline height (`visual-language.md`) with **identical `1.0×` button padding across `1440×900` and `1100×700`**, and **`32 px`** pointer targets on Timeline Header options, popover rows/buttons, and boundary-jump icons. At **`150%` enlarged text (`PUTGD_TEXT_SCALE=1.5`)**, **only text-bearing chrome rows scale with font metrics** (Band 1 `54 px`, Band 3 invariant 2-row `96 px`, Band 4 `184 px`, Band 5 `58 px` — `text-150-dark.png`), preserving a **`508 px` video stage (`Fit · 45%`)** at `1440×900` (`≥ 308 px` at `1100×700`) with zero clipped controls!

| Band | `1440×900` (`1.0×`) | `1100×700` (`1.0×`) | `1440×900` (`150%` text) | Role |
| --- | --- | --- | --- | --- |
| **1. Studio Tool Bar** | `48 px` | `48 px` | `54 px` | Tools (`Select` always labeled at `1.0×`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), expanding center slot reserved exclusively for **joined `36 px` warning/error/receipt bars** (zero nested double-boxing, full `36 px` action buttons), `[Fit · N% \| 100%]`, flat `Edits · N ▾` ledger trigger. |
| **2. Cinema Stage** | `572 px` (`981×552`, `Fit · 51%`) | `380 px` (`647×364`, `Fit · 34%`) | `508 px` (`868×488`, `Fit · 45%`) | Full-width `well` (`#121212` / `#EDEDEA`) framing GPU-decoded 60 fps footage (`#2502`). Locked height across every edit and alert state. |
| **3. Mid-Deck Workbench** | `48 px` (1 row) | `48 px` (1 row, incl. `Blur` with `Strength` & `Cut`) | `96 px` (invariant 2-row) | Output transport (`Play`, `Speed`, `Frame-step` with `frame-back` disabled at `0:00.0`, Output clock) + `1 px` divider + **left-aligned** contextual inspector (`Idle` or factual edit count on edited clips, `Time selection`, `Placing` with `[Cancel]`, `Trim`, `Cut`, `Redaction`, `Blur` with `Strength`, or `Saving copy` summary). |
| **4. Adaptive Timeline Deck** | `180 px` | `172 px` | `184 px` | `32 px` Timeline Header (`Source m:ss.s · 🔇 Silent preview` left; quiet `Arrows move the box · Esc for frames` focus cue center; `[✓ Skim]`, `[✓ Snap]`, and `[− \| Fit all ▾ \| +]` with `[−]` disabled at `Fit all` right), `20 px` two-tier ruler (`0:00` through final duration), `3 px` continuity rail (when trimmed/cut), GPU filmstrip (`≥ 56 px` floor proven even with 2 overlapping lanes + `+1` chip + `8 px` zoom overview bar in `zoomed-lanes-dark.png`), and interval-packed Cover Lanes. |
| **5. Delivery Footer** | `52 px` | `52 px` | `58 px` | Left: `Discard…` │ `Not uploaded` · live kept duration & proportionally scaled size. Right (identical `1.0×` padding): single-icon `[🔊 System audio]` (`[🔊 Audio]` `< 1200 px`) + `[🎬 MP4 · H.264 ▾]` (`[MP4 ▾]` `< 1200 px`, opens `FormatPopover`, `126 px`) + `[↓ Save a copy…]` │ `[Destination · Sharing ▾]` (opens right-aligned `DestinationPopover`, `178 px`) + single-icon `[🔓/🔒 Encrypt]` (clickable dashed-outline `[🔓 Encrypt ⓘ]` opening `EncryptInfoCallout`, `118 px`) + sole neutral primary `[↑ Upload]` (swapping for `340×36 px` `ExportProgressBar` + `[Cancel]` during export). |
| **Total Client Area** | **`900 px`** | **`700 px`** | **`900 px`** | **+37% larger video stage on open; 0 px stage shift across all states; 0 px video/Band-3 overlap from any footer popover.** |

---

## 2. What This Removes
1. **Permanent `280 px` right sidebar (`ReviewPanel`)** and its 6-row `"No edits yet"` keycap tutorial billboard.
2. **Stacked double top chrome (`40 px` custom title + `52 px` tool bar = `92 px`)**, replaced by one `48 px` Studio Tool Bar beneath the native desktop title bar.
3. **Compact `300 px` `EditsOverlay`** with nested dual scrollbars, `fitRows()` clipping race, `setRightInset(308)` black stage void, and duplicate Cut `Restore` button.
4. **Full-width 7th horizontal `uploadWarningStrip_`** that shrank the video on upload-limit warnings, and compact Band 3's empty `38 px` idle second row.
5. **Permanent `38–44 px` `"No covers yet"` empty trough** and **`12 px` dead overview track gap** at `Fit` zoom.
6. **Persistent on-canvas cover label pills** that overlapped top-left resize handles and adjacent recorded lines.
7. **Oversized combined output/destination popover & duplicate checkboxes**, replaced by three focused shadowless `QFrame` popovers anchored cleanly above Band 5 (`FormatPopover` `126 px`, `EncryptInfoCallout` `118 px`, and right-aligned `DestinationPopover` `178 px` flush with Band 3's bottom hairline — **0 px video overlap, 0 px Band 3 overlap at `1440×900`, and zero decapitated ruler digits or severed timeline controls**).
8. **Nested pill-in-pill warning buttons (`28 px`), crushed `24 px` popover buttons, double-stacked toggle icons, amber radio dots, dated floppy-disk Save icon, and blanket band opacity dimming during export.**

---

## 3. Detailed Design of Every Band & State

### 3.1 Studio Tool Bar (`48 px` @ `1.0×`, `54 px` @ `150%`)
- **Tool Cluster (stable positions at `1.0×` — zero `49 px` mid-session jumps):**
  - `[Select]` (`V`) — stays **fully labeled** at both `1440×900` and `1100×700` across all warning and edit states (`blur-compact-light.png`, `limit-compact-dark.png`), collapsing to icon-only **only** at `150%` enlarged text (`text-150-dark.png`) or `< 1040 px`.
  - `[✂ Cut]` (`C`) — cuts an active time selection immediately or arms single-drag **Cut Range** mode (`Drag on the filmstrip to cut a span` + `[Cancel]` in Band 3). Disabled while placing a cover box.
  - `[Redact]` (`X`) and `[Blur]` (`B`) — highlighted **only** while placement mode is armed (`armRedact` / `armBlur`), never merely when an existing cover is selected.
  - Separator + `[Undo]` (`36×36`, `Ctrl+Z`) and `[Redo]` (`36×36`, `Ctrl+Shift+Z`). Disabled quiet buttons remain **borderless** across every render.
- **Expanding Center Warning & Status Slot (`QSizePolicy::Expanding`):** Uses a **joined `36 px` bar** (`warningSurface` message left | `1 px` `warning` divider | full `36 px` `surfaceRaised` action button right — zero double-boxed nesting and full `36 px` pointer target!). Placement prompts always live in Band 3 and arrow-key ownership always lives in Band 4's Timeline Header, so nothing teleports:
  1. **Reversible-blur warning** (always in Band 1 during BOTH `armBlur` AND selected `Blur`):
     - `armBlur`: `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` | **`Switch to Redact`** (compact `< 1240 px`: `⚠ Blur may be recovered. Use Redact.` | `Switch to Redact`).
     - Selected `Blur`: `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` | **`Convert to Redact`** (compact `< 1240 px`: `⚠ Blur may be recovered. Use Redact.` | `Convert to Redact`, fitting cleanly with `[Select]` labeled and `[Edits · 4 ▾]` visible in `blur-compact-light.png`).
  2. **Destination limit warning** (when `DestinationPopover` is closed and the clip exceeds its destination's limit): `⚠ May be about 416 MB. Catbox max 200 MB.` | **`↑ Upload to Litterbox instead (72 h)`** (compact `1100×700` with `[Select]` labeled and `[Edits · 4 ▾]` visible: `⚠ ~359 MB · max 200 MB` | **`↑ Upload to Litterbox (72 h)`** — always preserving the `"Upload to"` verb on immediate-upload triggers and consistent `72 h` spacing!).
  3. **Errors, Post-Export Size Refusal & Budget Stop (`recording.md:94-100`):**
     - Decode error: `⚠ Couldn't decode frame` | `Retry preview`.
     - Export failure: `⚠ Export failed` | `Details…` | `Try again`.
     - Exact post-export size refusal (`exportedBytes > destinationLimitBytes`): `⚠ Exported file is 214 MB. Catbox max is 200 MB.` | **`↑ Upload to Litterbox instead (72 h)`** | **`Save a copy…`** (while `[↑ Upload]` disables until destination or format changes).
     - Recording size cap: `Recording stopped at the 500 MB limit`.
  4. **Saved copy receipt:** `✓ Saved copy` | `Show in folder` | `Copy path` | `×`.
  5. **Idle / `armRedact` / `edit`:** Stays **100% calm and empty**.
- **Right Cluster:**
  - **`[Fit · 51% | 100%]`** (`Fit · 34%` at `1100×700`, `Fit · 45%` at `150%` text; computed from live `frameRect.height() / sourceHeight`) 1-click `Ui::SegmentTrack` viewer zoom toggle.
  - **`[Edits · 4 ▾]`** (hidden when `N == 0`; neutral `selected` count badge and neutral `textMuted` open border). Opens the **Flat `Edits` Ledger Popover** (`304 px` wide, internal `QScrollArea` clamped dynamically in `showEvent` to `qMin(Ui::scaled(380), availableBodyHeight)`, shadowless `1 px` `controlOutline` border). Header displays vertical list keys (`↑ / ↓ · Esc`). Every row shows icon, name, full `m:ss.s – m:ss.s` span, and an always-reachable `28×28 px` trailing action (`↺` Reset trim / Restore cut, `🗑` Remove cover). *Popover placement note:* `EditsLedgerPopup` drops transiently from `[Edits · N ▾]` in Band 1 over the upper-right margin and **auto-closes immediately** on row selection or `Esc` so the video frame is never left obscured during editing (`compact-dark.png` depicts the transient open state after pressing `E` while `Cut` is selected).

### 3.2 Full-Width Cinema Stage (`FrameView`)
- **GPU-accelerated live playback & scrubbing (`#2502`):** Smooth 60 fps scrubbing and playback; keeps last decoded frame while seeking. Before the first frame arrives on slow storage, shows a calm centered `Loading preview…` indicator on `well`.
- **Theme-Independent Cover Painting & Thin-Box Ergonomics:**
  - All committed covers active at the playhead are **always composited at 100% export opacity**—including while drawing a new cover in placement mode.
  - **Honest drag-placement preview (`overlay-and-review.md:537`):** Dragging a new `Redact` box previews **100% opaque `#000000`** fill with a crisp `1 px` outer `#E8B66D` guide; dragging a new `Blur` box previews the live Gaussian blur kernel with the same `1 px` outer guide.
  - **Selected cover ring & handles:**
    - Boxes `≥ 36 px` tall and wide paint a flush dual-contrast outer ring (`1 px` `#121212` + `2 px` `#E8B66D` + `1 px` `#121212`) with 8 handles (`8 px` idle, `10 px` hovered/dragged).
    - Single-line thin covers (`< 26 px` tall) paint a tighter outer ring (`0.75 px` `#121212` + `1.5 px` `#E8B66D` + `0.75 px` `#121212`) with **4 sleek `6 px` corner handles plus clearly visible `14×4.5 px` gold top-center and bottom-center vertical resize grips** (`2.5 px` bright `#E8B66D` core + `1 px` `#121212` border), preserving single-axis vertical resize while keeping adjacent code lines readable and interior drag-move unobstructed.
  - **No persistent label tag glued to canvas handles.** Selected-cover ghost bounds render as a subtle dashed dual-contrast outline when the playhead sits outside `[start, end)`.

### 3.3 Single-Row Left-Aligned Mid-Deck Workbench (`WorkbenchBar`, `48 px` @ `1.0×`, `96 px` @ `150%`)
- **Single Row at `1440×900` AND `1100×700` (with `Strength` ALWAYS labeled!):** Band 3 holds output transport + the **left-aligned** contextual inspector right after the `1 px` divider (no stranded divider; fixed `78 px` cover-title slot at `≥ 1240 px` keeps `[Redact | Blur]` at a fixed X coordinate when switching cover types, relaxing to natural title width below `1240 px` so **`Blur 2` WITH `Strength` fully labeled fits `1100×700` with `26 px` clear margin** in `blur-compact-light.png`!). At `150%` text (`text-150-dark.png`), `WorkbenchBar` switches once on resize to an invariant 2-row layout (`2 × 48 = 96 px`) so stage height never jumps mid-edit.
- **Left — Output Transport & Clock:**
  - `[▶]` Play/Pause (`36×36`, `Space`) + `[1× ▾]` fixed-width speed button (`44×36`).
  - **`[frame-back]` / `[frame-forward]`** (`32×36`, reusing `IconArt.cpp` glyphs for `,` `.`; **`[frame-back]` disables honestly at `0:00.0`**, and `[frame-forward]` disables at the final kept frame).
  - **Output Clock:** `0:00.0 / 0:32.0` (unedited) or `0:07.8 / 0:20.3` (edited); `Excluded` on dropped footage (exact source time always shown directly below in Band 4's `Source` header).
- **Inspector Slot (left-aligned right after `1 px` divider):**
  - **Unedited idle:** Quiet muted hint `Drag filmstrip to select · I/O trim · C cut · X redact`.
  - **Edited idle (no selection):** Calm factual summary (`4 edits · 2:47.3 kept` in `limit-compact-dark.png`; `5 edits · 1:28.4 kept · zoomed 2×` in `zoomed-lanes-dark.png`) — never repeating beginner hints on already-edited clips.
  - **Exporting:** Factual summary matching the active job (`Saving copy · MP4 (H.264) · System audio · 4 edits applied`).
  - **Placement modes (`[Cancel]` ALWAYS here, never teleports):** `Draw the redaction · 0:08.2 – 0:12.6 (4.4 s)` + `[Cancel]`, `Draw the blur · 0:08.2 – 0:12.6 (4.4 s)` + `[Cancel]` (while Band 1 keeps the reversible-blur warning + `[Switch to Redact]`), or `Drag on the filmstrip to cut a span` + `[Cancel]`.
  - **Time selection (`0:08.2 – 0:12.6 · 4.4 s`):** `[✂ Cut]` · `[Redact]` · `[Blur]` · `[Clear]`.
  - **Visually Distinct `BoundaryControl` (`Trim`, `Cut`, `Redaction`, `Blur`):** Every boundary uses **`Starts`** and **`Ends`** with three differentiated controls (`36 px` tall, `3 px` gap):
    1. **`[⇤]` / `[⇥]`** (`32×36 px`, `controlOutline` `≥ 3.43:1`): jumps playhead to that edge (`Home` / `End`).
    2. **`[ 0:08.2 ]`** (`QLineEdit` on `bg` framed with `1.5 px` `controlOutline`): unmistakable direct `m:ss.s` input (`Enter` commits, `Esc` reverts).
    3. **`[▼| Here]`** (slim ruler-matching playhead cap + stem glyph + `Here`, `36 px` tall): sets that edge to the current playhead (`Shift+I`/`O` for covers, `I`/`O` for trim).
  - **Trim / Cut / Redaction / Blur:** `Trim` (reachable via `[Edits]` OR clicking either Trim bracket/margin) adds `[↺ Reset]`; `Cut` adds `[▶ Play across]` + `[↺ Restore]`; `Redaction` / `Blur` add `[Redact | Blur]` + `[🗑]`, with `Blur` ALWAYS labeling **`Strength`** `[− | 16 px | +]` (`32×36 px` `−`/`+` targets, wheel-safe 350 ms coalesced).

### 3.4 Locked-Height Adaptive Timeline Deck (`FilmstripTimeline`)
- **Timeline Header (`32 px` @ `1.0×`, `38 px` @ `150%`):**
  - **Left:** `Source 0:10.4 · 🔇 Silent preview` when edited, or `🔇 Silent preview` when unedited (hidden on silent captures).
  - **Center:** Quiet borderless keyboard-ownership cue **`Arrows move the box · Esc for frames`** (or `Arrows pan video · Esc for frames`) whenever `FrameView` claims arrows — staying **100% visible alongside Band 1 warnings** (`blur-light.png`, `blur-compact-light.png`, `edit-dark.png`, `text-150-dark.png`).
  - **Right:** Neutral checked toggles **`[✓ Skim]`** (`S`) and **`[✓ Snap]`** (`N`) (`selected` fill + `1.5 px textMuted` border + single check glyph), plus **`[− | Fit all ▾ | +]`** (`32×32 px` targets; **`[−]` disables honestly at `Fit all` (`1×`)** and enables when zoomed past `Fit all`, as shown in `zoomed-lanes-dark.png` at `2×`).
- **Two-tier ruler (`20 px` @ `1.0×`, `24 px` @ `150%`) & `11 px` outer trim gutters:** Always displays `0:00` through the clip's final duration (`0:32` / `3:14`, or visible zoomed window `0:04`–`0:20`). Unedited trim brackets paint in neutral `lead` (`#2E2E2C` Dark) / `selected` (`#ECEBE6` Light) with `controlOutline` border; trimmed brackets light up in `accent` amber (softening cleanly to `selected` during export).
- **Theme-Independent Two-Tone Playhead (`> 13:1` in Dark & Light):** `2 px` `#F5F5F2` bright core + `1 px` `#121212` outer dark halo across both themes (`overlay-and-review.md:208`). Continues behind the cover lane in full-opacity `textSecondary` (`#C4C4BF` Dark / `#484844` Light = `> 9:1` contrast!).
- **Locked Deck Height (`180 px` @ `1440×900`, `172 px` @ `1100×700`, `184 px` @ `150%` — `≥ 56 px` filmstrip floor pixel-verified in EVERY state):**
  - **0 covers:** Filmstrip fills `118 px` (`110 px` compact).
  - **1+ disjoint covers:** Filmstrip yields to `85 px` (`77 px` compact) + one `24 px` Cover Lane (`73 px` / `65 px` when zoomed with `8 px` overview bar).
  - **2 overlapping cover lanes + `+1` chip + `8 px` zoom overview bar (`zoomed-lanes-dark.png`):** Filmstrip renders at **`56 px` exact (`y = 729..784`)** — strictly honoring the `≥ 56 px` floor even under maximum vertical stack! At compact heights (`172 px`) when zoomed with 2 overlapping lanes, caps visible lanes to `1 lane + [+N]` so the `56 px` floor is never breached.
  - **Protected cover indices & cut chips:** Narrow cover bars protect their trailing index (`Redaction 1` → `Redact 1` below `112 px` → `R1` below `68 px`, `28 px` minimum hit floor). Cut spans `< 68 px` condense `✂ 15.0 s` to `✂` (full duration in tooltip) so chips never crowd or wrap.

### 3.5 Coupled Delivery Footer & Focused Zero-Video-Overlap Popovers
- **Footer (`52 px` @ `1.0×`, `58 px` @ `150%`; identical `1.0×` button padding at `1440` and `1100`):**
  - **Far left:** `Discard…` (borderless quiet disabled while exporting; opens `Discard recording` confirmation dialog when edits exist) │ `Not uploaded` (`textMuted`, or `Saved copy` in `success`) · live kept duration and proportionally scaled size (`0:20.3 kept · ~14.2 MB`; `2:47.3 kept · ~359 MB`; `1:28.4 kept · ~92.4 MB`; uniform `5 px` middot spacing, Unicode `…`).
  - **During export (`exporting-dark.png` — zero blanket opacity wash):** Clocks and ruler stay at `6.5:1–14.3:1`; disabled quiet buttons stay borderless; trim brackets soften to neutral `selected`; Band 3 shows `Saving copy · MP4 (H.264) · System audio · 4 edits applied`; right footer swaps for a **`340×36 px` `ExportProgressBar`** backed by real `progress.exportFraction` using pure `Theme::Palette` tokens (`well` groove + `controlOutline` border `3.9:1` + `accent` fill `10.1:1`) + **`[Cancel]`** (`36 px`).
  - **Right (strictly separated Local Output │ Upload clusters; identical `1.0×` padding):**
    1. **Single-icon `[🔊 System audio]` toggle** (`[🔊 Audio]` `< 1200 px` / `150%`): ON = `selected` + `1.5 px textMuted` + filled waves + semibold; OFF = `surface` + `1 px controlOutline` + muted `audio-off` (`🔇`); disabled with tooltip for GIF/WebP.
    2. **Format trigger (`[🎬 MP4 · H.264 ▾]`, condensing to `[MP4 ▾]` `< 1200 px` / `150%` with full tooltip)** → opens **`FormatPopover`** (`284×126 px`, `y = 721..846` at `1440×900` — **`7 px` below ruler digits, `20 px` below Timeline Header, `53 px` below Band 3, `101 px` below video!**). Uses `Theme::Palette::controlOutline` (`≥ 3.43:1`) on both `H.264` and `H.265` cards, `Ui.cpp` `text` radio indicators, and shows the `"Up to 60 s, 1280 px, no audio"` note **only** when GIF or WebP is selected.
    3. **`[↓ Save a copy…]`** (`putgd::IconArt::symbol("save")` download-into-tray glyph; disables while placing a cover or exporting).
    4. **Divider (`│`)** — cleanly separates local saving from upload-only controls.
    5. **Destination trigger (`[Project archive · Shared link ▾]` or `[⚠ Catbox · Shared link ▾]`, eliding only profile prefix below `1040 px` while keeping `· Shared link` / `· Private upload`)** → opens right-aligned **`DestinationPopover`** (`456×178 px`, `y = 669..846` at `1440×900` — **flush `1 px` below Band 3's hairline, `48 px` below Band 2 video stage, ZERO decapitated ruler digits, ZERO severed `Skim`/`Snap`/`Fit all ▾` edges!**).
       - **Full `32 px` interactive targets:** `28 px` header (`Upload to · 3:14.0 · 1080p60`), three aligned **`32 px`** flat radio rows using `Ui.cpp` `text` radio circles, and a `40 px` pinned limit bar with a full **`32 px`** **`[↑ Upload to Litterbox instead (72 h)]`** button (`[Try H.265]` shown only when `h265EstimateBytes <= destinationLimitBytes`). For 4+ destinations or `150%` text, its internal `QScrollArea` clamps popover height to `qMin(Ui::scaled(210), availableBelowStage)` so it never touches Band 2 (video).
    6. **Single-icon `[🔓/🔒 Encrypt]` toggle** (upload-only): ON = `selected` + `1.5 px textMuted` + filled locked padlock (`🔒`) + semibold (no amber warning tint); OFF = `surface` + `1 px controlOutline` + outline unlocked padlock (`🔓`) + `textSecondary`. When unavailable (Catbox `> 64 MB` split encryption, as on the `~92.4 MB` clip in `zoomed-lanes-dark.png` and `~416 MB` / `~359 MB` clips), renders as a **clickable dashed-outline secondary control (`surfaceRaised` + `1 px dashed controlOutline` `3.43:1` + `textSecondary` + `[🔓 Encrypt ⓘ]`)** that opens **`EncryptInfoCallout`** (`300×118 px`, `y = 726..843` — `12 px` below ruler digits, `106 px` below video!) explaining the `64 MB` limit with a `36 px` **`[Switch to Project archive]`** action.
    7. **`[↑ Upload]`** — sole neutral primary button (`primary` / `onPrimary`). Stays enabled on pre-export estimates (`recording.md:75-76`); disables only on exact exported size refusal, unsupported file type, or active cover placement.

---

## 4. Interaction Model, Keyboard Flow & `#1786` Feel Fixes

All validated `#1786` pointer physics and keyboard bindings are preserved and all three remaining feel bugs are resolved:
1. **Calm GPU Skimming:** Activates on deliberate sideways intent (`≥12 px`, `3:1` horizontal) or `150 ms` rest off grips. Disengaging skim always clears `FrameView::skim_` (`100 ms` crossfade) even while the pointer stays inside `FilmstripTimeline`. Active skims never silently expire after `1.5 s` while the skim hairline remains visible.
2. **Focus & Arrow-Key Ownership:** All buttons, `BoundaryControl` fields, and `Edits` rows keep `Qt::TabFocus` with visible `visual-language.md` focus rings. Clicking empty canvas clears `arrowsClaimed_` and returns arrow keys to frame stepping. While `FrameView` owns arrows, Band 4's Timeline Header center displays `Arrows move the box · Esc for frames` (or `Arrows pan video · Esc for frames`) even while Band 1 shows a warning, and `Esc` always releases arrows.
3. **Wheel Safety:** Every dropdown, spin box, and segmented control uses `Ui::choiceBox()` or `Ui::wheelSafe<T>()`; only `FilmstripTimeline` (`wheel-input:`) consumes wheel events.
4. **Shortcuts:** `Space` play/pause · `J`/`K`/`L` shuttle · `,`/`.` & `←`/`→` 1 frame · `Shift+←`/`→` 1 s · `↑`/`↓` edit points · `Alt+←`/`→` Edits list · `Home`/`End` cover/clip kept bounds · `I`/`O` trim · `Shift+I`/`O` cover bounds · `[`/`]` time selection · `V` Select · `C` Cut / Cut Range · `X` Redact · `B` Blur · `Delete`/`Backspace` cut selection or remove cover · `S` Skim · `N` Snap · `=`/`-`/`Shift+Z` timeline zoom · `E` Edits ledger · `Ctrl+Z` / `Ctrl+Shift+Z` Undo/Redo · `Ctrl+Enter` Upload (plain `Enter` never uploads unless Upload has focus) · `Esc` cancel drag/placement/popover/arrows.

---

## 5. Qt 6 Widgets & Agent Control Parity

- **100% native Qt 6 Widgets (Qt 6.4.2+):** `ReviewWindow` (native desktop frame + `StudioToolBar` + `FrameView` + `WorkbenchBar` + `FilmstripTimeline` + `DeliveryFooter`), `EditsLedgerPopup` (`QFrame`), `FormatPopover` (`QFrame`), `DestinationPopover` (`QFrame` + `QScrollArea`), `EncryptInfoCallout` (`QFrame`), and `ExportProgressBar` (`QWidget`).
- **Rounded boxes, tokens & glyphs:** `Theme::Palette` (`src/ui/Theme.cpp`) and `Ui.cpp` radio/button rules exclusively; `Ui::paintRoundedBox`, `Ui::roundedClip`, `Ui::roundedPath` exclusively; `putgd::IconArt` 24-unit outline glyphs (`18–20 px`, reusing `save`, `frame-back`, `frame-forward`, adding `audio-on`, `audio-off`, `lock-open`, `playhead-pin`); all strings in `src/strings/en/record.toml`.
- **Full `recording.review` & MCP Parity:** Every existing action routes through the exact same UI handlers, plus `panel` drives `EditsLedgerPopup`, `armCut` arms Cut Range mode, `setAudio` toggles `[System audio]`, `formatPopover` controls `FormatPopover`, and `destinationPopover` controls `DestinationPopover`.
