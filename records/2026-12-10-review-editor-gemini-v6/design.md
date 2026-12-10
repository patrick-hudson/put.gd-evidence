# Recording Review Window (`ReviewWindow`) — Specification

## 1. Architectural Thesis: The Unified Screening Workbench

The legacy `ReviewWindow` stacks 6–7 horizontal slabs beside a permanent `280 px` right sidebar (`~224,000 px²`) filled with a 6-row keyboard cheat sheet on initial open, squeezing the recorded video to ~36% of the window (and ~28% when an upload-limit banner appears) and clipping rows in a dual-scrollbox compact overlay.

This design replaces that stacked form layout with a **Full-Width Screening Workbench**: five disciplined, edge-to-edge horizontal bands under the native desktop title bar, with **zero permanent sidebar**, **zero video layout shift** across every editing and operational state, **one single `48 px` Mid-Deck Workbench row at both `1440×900` and `1100×700`**, and **zero video-stage or transport-bar overlap from output/destination popovers**.

### Native Desktop Window Chrome (`visual-language.md` Compliance)
- Following `visual-language.md` ("Recording review keeps the desktop title bar to preserve frame area and fit at enlarged text sizes; its Not uploaded state lives in the footer"), `ReviewWindow` uses the **desktop's own title bar** (`Review recording — put.gd`) and puts `Not uploaded` once in the bottom Delivery Footer.
- This eliminates duplicate top chrome under `PUTGD_SYSTEM_DECORATIONS=1`, preserves full OS window-drag ergonomics, and frees `~240 px` inside Band 1 so placement prompts, reversible-blur warnings, and upload-limit advisories fit inline even at `1100×700` alongside `[Edits · N ▾]` without ever overlapping the video frame.

### Exact Vertical & Horizontal Geometry (Client Area, `Ui::scaled()`-Scaled at Enlarged Text)

All primary toolbar, workbench, and footer controls share one uniform **`Ui::scaled(36)` (`36 px` at `1.0×`)** baseline height (`visual-language.md` geometry baseline), with **`Ui::scaled(32)`** pointer targets on compact Timeline Header options and icon buttons.

| Band | `1440×900` Default (`1.0×`) | `1100×700` Compact (`1.0×`) | Role |
| --- | --- | --- | --- |
| **1. Studio Tool Bar** | `48 px` | `48 px` | Tools (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), expanding zero-shift center status/privacy/warning slot (`QSizePolicy::Expanding`), `[Fit · N% \| 100%]`, flat `Edits · N ▾` ledger popover trigger. |
| **2. Cinema Stage** | `578 px × 1440 px` (locked; `985×554` `16:9` frame, `Fit · 51%`) | `386 px × 1100 px` (locked; `651×366` `16:9` frame, `Fit · 34%`) | Full-width `well` (`#121212` / `#EDEDEA`) framing GPU-decoded 60 fps footage (`#2502`). Never resizes for tool arming, selection, blur warnings, limit warnings, or covers. |
| **3. Mid-Deck Workbench** | `48 px` (single row, invariant) | `48 px` (single row, invariant at `1.0×`; invariant 2-row only at `150%` text) | Left: Play (`36×36`), Speed (`1× ▾`), Frame-step (`32×36`), Output clock (`0:07.8 / 0:20.3`). Crisp `1 px` divider + Center: in-place contextual inspector (`Idle`, `Time selection`, `Trim`, `Cut`, `Redaction`, `Blur`, `Placing`, or `Exporting` summary). Moving `Skim`/`Snap`/`Zoom` and `Source` clock + `Silent preview` into Band 4's Timeline Header frees `~340 px`, keeping Band 3 one single `48 px` row even on `Cut` and `Blur 99` at `1100×700` (with `>340 px` breathing room at `1440×900`). |
| **4. Adaptive Timeline Deck** | `174 px` (locked) | `166 px` (locked) | `34 px` Timeline Header (`Source m:ss.s · 🔇 Silent preview` left; unified neutral checked `[✓ Skim]`, `[✓ Snap]`, and discoverable `[− \| Fit all ▾ \| +]` right), `22 px` two-tier ruler (`0:00` through final duration `0:32` / `3:14`, aligned to `11 px` outer trim gutters), `3 px` Output Continuity Rail (shown only when trimmed or cut), locked-height internal split between proportional `16:9` GPU filmstrip tiles (`≥56 px` floor mathematically guaranteed) and interval-packed Cover Lanes (+ `8 px` zoom overview bar when `> Fit`). |
| **5. Delivery Footer** | `52 px` | `52 px` (deterministic 2-row reflow at `150%` text) | Left: isolated `Discard…` (borderless quiet disabled while exporting) │ `Not uploaded` · live clip stats. Right (strictly separated local vs. upload clusters): `[✓ 🔊 System audio]` + `[🎬 MP4 · H.264 ▾]` (opens `FormatPopover`, `~144 px`) + `[Save a copy…]` │ `[Destination · Sharing ▾]` (opens `DestinationPopover`, `≤166 px`) + `[🔒 Encrypt]` (quiet clickable `[🔒 Encrypt ⓘ]` when unavailable) + sole neutral primary `[↑ Upload]` (swapping cleanly for a `340×36 px` `ExportProgressBar` backed by `progress.exportFraction` + `[Cancel]` during export). |
| **Total Client Area** | **`900 px`** | **`700 px`** | **+37% larger video stage area on open; 0 px stage shift across all edit and alert states; 0 px video overlap from output/destination popovers.** |

---

## 2. What This Removes
1. **Permanent `280 px` right sidebar (`ReviewPanel`)** and its 6-row `"No edits yet"` keycap tutorial billboard.
2. **Stacked double top chrome (`40 px` custom title + `52 px` tool bar = `92 px`)**, replaced by one `48 px` Studio Tool Bar beneath the native desktop title bar.
3. **Compact `300 px` `EditsOverlay`** with nested dual scrollbars, `fitRows()` clipping race, `setRightInset(308)` black stage void, and duplicate Cut `Restore` button.
4. **Full-width 7th horizontal `uploadWarningStrip_`** that shrank the video on upload-limit warnings, and compact Band 3's empty `38 px` idle second row.
5. **Permanent `38–44 px` `"No covers yet"` empty trough** and **`12 px` dead overview track gap** at `Fit` zoom.
6. **Persistent on-canvas cover label pills** that overlapped top-left resize handles and adjacent recorded lines.
7. **Oversized combined output/destination popover & duplicate checkboxes**, replaced by two focused popovers anchored flush above Band 5 (`FormatPopover` over `[MP4 · H.264 ▾]`, `~144 px`, and `DestinationPopover` over `[Destination · Sharing ▾]`, `≤ 166 px` for 1–3 destinations — **0 px overlap with Band 2 or Band 3 at `1440×900`**, and **0 px video overlap at `1100×700`**).
8. **Four oversized `"Set to playhead"` buttons** across stacked sidebar rows, replaced by visually distinct inline boundary controls (`[⇤]` seek + `3.8:1`-framed editable `QLineEdit` + `[▼| Here]` playhead-mark button) directly above the filmstrip.
9. **Heavy bordered `[Skim]` / `[Snap]` bricks and permanent amber status dots**, reversed `v 1×` speed chevron, two-click `Fit · 90% ▾` and `🔍 Fit ▾` dropdowns, truncated `8.2–12.6` timestamps, blanket band opacity dimming during export, and CSS-style blurred drop shadows over the GPU stage.

---

## 3. Detailed Design of Every Band & State

### 3.1 Studio Tool Bar (`48 px`, `36 px` controls)
- **Tool Cluster (invariant labels across selection states):**
  - `[Select]` (`V`) — stays labeled across desktop (`1440×900`) and normal compact widths (`1100×700`), collapsing to `36×36` icon-only **only** when `StudioToolBar::resizeEvent` measures an actual slot collision (for example, at `1100×700` when both a Band 1 warning pill and `[Edits · 4 ▾]` are present simultaneously); active during selection/idle.
  - `[✂ Cut]` (`C`) — enabled whenever no cover placement is active: cuts the active time selection immediately, or if no span is selected, arms **Cut Range** mode (`Drag on the filmstrip to cut a span` + `[Cancel]`) so dragging on the filmstrip cuts directly on release. Disabled while a cover box is being placed.
  - `[Redact]` (`X`) and `[Blur]` (`B`) — highlighted **only** while cover placement mode is armed (`armRedact` / `armBlur`), never merely when an existing cover is selected.
  - Separator + `[Undo]` (`36×36`, `Ctrl+Z`) and `[Redo]` (`36×36`, `Ctrl+Shift+Z`).
- **Expanding Center Status & Privacy Slot (`QSizePolicy::Expanding`):** Displays one prioritized zero-shift pill (`36 px` tall with `28 px` internal action buttons) or quiet focus cue inline (never overlapping Band 2 at `1440×900` or `1100×700`):
  1. **Placement mode (`[Cancel]` ALWAYS stays in Band 1 — never teleports):**
     - `armRedact`: `Draw the redaction · 0:08.2 – 0:12.6` (or `whole recording`) + `[Cancel]` (tooltip: `Cancel cover placement (Esc)`).
     - `armBlur`: `Draw the blur · 0:08.2 – 0:12.6` + `[Cancel]` in Band 1, while **Band 3** displays the reversible-blur warning (`⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` + `[Switch to Redact]`), so `[Cancel]` never moves and the privacy warning is never suppressed while placing a blur.
     - `armCut`: `Drag on the filmstrip to cut a span` + `[Cancel]`.
  2. **Reversible-blur warning** (whenever an existing `Blur` cover is selected): `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` + neutral secondary **`[Convert to Redact]`** (explicitly distinguishing cover conversion from tool switching; `warningSurface` fill, `warning` 1 px border — never solid amber).
  3. **Destination limit warning** (when `DestinationPopover` is closed and the clip exceeds its destination's limit): `⚠ May be about 416 MB. Catbox max 200 MB.` + **`[↑ Upload to Litterbox (72h)]`** (at `1100×700`, `⚠ May be ~416 MB · Catbox max 200 MB` + **`[↑ Upload to Litterbox (72h)]`** — leading `↑` upload glyph makes immediate upload unmistakable, `(72h)` discloses temporary expiry, and `[Select]` collapses to icon-only when `[Edits · N ▾]` is also shown so nothing clips!).
  4. **Errors, Post-Export Size Refusal & Budget Stop (`recording.md:94-100`):**
     - Decode error: `⚠ Couldn't decode frame` + `[Retry preview]`.
     - Export failure: `⚠ Export failed` + `[Details…]` + `[Try again]`.
     - Exact post-export size refusal (`exportedBytes > destinationLimitBytes`): `⚠ Exported file is 214 MB. Catbox max is 200 MB.` + **`[↑ Upload to Litterbox (72h)]`** + **`[Save a copy…]`** (while `[↑ Upload]` disables until destination or format changes).
     - Recording size cap: `Recording stopped at the 500 MB limit`.
  5. **Saved copy receipt:** `✓ Saved copy` + `[Show in folder]` + `[Copy path]` + dismiss `[×]`.
  6. **Keyboard focus cue / transient note:** Quiet muted text (no pill border) `Arrows move the box · Esc for frames` when a cover owns canvas arrow keys, `Arrows pan video · Esc for frames` at `100%` pan focus, or a 1.5 s transient note (`Speed 2×`, `Undid: Cut`).
  - *Enlarged-text reflow (`150%` text):* If a center pill's `sizeHint()` still exceeds the gap after collapsing `[Select]` to icon-only and using compact wording, `StudioToolBar` moves the pill into an anchored top sub-bar without clipping its recovery button.
- **Right Cluster:**
  - **`[Fit · 51% | 100%]`** (`Fit · 34%` at `1100×700` for `1080p` clips; computed from live `frameRect.height() / sourceHeight`) 1-click `Ui::SegmentTrack` viewer zoom toggle (pan by drag and arrows at `100%`).
  - **`[Edits · 4 ▾]`** (hidden when `N == 0`; neutral `selected` count badge—never a loud amber dot). Opens the **Flat `Edits` Ledger Popover** (`304 px` wide, internal `QScrollArea` clamped dynamically in `showEvent` to `qMin(Ui::scaled(380), availableBodyHeight)`, child `QFrame` overlay with crisp `1 px` `borderStrong` outline, no blur shadow). Lists every Trim, Cut, and Cover in source order with icon, name, full uniform spaced en-dash `m:ss.s – m:ss.s` span (`Alt+← / →` shortcut hint aligned above the timestamps), and an always-reachable `28×28 px` trailing action icon (`↺` Reset trim / Restore cut, `🗑` Remove cover — quiet `textMuted` on idle rows, full `text` on selected/hovered/focused rows, with full accessible names & tooltips). Clicking any edit row (`Trim`, `Cut`, `Redaction`, or `Blur`) selects it, seeks to it, and **auto-closes the popover** so the video stage is never left obscured; clicking a trailing `↺`/`🗑` icon removes or restores that edit directly without requiring a separate selection click.

### 3.2 Full-Width Cinema Stage (`FrameView`)
- **GPU-accelerated live playback & scrubbing (`#2502`):** Smooth 60 fps scrubbing and playback; keeps last decoded frame while seeking. Before the first frame arrives on slow storage, shows a calm centered `Loading preview…` indicator on `well`.
- **Theme-Independent Cover Painting & Thin-Box Ergonomics:**
  - All committed covers active at the playhead are **always composited at 100% export opacity**—including while drawing a new cover in placement mode (an already-covered secret is never exposed during a subsequent placement).
  - **Honest drag-placement preview (`overlay-and-review.md:537`):** Dragging a new `Redact` box previews **100% opaque `#000000`** fill with a crisp `1 px` outer `#E8B66D` guide (`inset: -1 px` with dark outer hairline); dragging a new `Blur` box previews the exact Gaussian blur kernel with the same `1 px` outer guide—what the drag previews is pixel-for-pixel what release commits.
  - **Selected cover ring & handles:**
    - Boxes `≥ 36 px` tall and wide paint a flush dual-contrast ring strictly outside the mask's exact device bounds (`1 px` `#121212` inner + `2 px` `#E8B66D` amber + `1 px` `#121212` outer) with 8 handles (`8 px` idle, `10 px` hovered/dragged).
    - Single-line thin covers (`< 26 px` tall) paint a tighter outer ring (`0.75 px` `#121212` inner + `1.5 px` `#E8B66D` + `0.75 px` `#121212` outer) with **4 sleek `6 px` corner handles only** (omitting mid-edge handles along both tight edges so adjacent code lines above and below remain readable and interior drag-move stays unobstructed). Boxes `26–35 px` tall omit only mid-left/mid-right handles. During active `mouseMoveEvent` resize drags, handles hide and the ring thins to a `1 px` outer guide.
  - **No persistent label tag glued to canvas handles.**
  - **Selected-Cover Ghost Bounds:** When a cover is selected and the playhead sits outside `[start, end)`, a subtle dashed dual-contrast outline marks its spatial box on the canvas.

### 3.3 Single-Row Mid-Deck Workbench & Transport Bar (`WorkbenchBar`, `48 px`)
- **Single Row at `1440×900` AND `1100×700` (0 px stage shift mid-edit):** Because `Skim`, `Snap`, timeline zoom, `Source` time, and `Silent preview` live in Band 4's Timeline Header directly above the source ruler, Band 3 holds **only** output transport + the active contextual inspector. Even the widest worst-case inspector (`Blur 99` at `~758 px` or `Cut` at `~710 px`) plus left transport (`~272 px`) fits cleanly inside **`1100×700`** (`1,054 px < 1,076 px`) and leaves **`>340 px` of breathing room at `1440×900`**—eliminating compact mode's wasted `38 px` empty idle row! On resize or font change (e.g., `150%` text), `WorkbenchBar` evaluates `worstCaseOutputLeftHint + maxInspectorWidth() + divider + padding > width() - 24` once to switch cleanly to an invariant 2-row layout (`2 × Ui::scaled(42)`) so stage height never jumps mid-edit.
- **Left — Output Transport & Clock:**
  - `[▶]` Play/Pause (`36×36`, `Space`) + `[1× ▾]` fixed-width speed button (`46×36`, sized for `"0.5×"`).
  - **`[frame-back]` / `[frame-forward]`** (`32×36`, distinct film-frame + arrow `IconArt` glyphs for `,` `.` — never reusing `|<` / `>|`).
  - **Output Clock:** `0:00.0 / 0:32.0` (unedited) or `0:07.8 / 0:20.3` (edited); `Excluded` when playhead sits inside trimmed or cut footage (with exact source position always shown directly below in Band 4's `Source 0:16.2` header).
- **Center — In-Place Contextual Inspector (separated by crisp `1 px` vertical divider, visually distinct widget roles):**
  - **Unedited / idle:** Quiet plain muted text: `Drag filmstrip to select · I/O trim · C cut · X redact` (`I/O` slash avoids `"I O"` input/output misreading).
  - **Exporting:** Quiet factual summary `Exporting · MP4 (H.264) · System audio · 4 edits applied` (consistent across Stage, Band 3, and Band 4—never leaving a stale cover inspector visible while deselected).
  - **Time selection (`0:08.2 – 0:12.6 · 4.4 s`):** `[✂ Cut]` · `[Redact]` · `[Blur]` · `[Clear]`.
  - **`armRedact` placing:** Quiet read-only `Applies to 0:08.2 – 0:12.6 (4.4 s)` (sole `[Cancel]` stays in Band 1).
  - **`armBlur` placing:** Inline warning pill `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` + `[Switch to Redact]` (while Band 1 keeps `Draw the blur · 0:08.2 – 0:12.6 [Cancel]`).
  - **Visually Distinct `BoundaryControl` across ALL 4 temporal inspectors (`Trim`, `Cut`, `Redaction`, `Blur`):** Every boundary uses the exact same labels (**`Starts`** and **`Ends`**) and three clearly differentiated controls (`36 px` tall, `3 px` gap):
    1. **`[⇤]` / `[⇥]`** (`32×36 px` button): jumps the playhead to that edge (`Home` / `End` for covers, kept adjacent frame for cuts/trim).
    2. **`[ 0:08.2 ]`** (`QLineEdit` on `bg` with **`≥ 3.8:1` `controlOutline` border**): unmistakably editable direct `m:ss.s` entry (`Enter` commits, `Esc` reverts).
    3. **`[▼| Here]`** (playhead cap+stem glyph + `Here`, `36 px` tall): pulls that edge to the current playhead (`Shift+I`/`O` for covers, `I`/`O` for trim), visually tying directly to the playhead cap below without looking like a text-box submit button.
  - **Trim selected** (reachable via `[Edits · N ▾]` OR directly by clicking either Trim bracket or trimmed-off margin on Band 4): `Trim · 26.8 s kept` · `Starts` `[⇤]` `[ 0:02.6 ]` `[▼| Here]` · `Ends` `[⇥]` `[ 0:29.4 ]` `[▼| Here]` · `[↺ Reset]`.
  - **Cut selected:** `Cut · 6.5 s left out` · `[▶ Play across]` · `Starts` `[⇤]` `[ 0:13.0 ]` `[▼| Here]` · `Ends` `[⇥]` `[ 0:19.5 ]` `[▼| Here]` · `[↺ Restore]`.
  - **Redaction selected:** `Redaction 1` · `[Redact | Blur]` · `Starts` `[⇤]` `[ 0:08.2 ]` `[▼| Here]` · `Ends` `[⇥]` `[ 0:12.6 ]` `[▼| Here]` · `[🗑]` (`36×36 px`).
  - **Blur selected:** `Blur 2` · `[Redact | Blur]` · **`Strength`** `[− | 16 px | +]` (`32×36 px` `−`/`+` targets flanking a read-only `surface`-filled value pill—visually distinct from editable `QLineEdit` timestamps; wheel-safe 350 ms coalesced stepper) · `Starts` `[⇤]` `[ 0:22.1 ]` `[▼| Here]` · `Ends` `[⇥]` `[ 0:24.9 ]` `[▼| Here]` · `[🗑]` (`36×36 px`).

### 3.4 Locked-Height Adaptive Timeline Deck (`FilmstripTimeline`)
- **Timeline Header (`34 px` tall, `32 px` targets):**
  - **Left:** `Source 0:10.4 · 🔇 Silent preview` when edited (placing source playhead position directly above the source ruler), or `🔇 Silent preview` alone when unedited (hidden on silent captures that have no audio stream).
  - **Right:** Unified calm neutral checked toggles **`[✓ Skim]`** (`S`) and **`[✓ Snap]`** (`N`) (`pal.selected` + `pal.borderStrong` + check icon when ON, zero permanent amber dots), plus **`[− | Fit all ▾ | +]`** (`32×32 px` minus/plus targets + explicit `▾` chevron on `Fit all ▾` so the zoom ladder menu is immediately discoverable).
- **Two-tier ruler (`22 px`) & `11 px` outer trim gutters:** Both `11 px` Trim brackets sit in outer gutters outside the `[0, durationUs]` time axis (`[left + 11, right - 11]`), and the ruler labels, ticks, continuity rail, and cover lanes align to that exact inset. The ruler always displays `0:00` through the clip's **final duration (`0:32` / `3:14`)** right-aligned at `100%`.
- **Unedited vs. Edited Trim Brackets:** Unedited brackets (`trimStart == 0 && trimEnd == duration`) paint in **calm neutral charcoal/stone (`trimIdleBg` + `controlOutline`)** so untouched clips show zero false amber accents; active, hovered, or selected trims light up in `accent` amber.
- **Output Continuity Rail (`3 px`):** Shown **only** when trimmed or cut (`hasTrimOrCuts()`), painting `accent` over kept spans and `borderStrong` (`42%` alpha) over excluded spans.
- **Locked Deck Height (`174 px` default / `166 px` compact, `Ui::scaled()` — 0 px stage jump, `≥ 56 px` filmstrip floor mathematically guaranteed in EVERY combination):**
  - **0 covers (unedited):** Filmstrip fills `106 px` (`98 px` compact)—zero empty `"No covers yet"` trough.
  - **1+ disjoint covers (interval-packed):** Filmstrip yields internally to `74 px` (`66 px` compact) + one `24 px` Cover Lane; adding the `8 px` zoom overview bar (`+ 3 px` gap) leaves **`63 px`** (`1440×900`) and **`56 px`** (`1100×700`)—strictly `≥ 56 px`!
  - **Overlapping covers:** At `1440×900` (Fit zoom), filmstrip yields to `56 px` + two `20 px` Cover Lanes (`+N` chip for 3+ simultaneous overlaps). Whenever `availableHeight - 2*laneH - overviewH < Ui::scaled(56)` (e.g., compact height or zoomed with 2 simultaneous lanes), `FilmstripTimeline` caps visible cover lanes to `1 lane + [+N]` badge so the `56 px` filmstrip floor is **never** violated.
  - **Narrow-cover & narrow-cut ergonomics:** Short covers on multi-minute clips enforce a `28 px` visual/hit minimum bar width (`6 px` edge resize zones) so `2–3 s` covers remain clickable at `Fit all`. Cut spans `< 54 px` wide condense their top-pinned chip (`top: 2 px`, `white-space: nowrap`) from `✂ 6.5 s` to `✂` (with full duration in tooltip) so chips never wrap onto two lines.
- **Cuts, Trims, Playhead & Light-Mode Craft:**
  - Trimmed-off margins and hatched cuts use a **translucent dark scrim** in **both** Dark and Light modes so dark recorded thumbnails stay recognizable underneath without chalky white washout.
  - Playhead stroke runs cleanly through the filmstrip with zero white seam at `0:00` in Light mode, and continues as a subtle `1.5 px` background marker behind the cover lane so temporal alignment with cover bars reads at a glance without slicing bar text.

### 3.5 Coupled Delivery Footer & Zero-Overlap Popovers
- **Footer (`52 px`, `surface` fill, 1 px top hairline, uniform `36 px` controls):**
  - **Far left:** `Discard…` (borderless quiet disabled while exporting; opens `Discard recording` confirmation dialog when edits exist, stating `"Deletes the recording along with its trim, cuts, and covers. Copies you saved stay."`) │ `Not uploaded` (`textMuted`, or `Saved copy` in `success`) · `0:20.3 kept · ~14.2 MB` (omits `"kept"` on unedited clips and omits size for GIF/WebP until known).
  - **During export (`Save a copy…` or `Upload` preparing — zero blanket opacity wash):**
    - Bands 1, 3, and 4 retain normal surface contrast and full `7.5:1` readable clocks, ruler ticks, and clip stats (`visual-language.md:202`: *"Controls that can't work until the answer arrives may stay disabled, but their values stay readable"*). Interactive buttons disable via standard Qt `textDisabled` styling (quiet/ghost buttons stay borderless), and Band 3 shows the consistent `Exporting · MP4 (H.264) · System audio · 4 edits applied` summary.
    - Right footer collapses cleanly into a **`340×36 px` `ExportProgressBar`** (`Ui::paintRoundedBox`) backed by real `progress.exportFraction` (`Saving MP4 copy… 64%` or `Preparing MP4 for Project archive… 64%`, switching to an indeterminate pulse only while `exportFraction` is unavailable) with a **`≥ 3.1:1` contrast unfilled track (`progTrack`)** + **`[Cancel]`** (`36 px`).
  - **Right (strictly separated Local Output │ Upload clusters; fits `1100×700` unelided):**
    1. **`[✓ 🔊 System audio]` toggle** (unified neutral checked `pal.selected` + `pal.borderStrong` + check icon; label derived from `audioSources`: `System audio`, `Microphone`, or `Audio`; hidden when captured silent; disabled with `"GIF and WebP don't support audio"` tooltip for GIF/WebP).
    2. **Format trigger (`[🎬 MP4 · H.264 ▾]`, condensing to `[MP4 ▾]` below `1200 px`)** → opens focused **`FormatPopover`** (`284×144 px`, anchored `2 px` above Band 5 — sits **`26 px` below Band 3** and **`74 px` below the video stage**; 4-way `MP4 | WebM | GIF | WebP` + `H.264`/`H.265` + `1080p60` source badge + GIF/WebP `up to 60 s, 1280 px, no audio` note).
    3. **`[Save a copy…]`** — full label always preserved; disables while cover placement is armed or while exporting.
    4. **Divider (`│`)** — cleanly separates local saving from upload-only controls.
    5. **Destination trigger (`[Project archive · Shared link ▾]` or `[⚠ Catbox · Shared link ▾]`)** → opens focused **`DestinationPopover`** (`388×166 px` for 1–3 destinations + over-limit advisory; `126 px` without advisory) anchored `2 px` above Band 5.
       - **Zero overlap verified:** At `1440×900`, `DestinationPopover` (`166 px`) sits **`6 px` below Band 3** (`Band 4 = 174 px`) and **`54 px` below Band 2 (video stage)**. At `1100×700`, it sits **`44 px` below Band 2 (`0 px` video overlap)**. With 4+ destinations, its internal `QScrollArea` caps total popover height at `Ui::scaled(212)` so it still never touches the video frame at `1440×900` (`Band 3 + Band 4 = 222 px`). Pressing anywhere in `FilmstripTimeline` or `WorkbenchBar` auto-dismisses the popover immediately.
       - **Rows (flat radio rows, borderless status tags, explicit Encrypt support):**
         - `Catbox · Shared link` — `Up to 200 MB · Encrypt ≤ 64 MB` · `Over limit`
         - `Litterbox · Shared link` — `72 hours · Up to 1 GB · Encrypt ≤ 64 MB` · `Fits`
         - `Project archive · Shared link` — `S3 bucket · Supports Encrypt` · `Fits`
       - **Pinned Limit Advisory (outside scroll area, shown only when over limit):** `~416 MB · max 200 MB` + **`[↑ Upload to Litterbox (72h)]`** (`[Try H.265]` appears ONLY when `h265EstimateBytes <= destinationLimitBytes`, omitted here since `~265 MB > 200 MB`).
    6. **`[🔒 Encrypt]` toggle** (upload-only): OFF = standard secondary button; ON = `[✓ 🔒 Encrypt]` (`warningSurface` + `accent` border). When unavailable (e.g., Catbox > 64 MB split encryption), renders quietly (`surface` + subtle `border` hairline + `textMuted` + `ⓘ` — **never** louder than available OFF) and remains clickable to open a compact `276×68 px` local `QFrame` callout anchored directly above `[Encrypt ⓘ]` explaining the 64 MB split-file limit and offering a 1-click `[Switch to Project archive]` shortcut.
    7. **`[↑ Upload]`** — the window's **sole neutral primary button** (`primary` fill / `bg` foreground). Stays **enabled** on pre-export estimates (`recording.md:75-76`); disables **only** on exact exported size refusal, unsupported file type, or while placing a cover.

---

## 4. Interaction Model, Keyboard Flow & `#1786` Feel Fixes

All validated `#1786` pointer physics and keyboard bindings are preserved and all three remaining feel bugs are resolved:
1. **Calm GPU Skimming:** Activates on deliberate sideways intent (`≥12 px`, `3:1` horizontal) or `150 ms` rest off grips. Disengaging skim always clears `FrameView::skim_` (`100 ms` crossfade) even while the pointer stays inside `FilmstripTimeline`. Active skims never silently expire after `1.5 s` while the skim hairline remains visible.
2. **Focus & Arrow-Key Ownership:** All buttons, `BoundaryControl` fields, and `Edits` rows keep `Qt::TabFocus` with visible `visual-language.md` focus rings. Clicking empty canvas always clears `arrowsClaimed_` and returns arrow keys to frame stepping. While `FrameView` owns arrows, Band 1's center slot displays `Arrows move the box · Esc for frames` (or `Arrows pan video · Esc for frames`), and `Esc` always releases arrows.
3. **Wheel Safety:** Every dropdown, spin box, and segmented control uses `Ui::choiceBox()` or `Ui::wheelSafe<T>()`; only `FilmstripTimeline` (`wheel-input:`) consumes wheel events.
4. **Shortcuts:** `Space` play/pause · `J`/`K`/`L` shuttle · `,`/`.` & `←`/`→` 1 frame · `Shift+←`/`→` 1 s · `↑`/`↓` edit points · `Alt+←`/`→` Edits list · `Home`/`End` cover/clip kept bounds · `I`/`O` trim · `Shift+I`/`O` cover bounds · `[`/`]` time selection · `V` Select · `C` Cut / Cut Range · `X` Redact · `B` Blur · `Delete`/`Backspace` cut selection or remove cover · `S` Skim · `N` Snap · `=`/`-`/`Shift+Z` timeline zoom · `E` Edits ledger · `Ctrl+Z` / `Ctrl+Shift+Z` Undo/Redo · `Ctrl+Enter` Upload (plain `Enter` never uploads unless Upload has focus) · `Esc` cancel drag/placement/popover/arrows.

---

## 5. Qt 6 Widgets & Agent Control Parity

- **100% native Qt 6 Widgets (Qt 6.4.2+):** `ReviewWindow` (native desktop frame + `StudioToolBar` + `FrameView` + `WorkbenchBar` + `FilmstripTimeline` + `DeliveryFooter`), `EditsLedgerPopup` (`QFrame`), `FormatPopover` (`QFrame`), `DestinationPopover` (`QFrame` + `QScrollArea`), `EncryptInfoCallout` (`QFrame`), and `ExportProgressBar` (`QWidget`).
- **Rounded boxes & glyphs:** `Ui::paintRoundedBox`, `Ui::roundedClip`, `Ui::roundedPath` exclusively; `putgd::IconArt` 24-unit outline glyphs only (adding `audio-on`, `audio-off`, `frame-back`, `frame-forward`, `playhead-pin`); all strings in `src/strings/en/record.toml`.
- **Full `recording.review` & MCP Parity:** Every existing action routes through the exact same UI handlers, plus `panel` drives `EditsLedgerPopup`, `armCut` arms Cut Range mode, `setAudio` toggles `[System audio]`, `formatPopover` controls `FormatPopover`, and `destinationPopover` controls `DestinationPopover`.
