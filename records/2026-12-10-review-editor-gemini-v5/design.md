# Recording Review Window (`ReviewWindow`) — Redesign Specification (v5)

## 1. Architectural Thesis: The Unified Screening Workbench

The current `ReviewWindow` stacks 6–7 horizontal slabs beside a permanent `280 px` right sidebar (`~224,000 px²`) filled with a 6-row keyboard cheat sheet on initial open, squeezing the recorded video to ~36% of the window (and ~28% when an upload-limit banner appears) and clipping rows in a dual-scrollbox compact overlay.

This redesign replaces that stacked form layout with a **Full-Width Screening Workbench**: five disciplined, edge-to-edge horizontal bands under the native desktop title bar, with **zero permanent sidebar**, **zero video layout shift** across every editing and operational state, and **contextual editing controls anchored 40 px from both the video frame and the filmstrip**.

### Native Desktop Window Chrome (`visual-language.md` Compliance)
- Following `visual-language.md` ("Recording review keeps the desktop title bar to preserve frame area and fit at enlarged text sizes; its Not uploaded state lives in the footer"), `ReviewWindow` uses the **desktop's own title bar** (`Review recording — put.gd`) and puts `Not uploaded` once in the bottom Delivery Footer.
- This eliminates duplicate top chrome under `PUTGD_SYSTEM_DECORATIONS=1`, preserves full OS window-drag ergonomics, and frees `~240 px` inside Band 1 so placement prompts and reversible-blur warnings fit inline even at `1100×700` without ever overlapping the video frame.

### Exact Vertical & Horizontal Geometry (Client Area)

| Band | `1440×900` Default | `1100×700` Compact | Role |
| --- | --- | --- | --- |
| **1. Studio Tool Bar** | `44 px` | `44 px` | Tools (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), expanding zero-shift center status/warning slot (`QSizePolicy::Expanding`), `[Fit · N% \| 100%]`, flat `Edits · N ▾` ledger popover trigger. |
| **2. Cinema Stage** | `604 px × 1440 px` (locked) | `386 px × 1100 px` (locked) | Full-width `well` (`#121212` / `#EDEDEA`) framing GPU-decoded 60 fps footage (`#2502`). Never resizes for tool arming, selection, blur warnings, limit warnings, or covers. |
| **3. Mid-Deck Workbench** | `44 px` (invariant at width) | `2×Ui::scaled(38)` (`76 px` at 1.0×, invariant at width) | Row 1: Play, Speed, Frame-step, Output/Source clock, `Silent preview` (left) + `Skim`/`Snap`/`[− \| Fit all \| +]` (right). Center (or Row 2 on compact / 150% text, evaluated once against `worstCaseEditedLeftHint + maxInspectorWidth() + rightHint + 4×Ui::scaled(12)` on resize so stage height never jumps mid-edit): in-place contextual inspector framed by crisp `1 px` vertical cluster dividers. |
| **4. Adaptive Timeline Deck** | `156 px` (locked) | `142 px` (locked) | Two-tier ruler (`24 px`) aligned to `11 px` outer trim gutters (`0:00` aligns across ruler, Trim In, and playhead), `3 px` Output Continuity Rail (shown only when trimmed or cut), locked-height internal split between proportional `16:9` GPU filmstrip tiles (`≥56 px` minimum) and interval-packed Cover Lanes (+ `8 px` zoom overview bar when `> Fit`). |
| **5. Delivery Footer** | `52 px` | `52 px` (deterministic 2-row reflow at 150% text) | Far left: isolated `Discard…` (disabled while exporting) │ `Not uploaded` · live clip stats. Right (strictly separated local vs. upload clusters): calm neutral 1-click `[System audio]` + `[MP4 · H.264 ▾]` (opens focused `FormatPopover`) + `[Save a copy…]` │ `[Destination · Sharing ▾]` (opens focused `DestinationPopover`, `~226 px` tall — zero video overlap!) + `[Encrypt]` (with local callout when unavailable) + sole primary `[Upload]` (swapping cleanly for a `34 px` `ExportProgressBar` backed by `progress.exportFraction` + `[Cancel]` during export). |
| **Total Client Area** | **`900 px`** | **`700 px`** | **+41% larger video stage area on open; 0 px stage shift across all edit and alert states.** |

---

## 2. What This Removes
1. **Permanent `280 px` right sidebar (`ReviewPanel`)** and its 6-row `"No edits yet"` keycap tutorial billboard.
2. **Stacked double top chrome (`40 px` custom title + `52 px` tool bar = `92 px`)**, replaced by one `44 px` Studio Tool Bar beneath the native desktop title bar.
3. **Compact `300 px` `EditsOverlay`** with nested dual scrollbars, `fitRows()` clipping race, `setRightInset(308)` black stage void, and duplicate Cut `Restore` button.
4. **Full-width 7th horizontal `uploadWarningStrip_`** that shrank the video from `90%` to `79%` on upload-limit warnings.
5. **Permanent `38–44 px` `"No covers yet"` empty trough** and **`12 px` dead overview track gap** at `Fit` zoom.
6. **Persistent on-canvas cover label pills** that overlapped top-left resize handles and adjacent recorded lines.
7. **Oversized combined output/destination popover & duplicate checkboxes** (replaced by two focused, zero-stage-overlap popovers: `FormatPopover` over `[MP4 · H.264 ▾]` and `DestinationPopover` over `[Destination · Sharing ▾]`, with zero duplicate audio/encrypt checkboxes).
8. **Four oversized `"Set to playhead"` buttons** across stacked sidebar rows (replaced by consistent `[⇤ | 0:08.2 | Here]` / `[⇥ | 0:12.6 | Here]` joined controls with an inline editable `QLineEdit` timestamp field right beside the filmstrip).
9. **Heavy bordered `[Skim]` / `[Snap]` bricks**, reversed `v 1×` speed chevron, two-click `Fit · 90% ▾` and `🔍 Fit ▾` dropdowns, truncated `8.2–12.6` timestamps, and CSS-style blurred drop shadows over the GPU stage.

---

## 3. Detailed Design of Every Band & State

### 3.1 Studio Tool Bar (`44 px`)
- **Tool Cluster (invariant labels across selection states):**
  - `[Select]` (`V`) — stays labeled across desktop and compact widths (`1100×700`), collapsing to icon-only (`32×32`) only when `StudioToolBar::resizeEvent` detects an actual slot collision at enlarged text; active during selection/idle.
  - `[✂ Cut]` (`C`) — enabled whenever no cover placement is active: cuts the active time selection immediately, or if no span is selected, arms **Cut Range** mode (`Drag on the filmstrip to cut a span` + `[Cancel]`) so dragging on the filmstrip cuts directly on release. Disabled while a cover box is being placed.
  - `[Redact]` (`X`) and `[Blur]` (`B`) — highlighted **only** while cover placement mode is armed (`armRedact` / `armBlur`), never merely when an existing cover is selected.
  - Separator + `[Undo]` (`Ctrl+Z`) and `[Redo]` (`Ctrl+Shift+Z`).
- **Expanding Center Status & Privacy Slot (`QSizePolicy::Expanding`):** Displays one prioritized zero-shift pill inline (never overlapping the video stage at `1440×900` or `1100×700`):
  1. **Placement mode:** `Draw the redaction · 0:08.2 – 0:12.6` (or `whole recording`) + `[Cancel]` (tooltip: `Cancel placement (Esc)`), or `Drag on the filmstrip to cut a span` + `[Cancel]`. During `armBlur`, Band 1 keeps the reversible-blur warning while Band 3 displays `Draw the blur · 0:08.2 – 0:12.6 · [Cancel]`, so the privacy warning is never suppressed while placing a blur.
  2. **Reversible-blur warning** (whenever `Blur` is armed or selected): `⚠ Blur may be reversible. Use Redact for private information.` + neutral secondary **`[Use Redact]`** (`warningSurface` fill, `warning` 1 px border — never solid amber).
  3. **Destination limit warning** (when `DeliveryPopover` is closed and the clip exceeds its destination's limit): `⚠ May be about 416 MB. Catbox accepts up to 200 MB.` + neutral secondary **`[Upload to Litterbox instead]`** (at `1100×700`, tightens cleanly to `⚠ May be about 416 MB · Catbox max 200 MB` + **`[Upload to Litterbox instead]`** — preserving `"instead"` with zero overflow and zero duplicate warning when the popover is open!).
  4. **Errors / Budget stop:** `⚠ Couldn't decode frame` + `[Retry preview]`, `⚠ Export failed` + `[Details]` + `[Try again]`, or `Recording stopped at the 500 MB limit`.
  5. **Saved copy receipt:** `✓ Saved copy` + `[Show in folder]` + `[Copy path]` + dismiss `×`.
  6. **Keyboard focus cue / transient note:** `Arrows move cover · Esc for frames`, `Arrows pan video · Esc for frames`, or 1.5 s note (`Speed 2×`, `Undid: Cut`).
  - *Measured-overflow priority:* If a center pill's `sizeHint()` exceeds the measured gap between left and right tool clusters (e.g., at `1100×700` when `Edits · N ▾` is also visible), `StudioToolBar::resizeEvent` first collapses `[Select]` to `32×32` icon-only (`+46 px`) and uses compact warning phrasing (`Blur may be reversible · Use Redact for secrets [Use Redact]`) so alerts still fit inline at `1.0×` text; only if overflow remains at enlarged `150%` text does it move to an anchored top sub-bar—never clipping its recovery button.
- **Right Cluster:**
  - **`[Fit · 54% | 100%]`** (`Fit · 34%` at `1100×700` for `1080p` clips) 1-click `Ui::SegmentTrack` viewer zoom toggle (pan by drag and arrows at `100%`).
  - **`[Edits · 4 ▾]`** (hidden when `N == 0`; neutral `selected` count badge—never a loud amber dot). Opens the **Flat `Edits` Ledger Popover** (`304 px` wide, internal `QScrollArea` clamped dynamically in `showEvent` to `qMin(Ui::scaled(380), availableBodyHeight)`, child `QFrame` overlay with crisp `1 px` `borderStrong` outline, no blur shadow). Lists every Trim, Cut, and Cover in source order with icon, name, full uniform spaced en-dash `m:ss.s – m:ss.s` span (with header shortcut hint `Alt+← / →` aligned above the timestamp column), and a reserved `28×28 px` trailing icon button (`↺` Reset trim / Restore cut, `🗑` Remove cover, with full tooltips & accessible names) painted **only on the selected row, keyboard-focused row, or after 150 ms hover**. Clicking a spatial cover row selects it, seeks to it, and **auto-closes the popover** so top-right covers and their handles are immediately unobstructed.

### 3.2 Full-Width Cinema Stage (`FrameView`)
- **GPU-accelerated live playback & scrubbing (`#2502`):** Smooth 60 fps scrubbing and playback; keeps last decoded frame while seeking. Before the first frame arrives on slow storage, shows a calm centered `Loading preview…` indicator on `well`.
- **Theme-Independent Cover Painting & Thin-Box Ergonomics:**
  - All committed covers active at the playhead are **always composited at export opacity**—including while drawing a new cover in placement mode (a secret already covered is never exposed during a subsequent placement!).
  - Selected cover outline paints a **flush dual-contrast ring strictly outside the mask's exact device bounds** (`1 px` `#121212` inner ring at `maskRect.adjusted(-1, -1, 1, 1)` + `2 px` `#E8B66D` bright amber at `adjusted(-3, -3, 3, 3)` + `1 px` `#121212` outer hairline), guaranteeing zero unmasked pixel bleed inside the visible frame and >7:1 contrast over both dark terminals and light pages in Dark and Light themes. During active `mouseMoveEvent` resize or placement drags, the ring thins to a `1 px` translucent outer guide (`alpha 150`) and hides handles so adjacent pixels stay unobstructed while aligning edges. Blur boxes preview with the exact export Gaussian blur kernel.
  - **Handles:** 8 handles (`8 px` idle, `10 px` hovered/dragged) on boxes `≥ 36 px` tall and wide; on thin single-line covers (`< 36 px` tall or wide), mid-edge handles along the short axis hide and inward resize zones clamp to `≤ 25%` of cover thickness so the interior stays easy to drag-move.
  - **No persistent label tag glued to canvas handles.**
  - **Selected-Cover Ghost Bounds:** When a cover is selected and the playhead sits outside `[start, end)`, a subtle dashed dual-contrast outline marks its spatial box on the canvas.

### 3.3 Mid-Deck Workbench & Transport Bar (`WorkbenchBar`)
- **Invariant 1-Row / 2-Row Breakpoint (0 px stage shift mid-edit):** On resize or font change, `WorkbenchBar` measures `worstCaseEditedLeftHint + maxInspectorWidth() + rightHint + 4×Ui::scaled(12)` using worst-case edited clock width (`"99:59.9 / 99:59.9 · source 99:59.9"`) and widest inspector page (`"Blur 99"`). If it fits inside `width() - 24`, the window uses **one `44 px` row** with crisp `1 px` `controlOutline` (45% alpha) vertical cluster dividers across every state; otherwise (compact `1100×700` or `150%` text), it uses **two unified `Ui::scaled(38)` rows** on the same `surface` fill separated by a `1 px` hairline (allowing clean 2-line Row 2 wrap only if `150%` text exceeds `1060 px`)—so selecting or deselecting any edit NEVER changes `WorkbenchBar` height or shifts `FrameView`.
- **Left — Transport & Clock:**
  - `[▶]` Play/Pause (`Space`) + `[1× ▾]` fixed-width speed button (sized for `"0.5×"`).
  - **`[frame-back]` / `[frame-forward]`** (distinct film-frame + arrow `IconArt` glyphs for `,` `.` — never reusing `|<` / `>|`!).
  - **Output / Source Clock:** `0:00.0 / 0:32.0 output` when unedited; `0:07.8 / 0:20.3 · source 0:10.4` once edited (omitting redundant `"output"` once `"· source"` is shown to give Band 3 generous breathing room); `source 0:16.2 · excluded` on dropped footage.
  - **Silent preview indicator:** Always keeps consistent muted label (`🔇 Silent preview`) across both unedited and edited states so it never looks like a clickable mute toggle or contradicts `[🔊 System audio]`.
- **Center (or Row 2) — In-Place Contextual Inspector:**
  - **Unedited / idle:** Quiet plain muted text (no bordered keycap clutter): `Drag filmstrip to select · I O trim · C cut · X redact`.
  - **Time selection (`0:08.2 – 0:12.6 · 4.4 s`):** `[✂ Cut]` · `[Redact]` · `[Blur]` · `[Clear]`. While placement mode is armed in Band 1, Band 3 shows a quiet read-only `Applies to 0:08.2 – 0:12.6 (4.4 s)` note (omitting `[Clear]` and duplicate tools) so Band 1 `[Cancel]` is the sole unambiguous exit.
  - **Consistent Boundary Controls (`BoundaryControl`) across ALL 4 temporal inspectors (`Trim`, `Cut`, `Redaction`, `Blur`):** Every boundary uses the exact same labels (**`Starts`** and **`Ends`**) and the exact same left-to-right order (**`[⇤ | 0:08.2 | Here]`** and **`[⇥ | 0:12.6 | Here]`**) with full `text` contrast and `28–32×30 px` pointer targets. The center timestamp sits inside a crisp inset `QLineEdit` accepting direct `m:ss.s` entry (`Enter` commits, `Esc` reverts); `⇤`/`⇥` seek to the first/last kept frame of a cover or kept frame adjacent to a cut/trim; `Here` sets that edge to the current playhead (tooltip: `Set start/end to current playhead (Shift+I/O)` for covers, `(I/O)` for trim, or `Set cut edge to current playhead`).
  - **Trim selected:** `Trim` · `Starts [⇤ | 0:02.6 | Here]` · `Ends [⇥ | 0:29.4 | Here]` · `[Reset]`.
  - **Cut selected:** `Cut · 6.5 s left out` · `[▶ Play across]` · `Starts [⇤ | 0:13.0 | Here]` · `Ends [⇥ | 0:19.5 | Here]` · `[Restore]` (secondary button role).
  - **Redaction selected:** `Redaction 1` (no redundant leading icon since `[Redact | Blur]` immediately follows) · `[Redact | Blur]` · `Starts [⇤ | 0:08.2 | Here]` · `Ends [⇥ | 0:12.6 | Here]` · `[🗑]` (`30×30 px`).
  - **Blur selected:** `Blur 2` (no redundant leading icon) · `[Redact | Blur]` · `[− | 16 px | +]` (wheel-safe 350 ms coalesced stepper, accessible name `"Blur strength"`) · `Starts [⇤ | 0:22.1 | Here]` · `Ends [⇥ | 0:24.9 | Here]` · `[🗑]` — leaving `>20 px` clear margin on both sides of the Band 3 dividers at `1440×900`.
- **Right — Timeline Options:**
  - Quiet `Skim` (`S`) and `Snap` (`N`) indicator chips (`6 px` dot when active—exclusive to Band 3 mode chips).
  - 1-click **`[− | Fit all | +]`** timeline zoom stepper (no magnifying glass; reads `Fit all` at `1×` and `2×`, `4×`, etc. when zoomed; clicking center opens the zoom ladder menu).

### 3.4 Locked-Height Adaptive Timeline Deck (`FilmstripTimeline`)
- **Two-tier ruler (`24 px`) & `11 px` outer trim gutters:** Both `11 px` Trim brackets sit in outer gutters outside the `[0, durationUs]` time axis (`[left + 11, right - 11]`), and the ruler labels, ticks, continuity rail, and cover lanes align to that exact inset. At `0:00.0`, the `0:00` ruler tick, inner edge of Trim In, and the playhead all align on the exact same pixel X.
- **Output Continuity Rail (`3 px`):** Shown **only** when the clip has a trim or cut (`hasTrimOrCuts()`), avoiding idle line noise on unedited clips; paints `accent` over kept spans and `borderStrong` (`42%` alpha in Light mode) over excluded spans.
- **Locked Deck Height (`156 px` default / `142 px` compact — 0 px stage jump, `56 px` filmstrip floor always enforced):**
  - **0 covers:** Filmstrip fills `114 px` (`100 px` compact)—zero empty `"No covers yet"` trough.
  - **1+ disjoint covers (interval-packed):** Filmstrip yields internally to `82 px` (`68 px` compact) + one `26 px` Cover Lane.
  - **Overlapping covers:** At `1440×900`, filmstrip yields to `58 px` + two `22 px` Cover Lanes (+ `+N` chip for 3+ simultaneous overlaps). At compact heights (`< 150 px`), caps at **1 visible cover lane + `+N` chip** so the filmstrip stays `≥ 56 px` even when zoomed with the `8 px` overview track!
- **Cuts, Trims, Playhead & Light-Mode Craft:**
  - Both trimmed-off margins (`rgba(18, 20, 23, 0.58)`) and hatched cuts (`rgba(20, 20, 20, 0.62)` + subtle diagonal stripes) use a **translucent dark scrim** in **both** Dark and Light modes so dark recorded video thumbnails stay clearly recognizable underneath without chalky white washout.
  - Compact **`✂ 6.5 s`** micro-chip (`18 px` tall) pins flush (`top: 2 px`) to the cut's top seam.
  - Playhead stroke terminates cleanly at `stripRect().bottom()`, never slicing cover bar labels.
  - Unselected cover bars use `controlOutline` (`#82827B` in Light mode, `3.8:1`, filled with `pal.selected` `#ECEBE6` for clear separation on Light `#FFFFFF` `bg`; `#7C7C78` in Dark mode) for crisp contrast.

### 3.5 Coupled Delivery Footer & Compact Output Popover
- **Footer (`52 px`, `surface` fill, 1 px top hairline, uniform `34 px` control height):**
  - **Far left:** `Discard…` (quiet with `danger` hover; disabled while exporting) │ `Not uploaded` (`textMuted`, or `Saved copy` in `success`) · `0:20.3 kept · ~14.2 MB` (keeps `"kept"` only when edited; omits `"kept"` on unedited clips and omits size for GIF/WebP until known).
  - **During export (`Save a copy…` or `Upload` preparing):** The right delivery controls collapse cleanly into a dedicated `34 px` `ExportProgressBar` (`Ui::paintRoundedBox`) backed by real `progress.exportFraction` (`Saving MP4 copy… 64%` for `saveCopy` or `Preparing MP4 for Project archive… 64%` for `upload`, switching to a gliding indeterminate pulse only while `exportFraction` is unavailable) + `[Cancel]`. Meanwhile `Discard…`, editing, playback, and delivery controls disable without hiding the current preview frame—fitting cleanly at `1440×900`, `1100×700`, and `150%` text.
  - **Right (strictly separated Local Output │ Upload clusters; fits `1100×700` with zero overflow):**
    1. **1-click `[🔊 System audio]` toggle** (label derived from `audioSources`: `System audio`, `Microphone`, or `Audio`; hidden when captured silent) — calm neutral active fill (`pal.selected` + `pal.borderStrong`, NEVER amber warning tint, reserving amber strictly for `Encrypt`, warnings, and edit marks; NO duplicate status dot, NO duplicate checkbox inside the popover). Disabled with `"GIF and WebP don't support audio"` tooltip for GIF/WebP.
    2. **Format trigger (`[🎬 MP4 · H.264 ▾]`, condensing to icon-free `[MP4 ▾]` below `1200 px`)** — sits right beside `[Save a copy…]` and opens the focused **`FormatPopover`** (`256 px` wide, `~172 px` tall — 4-way `MP4 | WebM | GIF | WebP` + side-by-side `H.264`/`H.265` + GIF/WebP `Max 60 s · 1280 px` — zero overlap with video or Band 3).
    3. **`[Save a copy…]`** — full label always preserved.
    4. **Divider (`│`)** — cleanly separates local saving from upload-only controls.
    5. **Destination trigger (`[Project archive · Shared link ▾]` or `[⚠ Catbox · Shared link ▾]`)** — sits strictly on the Upload side so over-limit amber borders never sit next to `[Save a copy…]` and fits **unelided** at `1100×700`; opens the focused **`DestinationPopover`** anchored directly above it. At extreme narrow widths (`<1040 px` or `150%` text), elides only the destination profile prefix while **always preserving `· Shared link` / `· Private upload`**.
    6. **`[🔒 Encrypt]` toggle** — separated from local saving so it reads unambiguously as upload-only (subtle accent border + `warningSurface` wash when ON). When unavailable (e.g., Catbox > 64 MB split encryption), renders with `surfaceRaised` + `controlOutline` + info indicator (`textSecondary`, visibly clickable) and opens a compact local **`QFrame` callout** (`268×64 px`) anchored directly above `[Encrypt ⓘ]` explaining the 64 MB split-file limit—zero `850 px` eye jump and zero collision with Band 1 warnings.
    7. **`[↑ Upload]`** — the window's **sole neutral primary button** (`primary` fill / `bg` foreground). Stays **enabled** on pre-export estimates (`recording.md:75-76`); disables **only** on exact exported size refusal, unsupported file type, or while placing a cover.
- **Focused `DestinationPopover` (`368 px` wide, `~226 px` tall — sits strictly below the video stage & Band 3, internal `QScrollArea` clamped dynamically in `showEvent` to `qMin(Ui::scaled(360), availableBodyHeight)` for >3 destinations, crisp `1 px` `borderStrong` `Ui::paintRoundedBox` outline, NO blur shadow, auto-dismisses on any press in `FilmstripTimeline` or `WorkbenchBar`):**
  - **Header (`32 px`):** `Upload to` · `3:14.0 · 1080p60 · ~416 MB` (surfaces clip resolution & frame rate; omits `"kept"` when unedited).
  - **Destination rows (flat radio rows, borderless status tags, explicit Encrypt support on every row):**
    - `Catbox · Shared link` — `Up to 200 MB · Encrypt up to 64 MB` · `Over limit`
    - `Litterbox · Shared link` — `Expires in 72 hours · Up to 1 GB · Encrypt ≤ 64 MB` · `Fits`
    - `Project archive · Shared link` — `S3 bucket · Supports Encrypt` · `Fits`
  - **Pinned Limit Advisory (outside scroll area, shown only when over limit):** `"May be about 416 MB. Catbox max 200 MB."` + **`[↑ Upload to Litterbox instead]`** (leading upload glyph makes immediate upload unmistakable; `[Try H.265]` appears inside `FormatPopover` / advisory ONLY when `h265EstimateBytes <= destinationLimitBytes`, omitted here since `~265 MB > 200 MB`).

---

## 4. Interaction Model, Keyboard Flow & `#1786` Feel Fixes

All validated `#1786` pointer physics and keyboard bindings are preserved and all three remaining feel bugs are resolved:
1. **Calm GPU Skimming:** Activates on deliberate sideways intent (`≥12 px`, `3:1` horizontal) or `150 ms` rest off grips. Disengaging skim always clears `FrameView::skim_` (`100 ms` crossfade) even while the pointer stays inside `FilmstripTimeline`. Active skims never silently expire after `1.5 s` while the skim hairline remains visible.
2. **Focus & Arrow-Key Ownership:** Buttons and `Edits` rows keep `Qt::TabFocus`. Clicking empty canvas always clears `arrowsClaimed_` and returns arrow keys to frame stepping. While `FrameView` owns arrows, Band 1's center slot shows `Arrows move cover · Esc for frames` (or `Arrows pan video · Esc for frames`), and `Esc` always releases arrows.
3. **Wheel Safety:** Every dropdown, spin box, and segmented control uses `Ui::choiceBox()` or `Ui::wheelSafe<T>()`; only `FilmstripTimeline` (`wheel-input:`) consumes wheel events.
4. **Shortcuts:** `Space` play/pause · `J`/`K`/`L` shuttle · `,`/`.` & `←`/`→` 1 frame · `Shift+←`/`→` 1 s · `↑`/`↓` edit points · `Alt+←`/`→` Edits list · `Home`/`End` cover/clip kept bounds · `I`/`O` trim · `Shift+I`/`O` cover bounds · `[`/`]` time selection · `V` Select · `C` Cut / Cut Range · `X` Redact · `B` Blur · `Delete`/`Backspace` cut selection or remove cover · `S` Skim · `N` Snap · `=`/`-`/`Shift+Z` timeline zoom · `E` Edits ledger · `Ctrl+Z` / `Ctrl+Shift+Z` Undo/Redo · `Ctrl+Enter` Upload (plain `Enter` never uploads unless Upload has focus) · `Esc` cancel drag/placement/popover/arrows.

---

## 5. Qt 6 Widgets & Agent Control Parity

- **100% native Qt 6 Widgets (Qt 6.4.2+):** `ReviewWindow` (native desktop frame + `StudioToolBar` + `FrameView` + `WorkbenchBar` + `FilmstripTimeline` + `DeliveryFooter`), `EditsLedgerPopup` (`QFrame`), `DeliveryPopover` (`QFrame` + `QScrollArea`).
- **Rounded boxes & glyphs:** `Ui::paintRoundedBox`, `Ui::roundedClip`, `Ui::roundedPath` exclusively; `putgd::IconArt` 24-unit outline glyphs only (adding `audio-on`, `audio-off`); all strings in `src/strings/en/record.toml`.
- **Full `recording.review` & MCP Parity:** Every existing action routes through the exact same UI handlers, plus `panel` drives `EditsLedgerPopup`, `armCut` arms Cut Range mode, `setAudio` toggles the 1-click audio button, and `deliveryPopover` controls the unified output popover.
