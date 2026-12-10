# Recording Review Window (`ReviewWindow`) — Specification

## 1. Architectural Thesis: The Unified Screening Workbench

The legacy `ReviewWindow` stacks 6–7 horizontal slabs beside a permanent `280 px` right sidebar (`~224,000 px²`) filled with a 6-row keyboard cheat sheet on initial open, squeezing the recorded video to ~36% of the window (and ~28% when an upload-limit banner appears) and clipping rows in a dual-scrollbox compact overlay.

This design replaces that stacked form layout with a **Full-Width Screening Workbench**: five disciplined, edge-to-edge horizontal bands under the native desktop title bar, with **zero permanent sidebar**, **zero video layout shift** across every editing and operational state, **one single `48 px` Mid-Deck Workbench row at both `1440×900` and `1100×700`**, and **focused popovers that sit strictly below Band 2, Band 3, and Band 4's Timeline Header (`0 px` overlap with video, transport, or timeline toggles)**.

### Native Desktop Window Chrome (`visual-language.md` Compliance)
- Following `visual-language.md` ("Recording review keeps the desktop title bar to preserve frame area and fit at enlarged text sizes; its Not uploaded state lives in the footer"), `ReviewWindow` uses the **desktop's own title bar** (`Review recording — put.gd`) and puts `Not uploaded` once in the bottom Delivery Footer.
- This eliminates duplicate top chrome under `PUTGD_SYSTEM_DECORATIONS=1`, preserves full OS window-drag ergonomics, and frees `~240 px` inside Band 1 so reversible-blur and upload-limit warnings fit inline alongside `[Edits · N ▾]` even at `1100×700` without ever overlapping the video frame.

### Exact Vertical & Horizontal Geometry (Client Area, `Ui::scaled()` at Enlarged Text)

All primary toolbar, workbench, and footer controls share one uniform **`Ui::scaled(36)` (`36 px` at `1.0×`)** baseline height (`visual-language.md` geometry baseline) with **identical `1.0×` button padding across `1440×900` and `1100×700`** (no hidden compact padding compression), and **`Ui::scaled(32)`** pointer targets on Timeline Header options and icon buttons. Every interactive border and input outline meets WCAG 1.4.11 (`≥ 3.0:1`), with editable `QLineEdit` timestamp fields framed at **`4.95:1` (Dark) / `5.29:1` (Light)**.

| Band | `1440×900` Default (`1.0×`) | `1100×700` Compact (`1.0×`) | Role |
| --- | --- | --- | --- |
| **1. Studio Tool Bar** | `48 px` | `48 px` | Tools (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), expanding zero-shift center slot reserved exclusively for **warnings, errors, and saved-copy receipts** (`QSizePolicy::Expanding`), `[Fit · N% \| 100%]`, flat `Edits · N ▾` ledger popover trigger. |
| **2. Cinema Stage** | `572 px × 1440 px` (locked; `981×552` `16:9` frame, `Fit · 51%`) | `380 px × 1100 px` (locked; `647×364` `16:9` frame, `Fit · 34%`) | Full-width `well` (`#121212` / `#EDEDEA`) framing GPU-decoded 60 fps footage (`#2502`). Never resizes for tool arming, selection, blur warnings, limit warnings, or covers. |
| **3. Mid-Deck Workbench** | `48 px` (single row, invariant) | `48 px` (single row, invariant at `1.0×`, including `Blur` and `Cut`; invariant 2-row at `150%` text) | Left: Play (`36×36`), Speed (`1× ▾`), Frame-step (`32×36`), Output clock (`0:07.8 / 0:20.3`). Crisp `1 px` divider + **left-aligned** in-place contextual inspector (`Idle`, `Time selection`, `Placing` with `[Cancel]`, `Trim`, `Cut`, `Redaction`, `Blur`, or `Saving copy` / `Exporting` summary). Left alignment eliminates stranded dividers and keeps `[Redact \| Blur]` at a fixed X coordinate when toggling cover types. |
| **4. Adaptive Timeline Deck** | `180 px` (locked) | `172 px` (locked) | `32 px` Timeline Header (`Source m:ss.s · 🔇 Silent preview` left; quiet `Arrows move the box · Esc for frames` focus cue center; neutral checked `[✓ Skim]`, `[✓ Snap]`, and `[− \| Fit all ▾ \| +]` right), `20 px` two-tier ruler (`0:00` through final duration `0:32` / `3:14`, aligned to `11 px` outer trim gutters), `3 px` Output Continuity Rail (shown only when trimmed or cut), locked-height internal split between proportional `16:9` GPU filmstrip tiles (`77–118 px`; **`≥ 66 px` even zoomed with cover lane at `1100×700`**) and interval-packed Cover Lanes (+ `8 px` zoom overview bar when `> Fit`). |
| **5. Delivery Footer** | `52 px` | `52 px` (deterministic 2-row reflow at `150%` text) | Left: isolated `Discard…` (borderless quiet disabled while exporting) │ `Not uploaded` · live clip stats. Right (strictly separated local vs. upload clusters with identical `1.0×` padding): single-icon `[🔊 System audio]` (condenses to `[🔊 Audio]` below `1200 px`) + `[🎬 MP4 · H.264 ▾]` (condenses to `[MP4 ▾]` below `1200 px`; opens `FormatPopover`, `123 px` tall) + `[↓ Save a copy…]` │ `[Destination · Sharing ▾]` (opens right-aligned `DestinationPopover`, `139 px` tall) + single-icon `[🔓/🔒 Encrypt]` (quiet clickable `[🔓 Encrypt ⓘ]` when unavailable) + sole neutral primary `[↑ Upload]` (swapping cleanly for a `340×36 px` `ExportProgressBar` + `[Cancel]` during export). |
| **Total Client Area** | **`900 px`** | **`700 px`** | **+37% larger video stage area on open; 0 px stage shift across all states; 0 px popover overlap with video, Band 3, or Band 4's Timeline Header (`6 px` clearance below `Skim`/`Snap`/`Fit all ▾`).** |

---

## 2. What This Removes
1. **Permanent `280 px` right sidebar (`ReviewPanel`)** and its 6-row `"No edits yet"` keycap tutorial billboard.
2. **Stacked double top chrome (`40 px` custom title + `52 px` tool bar = `92 px`)**, replaced by one `48 px` Studio Tool Bar beneath the native desktop title bar.
3. **Compact `300 px` `EditsOverlay`** with nested dual scrollbars, `fitRows()` clipping race, `setRightInset(308)` black stage void, and duplicate Cut `Restore` button.
4. **Full-width 7th horizontal `uploadWarningStrip_`** that shrank the video on upload-limit warnings, and compact Band 3's empty `38 px` idle second row.
5. **Permanent `38–44 px` `"No covers yet"` empty trough** and **`12 px` dead overview track gap** at `Fit` zoom.
6. **Persistent on-canvas cover label pills** that overlapped top-left resize handles and adjacent recorded lines.
7. **Oversized combined output/destination popover & duplicate checkboxes**, replaced by two focused popovers anchored above Band 5: `FormatPopover` (`284×123 px`, `21 px` below Band 4's Timeline Header) and right-aligned `DestinationPopover` (`456×139 px`, `6 px` below Band 4's Timeline Header — **0 px overlap with Band 2, Band 3, or `Skim`/`Snap`/`Fit all ▾`**).
8. **Four oversized `"Set to playhead"` buttons** across stacked sidebar rows, replaced by visually distinct inline boundary controls (`[⇤]` seek + `4.95:1/5.29:1`-framed editable `QLineEdit` + `[▼| Here]` playhead-mark button) directly above the filmstrip.
9. **Heavy bordered `[Skim]` / `[Snap]` bricks, permanent amber status dots, double-stacked toggle icons, dated floppy-disk Save icon, blanket band opacity dimming during export, and CSS-style blurred drop shadows.**

---

## 3. Detailed Design of Every Band & State

### 3.1 Studio Tool Bar (`48 px`, `36 px` controls)
- **Tool Cluster (invariant labels across selection states):**
  - `[Select]` (`V`) — stays labeled across desktop (`1440×900`) and normal compact widths (`1100×700`), collapsing to `36×36` icon-only **only** when `StudioToolBar::resizeEvent` measures an actual slot collision (for example, at `1100×700` when both a Band 1 warning pill and `[Edits · 4 ▾]` are present simultaneously); active during selection/idle.
  - `[✂ Cut]` (`C`) — enabled whenever no cover placement is active: cuts the active time selection immediately, or if no span is selected, arms **Cut Range** mode (`Drag on the filmstrip to cut a span` + `[Cancel]` in Band 3) so dragging on the filmstrip cuts directly on release. Disabled while a cover box is being placed.
  - `[Redact]` (`X`) and `[Blur]` (`B`) — highlighted **only** while cover placement mode is armed (`armRedact` / `armBlur`), never merely when an existing cover is selected.
  - Separator + `[Undo]` (`36×36`, `Ctrl+Z`) and `[Redo]` (`36×36`, `Ctrl+Shift+Z`). Disabled quiet buttons remain **borderless** across every state.
- **Expanding Center Warning & Status Slot (`QSizePolicy::Expanding`):** Dedicated exclusively to warnings, errors, and saved-copy receipts (placement prompts always live in Band 3; arrow-key ownership always lives in Band 4's Timeline Header — so neither warnings nor `[Cancel]` ever teleport):
  1. **Reversible-blur warning** (always in Band 1 during BOTH `armBlur` AND selected `Blur`):
     - `armBlur`: `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` + **`[Switch to Redact]`** (compact `< 1240 px`: `⚠ Blur may be recovered. Use Redact for secrets.` + `[Switch to Redact]`).
     - Selected `Blur`: `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` + **`[Convert to Redact]`** (compact `< 1240 px`: `⚠ Blur may be recovered. Use Redact for secrets.` + `[Convert to Redact]`, fitting cleanly alongside `[Edits · 4 ▾]` at `1100×700`).
  2. **Destination limit warning** (when `DestinationPopover` is closed and the clip exceeds its destination's limit): `⚠ May be about 416 MB. Catbox max 200 MB.` + **`[↑ Upload to Litterbox instead (72h)]`** (at `1100×700` with `[Edits · 4 ▾]` and scaled estimate `~365 MB`: `⚠ May be ~365 MB · max 200 MB` + **`[↑ Litterbox instead (72h)]`**, fitting cleanly with zero clipping and disclosing both `"instead"` and `72h` expiry).
  3. **Errors, Post-Export Size Refusal & Budget Stop (`recording.md:94-100`):**
     - Decode error: `⚠ Couldn't decode frame` + `[Retry preview]`.
     - Export failure: `⚠ Export failed` + `[Details…]` + `[Try again]`.
     - Exact post-export size refusal (`exportedBytes > destinationLimitBytes`): `⚠ Exported file is 214 MB. Catbox max is 200 MB.` + **`[↑ Upload to Litterbox instead (72h)]`** + **`[Save a copy…]`** (while `[↑ Upload]` disables until destination or format changes).
     - Recording size cap: `Recording stopped at the 500 MB limit`.
  4. **Saved copy receipt:** `✓ Saved copy` + `[Show in folder]` + `[Copy path]` + dismiss `[×]`.
  5. **Idle / `armRedact` / `edit`:** Stays **100% calm and empty** (zero duplicate placement pills).
  - *Enlarged-text reflow (`150%` text):* If a warning pill's `sizeHint()` still exceeds the gap after collapsing `[Select]` to icon-only and using compact wording, `StudioToolBar` moves the pill into an anchored top sub-bar without clipping its recovery button.
- **Right Cluster:**
  - **`[Fit · 51% | 100%]`** (`Fit · 34%` at `1100×700` for `1080p` clips; computed from live `frameRect.height() / sourceHeight`) 1-click `Ui::SegmentTrack` viewer zoom toggle (pan by drag and arrows at `100%`).
  - **`[Edits · 4 ▾]`** (hidden when `N == 0`; neutral `selected` count badge and neutral `borderStrong` open border—never warning amber). Opens the **Flat `Edits` Ledger Popover** (`304 px` wide, internal `QScrollArea` clamped dynamically in `showEvent` to `qMin(Ui::scaled(380), availableBodyHeight)`, child `QFrame` overlay with crisp `1 px` `borderStrong` outline, no blur shadow). Header shows vertical list keys (`↑ / ↓ · Esc`). Lists every Trim, Cut, and Cover in source order with icon, name, full uniform spaced en-dash `m:ss.s – m:ss.s` span, and an always-reachable `28×28 px` trailing action icon (`↺` Reset trim / Restore cut, `🗑` Remove cover — quiet `textMuted` on idle rows, full `text` on selected/hovered/focused rows, with full accessible names & tooltips). Clicking any row selects it, seeks to it, and **auto-closes the popover** (in `compact-dark.png`, the user pressed `E` / `[Edits · 4 ▾]` to inspect the ledger while `Cut` is selected); clicking `↺`/`🗑` acts directly without requiring a prior selection click.

### 3.2 Full-Width Cinema Stage (`FrameView`)
- **GPU-accelerated live playback & scrubbing (`#2502`):** Smooth 60 fps scrubbing and playback; keeps last decoded frame while seeking. Before the first frame arrives on slow storage, shows a calm centered `Loading preview…` indicator on `well`.
- **Theme-Independent Cover Painting & Thin-Box Ergonomics:**
  - All committed covers active at the playhead are **always composited at 100% export opacity**—including while drawing a new cover in placement mode (an already-covered secret is never exposed during a subsequent placement).
  - **Honest drag-placement preview (`overlay-and-review.md:537`):** Dragging a new `Redact` box previews **100% opaque `#000000`** fill with a crisp `1 px` outer `#E8B66D` guide (`inset: -1 px` with dark outer hairline); dragging a new `Blur` box previews the exact Gaussian blur kernel with the same `1 px` outer guide—what the drag previews is pixel-for-pixel what release commits.
  - **Selected cover ring & handles:**
    - Boxes `≥ 36 px` tall and wide paint a flush dual-contrast ring strictly outside the mask's exact device bounds (`1 px` `#121212` inner + `2 px` `#E8B66D` amber + `1 px` `#121212` outer) with 8 handles (`8 px` idle, `10 px` hovered/dragged).
    - Single-line thin covers (`< 26 px` tall) paint a tighter outer ring (`0.75 px` `#121212` inner + `1.5 px` `#E8B66D` + `0.75 px` `#121212` outer) with **4 sleek `6 px` corner handles plus slim flush `12×3 px` top-center and bottom-center vertical resize grips** (preserving single-axis vertical resize while keeping adjacent code lines above and below readable and interior drag-move unobstructed). Boxes `26–35 px` tall omit only mid-left/mid-right handles. During active `mouseMoveEvent` resize drags, handles hide and the ring thins to a `1 px` outer guide.
  - **No persistent label tag glued to canvas handles.**
  - **Selected-Cover Ghost Bounds:** When a cover is selected and the playhead sits outside `[start, end)`, a subtle dashed dual-contrast outline marks its spatial box on the canvas.

### 3.3 Single-Row Left-Aligned Mid-Deck Workbench & Transport Bar (`WorkbenchBar`, `48 px`)
- **Single Row at `1440×900` AND `1100×700` (0 px stage shift, zero pointer jump):** Because `Skim`, `Snap`, timeline zoom, `Source` time, `Silent preview`, and arrow-key ownership live in Band 4's Timeline Header, Band 3 holds **only** output transport + the **left-aligned** contextual inspector right after the `1 px` divider (no stranded divider, and a fixed `78 px` cover-title slot keeps `[Redact | Blur]` at the exact same X coordinate when switching between `Redaction 1` and `Blur 2`). Below `1240 px`, the `Blur` inspector omits only the redundant `"Strength"` word beside `[− | 16 px | +]` (keeping accessible name `"Blur strength"`), so **both `Blur` and `Cut` fit cleanly on one single `48 px` row at `1100×700` with standard `1.0×` button padding** (`blur-compact-light.png`, `compact-dark.png`). On resize or font change (e.g., `150%` text), `WorkbenchBar` evaluates `worstCaseOutputLeftHint + maxInspectorWidth() + divider + padding > width() - 24` once to switch cleanly to an invariant 2-row layout (`2 × Ui::scaled(42)`) so stage height never shifts mid-edit.
- **Left — Output Transport & Clock:**
  - `[▶]` Play/Pause (`36×36`, `Space`) + `[1× ▾]` fixed-width speed button (`44×36`, sized for `"0.5×"`).
  - **`[frame-back]` / `[frame-forward]`** (`32×36`, existing `IconArt.cpp` film-frame + arrow glyphs for `,` `.`).
  - **Output Clock:** `0:00.0 / 0:32.0` (unedited) or `0:07.8 / 0:20.3` (edited); `Excluded` when playhead sits inside trimmed or cut footage (with exact source position always shown directly below in Band 4's `Source 0:16.2` header).
- **Inspector Slot (left-aligned right after `1 px` divider):**
  - **Unedited / idle:** Quiet plain muted text: `Drag filmstrip to select · I/O trim · C cut · X redact`.
  - **Exporting:** Quiet factual summary matching the active action (`Saving copy · MP4 (H.264) · System audio · 4 edits applied` or `Preparing upload · MP4 (H.264) · Project archive · 4 edits applied`).
  - **Placement modes (`[Cancel]` ALWAYS here, never teleports):**
    - `armRedact`: `Draw the redaction · 0:08.2 – 0:12.6 (4.4 s)` + `[Cancel]`.
    - `armBlur`: `Draw the blur · 0:08.2 – 0:12.6 (4.4 s)` + `[Cancel]` (while Band 1 keeps the reversible-blur warning + `[Switch to Redact]`).
    - `armCut`: `Drag on the filmstrip to cut a span` + `[Cancel]`.
  - **Time selection (`0:08.2 – 0:12.6 · 4.4 s`):** `[✂ Cut]` · `[Redact]` · `[Blur]` · `[Clear]`.
  - **Visually Distinct `BoundaryControl` across ALL 4 temporal inspectors (`Trim`, `Cut`, `Redaction`, `Blur`):** Every boundary uses **`Starts`** and **`Ends`** and three clearly differentiated controls (`36 px` tall, `3 px` gap):
    1. **`[⇤]` / `[⇥]`** (`32×36 px` button, `≥ 3.1:1` stroke): jumps the playhead to that edge (`Home` / `End` for covers, kept adjacent frame for cuts/trim).
    2. **`[ 0:08.2 ]`** (`QLineEdit` on `bg` with **`4.95:1` Dark / `5.29:1` Light** `controlOutline` border): unmistakably editable direct `m:ss.s` entry (`Enter` commits, `Esc` reverts).
    3. **`[▼| Here]`** (crisp downward triangle playhead-cap + stem glyph + `Here`, `36 px` tall): pulls that edge to the current playhead (`Shift+I`/`O` for covers, `I`/`O` for trim).
  - **Trim selected** (reachable via `[Edits · N ▾]` OR directly by clicking either Trim bracket or trimmed-off margin): `Trim · 26.8 s kept` · `Starts` · `Ends` · `[↺ Reset]`.
  - **Cut selected:** `Cut · 6.5 s left out` · `[▶ Play across]` · `Starts` · `Ends` · `[↺ Restore]`.
  - **Redaction selected:** `Redaction 1` · `[Redact | Blur]` · `Starts` · `Ends` · `[🗑]` (`36×36 px`).
  - **Blur selected:** `Blur 2` · `[Redact | Blur]` · `Strength` (omitted `< 1240 px`) `[− | 16 px | +]` (`32×36 px` `−`/`+` targets flanking a read-only `surface`-filled pill; wheel-safe 350 ms coalesced stepper) · `Starts` · `Ends` · `[🗑]` (`36×36 px`).

### 3.4 Locked-Height Adaptive Timeline Deck (`FilmstripTimeline`)
- **Timeline Header (`32 px` tall, `32 px` targets):**
  - **Left:** `Source 0:10.4 · 🔇 Silent preview` when edited (placing source playhead position directly above the source ruler), or `🔇 Silent preview` alone when unedited (hidden on silent captures with no audio stream).
  - **Center:** Quiet borderless keyboard-ownership cue **`Arrows move the box · Esc for frames`** (or `Arrows pan video · Esc for frames`) whenever `FrameView` claims arrows — staying **100% visible even while Band 1 shows a reversible-blur or upload-limit warning** (`blur-light.png`, `blur-compact-light.png`, `edit-dark.png`).
  - **Right:** Unified neutral checked toggles **`[✓ Skim]`** (`S`) and **`[✓ Snap]`** (`N`) (`pal.selected` + `pal.borderStrong` + single check glyph, zero amber dots), plus **`[− | Fit all ▾ | +]`** (`32×32 px` minus/plus targets + explicit `▾` chevron on `Fit all ▾`).
- **Two-tier ruler (`20 px`) & `11 px` outer trim gutters:** Both `11 px` Trim brackets sit in outer gutters outside `[0, durationUs]` (`[left + 11, right - 11]`), and the ruler always shows `0:00` through the **final duration (`0:32` / `3:14`)** right-aligned at `100%`.
- **Unedited vs. Edited Trim Brackets:** Unedited brackets paint in **calm neutral charcoal/stone (`trimIdleBg` + `controlOutline`)** so untouched clips show zero false amber accents; active, hovered, or selected trims light up in `accent` amber.
- **Theme-Independent Two-Tone Playhead Stem (`> 13:1` in BOTH Dark & Light!):** Paints a `2 px` `#F5F5F2` bright core flanked by a `1 px` `#121212` outer dark outline on both sides across both Dark and Light themes (`overlay-and-review.md:208`), so the playhead never vanishes over dark or light thumbnails. Continues as a subtle `1.5 px` background marker behind the cover lane so alignment reads without slicing bar text.
- **Output Continuity Rail (`3 px` + `2 px` gap):** Shown **only** when trimmed or cut (`hasTrimOrCuts()`).
- **Locked Deck Height (`180 px` default / `172 px` compact, `Ui::scaled()` — `≥ 56 px` filmstrip floor mathematically guaranteed in EVERY combination):**
  - **0 covers (unedited):** Filmstrip fills **`118 px`** (`110 px` compact).
  - **1+ disjoint covers (interval-packed):** Filmstrip yields internally to **`85 px`** (`77 px` compact) + one `24 px` Cover Lane; adding the `8 px` zoom overview bar (`+ 3 px` gap) leaves **`74 px`** (`1440×900`) and **`66 px`** (`1100×700`) — strictly `≥ 56 px`!
  - **Overlapping covers:** At `1440×900`, filmstrip yields to **`67 px`** (Fit) or **`56 px`** (zoomed) + two `20 px` Cover Lanes (`+N` chip for 3+ simultaneous overlaps). At compact heights when zoomed with 2 overlapping lanes, caps visible lanes to `1 lane + [+N]` so the `56 px` floor is never breached.
  - **Protected cover indices & narrow cuts:** Narrow cover bars never right-elide off their index number (`Redaction 1` → `Redact 1` below `112 px` → `R1` below `68 px`, enforcing a `28 px` minimum hit floor). Cut spans `< 68 px` wide condense their top-pinned chip (`white-space: nowrap`) from `✂ 6.5 s` to `✂` (full duration in tooltip) so chips never wrap or crowd.

### 3.5 Coupled Delivery Footer & Zero-Overlap Popovers
- **Footer (`52 px`, `surface` fill, 1 px top hairline, uniform `36 px` controls with identical `1.0×` padding at `1440×900` and `1100×700`):**
  - **Far left:** `Discard…` (borderless quiet disabled while exporting; opens `Discard recording` confirmation dialog when edits exist) │ `Not uploaded` (`textMuted`, or `Saved copy` in `success`) · live kept duration and proportionally scaled estimate (`0:20.3 kept · ~14.2 MB`; `2:50.3 kept · ~365 MB` after trimming/cutting `12.2%` off a `~416 MB` clip; omits `"kept"` when unedited).
  - **During export (`Save a copy…` or `Upload` preparing — zero blanket opacity wash):**
    - Bands 1, 3, and 4 retain full readable clocks, ruler labels (`6.5:1–14.3:1`), and clip stats (`visual-language.md:202`); disabled quiet buttons stay borderless, and Band 3 shows the consistent `Saving copy · MP4 (H.264) · System audio · 4 edits applied` summary.
    - Right footer swaps cleanly for a **`340×36 px` `ExportProgressBar`** (`Ui::paintRoundedBox`) backed by real `progress.exportFraction` (`Saving MP4 copy… 64%` or `Preparing MP4 for Project archive… 64%`) with a recessed `#121212` groove track framed by `4.22:1` `progOutline` and `10.12:1` `#E8B66D` progress fill + **`[Cancel]`** (`36 px`).
  - **Right (strictly separated Local Output │ Upload clusters; zero compact padding compression):**
    1. **Single-icon `[🔊 System audio]` toggle** (condenses cleanly to `[🔊 Audio]` below `1200 px`; neutral `pal.selected` + `pal.borderStrong` when ON, `audio-off` `🔇` + muted secondary when OFF; label derived from `audioSources`; hidden when captured silent; disabled with `"GIF and WebP don't support audio"` tooltip for GIF/WebP).
    2. **Format trigger (`[🎬 MP4 · H.264 ▾]`, condensing to `[MP4 ▾]` below `1200 px` with tooltip `"Output format: MP4 (H.264)"`)** → opens focused **`FormatPopover`** (`284×123 px`, anchored `2 px` above Band 5 — sits **`21 px` below Band 4's Timeline Header, `55 px` below Band 3, and `103 px` below the video stage**; neutral `borderStrong` open trigger). Shows `Output format · 1080p60`, 4-way `MP4 | WebM | GIF | WebP`, and side-by-side `H.264`/`H.265` cards (displaying the `"Up to 60 s, 1280 px, no audio"` note **only** when GIF or WebP is selected).
    3. **`[↓ Save a copy…]`** (uses `putgd::IconArt::symbol("save")` download-into-tray glyph, never a floppy disk; disables while placing a cover or exporting).
    4. **Divider (`│`)** — cleanly separates local saving from upload-only controls.
    5. **Destination trigger (`[Project archive · Shared link ▾]` or `[⚠ Catbox · Shared link ▾]`)** → opens right-aligned **`DestinationPopover`** (`456×139 px` for 1–3 destinations + over-limit advisory; `108 px` without advisory) anchored `1 px` above Band 5 (`right: 12 px`).
       - **Pixel-verified zero overlap:** At `1440×900`, `DestinationPopover` (`y = 708..846`, `139 px`) sits **`6 px` below Band 4's Timeline Header (`Skim`/`Snap`/`Fit all ▾` end at `y = 701`), `40 px` below Band 3, and `88 px` below Band 2 (video stage)**! At `1100×700`, it sits **`32 px` below Band 3 and `80 px` below Band 2 (`0 px` video or Band 3 overlap)**. With 4+ destinations, its internal `QScrollArea` caps total height at `Ui::scaled(210)` so it still never touches the video frame (`Band 3 + Band 4 = 228 px` at `1440×900`, `220 px` at `1100×700`). Pressing anywhere in `FilmstripTimeline` or `WorkbenchBar` auto-dismisses the popover.
       - **Header (`22 px`):** `Upload to` · `3:14.0 · 1080p60`.
       - **Rows (flat 1-line radio rows, borderless muted `Fits` vs `warning` `Over limit`):**
         - `Catbox · Shared link` — `≤ 200 MB · Encrypt ≤ 64 MB` · `Over limit`
         - `Litterbox · Shared link` — `72 h · ≤ 1 GB · Encrypt ≤ 64 MB` · `Fits`
         - `Project archive · Shared link` — `S3 bucket · Encrypt` · `Fits`
       - **Pinned Limit Advisory (outside scroll area, shown only when over limit):** `May be about 416 MB (max 200 MB)` + **`[↑ Upload to Litterbox instead (72h)]`** (`[Try H.265]` appears ONLY when `h265EstimateBytes <= destinationLimitBytes`, omitted here since `~265 MB > 200 MB`).
    6. **Single-icon `[🔓/🔒 Encrypt]` toggle** (upload-only): OFF = secondary button with unlocked padlock (`🔓 Encrypt`); ON = calm neutral `pal.selected` + `pal.borderStrong` with locked padlock (`🔒 Encrypt`, **no warning amber**, reserving amber strictly for warnings, armed tools, and edit marks). When unavailable (Catbox > 64 MB split encryption), renders quietly (`surface` + `border` + `textMuted` + `[🔓 Encrypt ⓘ]`) and remains clickable to open a compact `276×68 px` local `QFrame` callout directly above `[Encrypt ⓘ]` explaining the 64 MB split-file limit with a 1-click `[Switch to Project archive]` shortcut.
    7. **`[↑ Upload]`** — the window's **sole neutral primary button** (`primary` fill / `bg` foreground). Stays **enabled** on pre-export estimates (`recording.md:75-76`); disables **only** on exact exported size refusal, unsupported file type, or while placing a cover.

---

## 4. Interaction Model, Keyboard Flow & `#1786` Feel Fixes

All validated `#1786` pointer physics and keyboard bindings are preserved and all three remaining feel bugs are resolved:
1. **Calm GPU Skimming:** Activates on deliberate sideways intent (`≥12 px`, `3:1` horizontal) or `150 ms` rest off grips. Disengaging skim always clears `FrameView::skim_` (`100 ms` crossfade) even while the pointer stays inside `FilmstripTimeline`. Active skims never silently expire after `1.5 s` while the skim hairline remains visible.
2. **Focus & Arrow-Key Ownership:** All buttons, `BoundaryControl` fields, and `Edits` rows keep `Qt::TabFocus` with visible `visual-language.md` focus rings. Clicking empty canvas always clears `arrowsClaimed_` and returns arrow keys to frame stepping. While `FrameView` owns arrows, Band 4's Timeline Header center displays `Arrows move the box · Esc for frames` (or `Arrows pan video · Esc for frames`) even while Band 1 shows a warning, and `Esc` always releases arrows.
3. **Wheel Safety:** Every dropdown, spin box, and segmented control uses `Ui::choiceBox()` or `Ui::wheelSafe<T>()`; only `FilmstripTimeline` (`wheel-input:`) consumes wheel events.
4. **Shortcuts:** `Space` play/pause · `J`/`K`/`L` shuttle · `,`/`.` & `←`/`→` 1 frame · `Shift+←`/`→` 1 s · `↑`/`↓` edit points · `Alt+←`/`→` Edits list · `Home`/`End` cover/clip kept bounds · `I`/`O` trim · `Shift+I`/`O` cover bounds · `[`/`]` time selection · `V` Select · `C` Cut / Cut Range · `X` Redact · `B` Blur · `Delete`/`Backspace` cut selection or remove cover · `S` Skim · `N` Snap · `=`/`-`/`Shift+Z` timeline zoom · `E` Edits ledger · `Ctrl+Z` / `Ctrl+Shift+Z` Undo/Redo · `Ctrl+Enter` Upload (plain `Enter` never uploads unless Upload has focus) · `Esc` cancel drag/placement/popover/arrows.

---

## 5. Qt 6 Widgets & Agent Control Parity

- **100% native Qt 6 Widgets (Qt 6.4.2+):** `ReviewWindow` (native desktop frame + `StudioToolBar` + `FrameView` + `WorkbenchBar` + `FilmstripTimeline` + `DeliveryFooter`), `EditsLedgerPopup` (`QFrame`), `FormatPopover` (`QFrame`), `DestinationPopover` (`QFrame` + `QScrollArea`), `EncryptInfoCallout` (`QFrame`), and `ExportProgressBar` (`QWidget`).
- **Rounded boxes & glyphs:** `Ui::paintRoundedBox`, `Ui::roundedClip`, `Ui::roundedPath` exclusively; `putgd::IconArt` 24-unit outline glyphs (`18–20 px`, reusing `save`, `frame-back`, `frame-forward`, adding `audio-on`, `audio-off`, `lock-open`, `playhead-pin`); all strings in `src/strings/en/record.toml`.
- **Full `recording.review` & MCP Parity:** Every existing action routes through the exact same UI handlers, plus `panel` drives `EditsLedgerPopup`, `armCut` arms Cut Range mode, `setAudio` toggles `[System audio]`, `formatPopover` controls `FormatPopover`, and `destinationPopover` controls `DestinationPopover`.
