# Recording Review Window (`ReviewWindow`) — Converged Redesign Specification (v1)

## 1. Architectural Thesis: The Unified Screening Workbench

The current `ReviewWindow` stacks 6–7 horizontal slabs beside a permanent `280 px` right sidebar (`~224,000 px²`) filled with a 6-row keyboard cheat sheet on initial open, squeezing the recorded video to ~36% of the window (and ~28% when an upload-limit banner appears) and clipping rows in a dual-scrollbox compact overlay.

This redesign replaces that stacked form layout with a **Full-Width Screening Workbench**: five disciplined, edge-to-edge horizontal bands with **zero permanent sidebar**, **zero video layout shift** across every editing and operational state, and **contextual editing controls anchored 40 px from both the video frame and the filmstrip**.

### Exact Vertical & Horizontal Geometry

| Band | `1440×900` Default | `1100×700` Compact | Role |
| --- | --- | --- | --- |
| **1. Studio Header** | `44 px` | `44 px` | Window identity + `Not uploaded`, 2D & temporal tools (`Select`, `Cut`, `Redact`, `Blur`, `Undo`, `Redo`), zero-shift center status/warning slot, `[Fit · N% \| 100%]`, flat `Edits · N ▾` popover trigger, window controls. |
| **2. Cinema Stage** | `604 px × 1440 px` (locked) | `396 px × 1100 px` (locked) | Full-width `well` (`#121212` / `#EDEDEA`) framing GPU-decoded 60 fps footage (`#2502`). Never resizes for tool arming, selection, blur warnings, limit warnings, or covers. |
| **3. Mid-Deck Workbench** | `44 px` (1 row; wraps to `2×38 px` if `sizeHint()` overflows) | `76 px` (`2×38 px` deterministic 2-row reflow) | Row 1: Play/Speed/Frame-step/Output-Source clock (left) + `Skim`/`Snap`/`[− \| Fit \| +]` (right). Center (or Row 2 when compact / 150% text): live in-place contextual inspector (`Idle hint`, `Time selection`, `Trim`, `Cut`, `Redact`, `Blur`). |
| **4. Adaptive Timeline Deck** | `156 px` (locked) | `132 px` (locked) | Two-tier ruler (`24 px`), `3 px` Output Continuity Rail, locked-height internal split between lush GPU filmstrip (`114 px` unedited → `82 px` with 1 cover lane → `58 px` with 2 overlapping lanes) and interval-packed Cover Lanes + `8 px` zoom overview bar when `> Fit`. |
| **5. Delivery Footer** | `52 px` | `52 px` | Far left: isolated `Discard…` + live output facts (or inline limit warning + `Upload to <alt> instead`, or inline `Ui::ActivityStrip` export progress). Right: `[MP4 · H.264 ▾]`, 1-click `[System audio]`, `[Save a copy…]`, `[Encrypt]`, `[Destination · Sharing ▾]`, primary `[Upload]`. |
| **Total** | **`900 px`** | **`700 px`** | **+41% larger video stage area on open vs. `origin/nightly`; 0 px shift on edit or warning.** |

### Window Chrome & `PUTGD_SYSTEM_DECORATIONS=1`
- By default on X11 and Wayland, Band 1 uses `Ui::WindowHeader::Density::Compact` (`44 px`, matching `ReviewWindow.cpp:985`) with system window drag on empty header area and `— □ ×` on the right (honoring desktop button layout).
- Under `PUTGD_SYSTEM_DECORATIONS=1`, the desktop title bar shows `Review recording — put.gd`; Band 1 hides `Review recording` and `— □ ×` while keeping `Not uploaded`, the tools, the center alert slot, `[Fit | 100%]`, and `Edits · N ▾` in one `44 px` row—zero duplicate title, zero extra band.

---

## 2. What This Removes
1. **Permanent `280 px` right sidebar (`ReviewPanel`)** and its 6-row `"No edits yet"` keycap tutorial billboard.
2. **Stacked double top chrome (`40 px` title + `52 px` tool bar = `92 px`)**, consolidated into one `44 px` Studio Header (`−48 px` vertical chrome).
3. **Compact `300 px` `EditsOverlay`** with nested dual scrollbars, `fitRows()` clipping race, `setRightInset(308)` black stage void, and duplicate Cut `Restore` button.
4. **Full-width 7th horizontal `uploadWarningStrip_`** that shrank the video from `90%` to `79%` whenever a clip exceeded a destination limit.
5. **Permanent `38–44 px` `"No covers yet"` empty trough** and **`12 px` dead overview track gap** at `Fit` zoom on unedited recordings.
6. **Persistent on-canvas cover label pills** that overlapped top-left resize handles and adjacent recorded lines.
7. **Permanently disabled `Cut` button** on initial open (now arms 1-drag **Cut Range** mode when no span is selected).
8. **Four oversized `"Set to playhead"` buttons** across stacked sidebar rows (replaced by compact joined `[⇤ | 0:08.2 | Set]` / `[0:12.6 | ⇥ | Set]` controls right beside the filmstrip).
9. **Heavy bordered `[Skim]` / `[Snap]` boxes**, reversed `v 1×` speed chevron, two-click `Fit · 90% ▾` and `🔍 Fit ▾` dropdowns, truncated `8.2–12.6` timestamps, and hidden audio toggle inside the Format menu.

---

## 3. Detailed Design of Every Band & State

### 3.1 Studio Header (`44 px`)
- **Identity:** `Review recording` (14 px semibold, `text`) + `Not uploaded` (12 px, `textMuted` — or `Saved copy` in `success` after a local copy of the current revision is saved).
- **Tool Cluster (invariant labels across all widths & states):**
  - `[Select]` (icon-only, `32×32`, `V`) — active during selection/idle.
  - `[✂ Cut]` (`C`) — **always enabled**: cuts the active time selection immediately, or if no span is selected, arms **Cut Range** mode (`Drag on the filmstrip to cut a span` + `[Cancel]`), creating a cut directly on release.
  - `[Redact]` (`X`) and `[Blur]` (`B`) — highlighted **only** while cover placement mode is armed (`armRedact` / `armBlur`), never merely because an existing cover is selected.
  - Separator + `[Undo]` (`Ctrl+Z`) and `[Redo]` (`Ctrl+Shift+Z`).
- **Reserved Center Status & Privacy Slot:** Displays one prioritized item at a time with zero layout shift:
  1. **Placement mode:** `Draw the redaction · 0:08.2 – 0:12.6` (or `whole recording`) + `[Cancel]` (`Esc`), or `Drag on the filmstrip to cut a span` + `[Cancel]`.
  2. **Reversible-blur warning** (whenever `Blur` is armed or selected): `⚠ Blur may be reversible. Use Redact for private information.` + neutral secondary **`[Use Redact]`** button (`warningSurface` fill, `warning` 1 px border — never a solid amber CTA).
  3. **Errors / Budget stop:** e.g., `⚠ Couldn't decode frame` + `[Retry preview]`, or `⚠ Export failed` + `[Details]` + `[Try again]`, or `Recording stopped at the 500 MB limit`.
  4. **Saved copy receipt:** `✓ Saved copy` + `[Show in folder]` + `[Copy path]` + dismiss `×`.
  5. **Keyboard focus cue / transient note:** `Arrows move cover · Esc for frames`, `Arrows pan video · Esc for frames`, or 1.5 s note (`Speed 2×`, `Undid: Cut`).
  - **Narrow / 150% text fallback:** Whenever `centerSlotWidth < pill->sizeHint().width()`, the alert renders as a **non-refitting floating pill centered `8 px` inside the top of the Stage well**, preserving its full text and recovery button without shrinking the video.
- **Right Cluster:**
  - **`[Fit · 84% | 100%]`** 1-click `Ui::SegmentTrack` viewer zoom toggle (at `100%`, drag or arrow keys pan at 1 source pixel per device pixel).
  - **`[Edits · N ▾]`** button (hidden when `N == 0`; shown with subtle accent count pill once 1+ edits exist). Opens the **Flat `Edits` Ledger Popover** (`296 px` wide, child `QFrame` overlay anchored `6 px` below the button — never `Qt::Popup` so Wayland grabs never break). Lists every Trim, Cut, and Cover in source order with icon, name, full uniform `m:ss.s–m:ss.s` span (never dropping `0:`), and a reserved `28 px` trailing verb (`Reset` / `Restore` / `Remove`, visible on selected/focused rows and after 150 ms hover). **Never embeds a details form**—clicking any row selects that edit, seeks to it, and updates the Mid-Deck Workbench in place.

### 3.2 Full-Width Cinema Stage (`FrameView`)
- **GPU-accelerated live playback & scrubbing (`#2502`):** Smooth 60 fps scrubbing and playback; keeps last decoded frame while seeking (never flashes black or upscaled tiles).
- **Loading / Initial Decode State:** Before the first frame arrives on slow storage, shows a calm centered `Loading preview…` indicator on `well`; filmstrip tiles populate end-first in ~150 ms.
- **Theme-Independent Cover Painting:**
  - Selected cover outline always paints a **dual-contrast ring**: `2 px` bright `#E8B66D` amber inside a `1 px` `#121212` dark outer hairline (ensuring >7:1 contrast against both dark terminals and white documents in BOTH Dark and Light themes).
  - 8 resize handles (`8 px` idle, `10 px` hover/drag; `16×16 px` corner targets and `6 px` side bands; live composited cover preview while moving/resizing).
  - **No persistent label tag glued to the cover's top-left handle**—neighboring recorded lines remain completely unobstructed.
  - **Selected-Cover Ghost Bounds:** When a cover is selected and the playhead sits outside `[start, end)`, a subtle dashed dual-contrast outline marks its spatial box on the video so `Shift+I` / `Shift+O` retiming stays grounded.

### 3.3 Mid-Deck Workbench & Transport Bar (`WorkbenchBar`)
- **Responsive 1-Row / 2-Row Rule:** Computes exact `leftHint + centerHint + rightHint + gaps`. If it fits inside `width() - 32`, renders as **one `44 px` bar**. Otherwise (compact `1100×700`, `150%` text, or wide Blur inspector on mid-width windows), deterministically splits into **Row 1 (`38 px`: Transport left + Skim/Snap/Zoom right)** and **Row 2 (`38 px`: full-width Contextual Inspector)**—never cramming or clipping.
- **Left — Transport & Clock:**
  - `[▶]` Play/Pause (`Space`) + `[1× ▾]` fixed-width speed menu (`0.5×`, `1×`, `2×`, `4×`; sized for `"0.5×"` so transport never jitters).
  - `[Prev frame]` / `[Next frame]` (`,` `.`).
  - **Output / Source Clock:** `0:00.0 / 0:32.0 output` on unedited clips; `0:07.8 / 0:20.3 output · source 0:10.4` once trimmed or cut; `source 0:16.2 · excluded` when parked inside a cut or outside trim. Hover tooltip shows exact frame index.
  - **Silent preview indicator:** Quiet muted-speaker glyph + `Silent preview` when idle; compact muted-speaker glyph with `"Preview is silent"` tooltip during editing.
- **Center — In-Place Contextual Inspector:**
  - **Unedited / nothing selected:** Quiet muted line: `Drag filmstrip to select · I O trim · C cut · X redact` (vanishes once an edit is selected; zero boxed cheat sheet).
  - **Time selection (`0:08.2 – 0:12.6 · 4.4 s`):** `[✂ Cut]` · `[Redact]` · `[Blur]` · `[Clear]`.
  - **Trim selected:** `Trim` · `Starts [⇤ | 0:02.6 | Set]` · `Ends [0:29.4 | ⇥ | Set]` · `[Reset]`.
  - **Cut selected:** `Cut · 6.5 s left out` · `[▶ Play across]` · `Starts [0:13.0 | Set]` · `Ends [0:19.5 | Set]` · `[Restore]` (secondary button role—never primary white).
  - **Redaction selected:** `Redaction 1` · `[Redact | Blur]` · `From [⇤ | 0:08.2 | Set]` · `Until [0:12.6 | ⇥ | Set]` · `[🗑]` (Remove).
  - **Blur selected:** `Blur 2` · `[Redact | Blur]` · `[− | 16 px | +]` (wheel-safe coalesced 350 ms blur strength, accessible name `"Blur strength"`) · `From [⇤ | 0:22.1 | Set]` · `Until [0:24.9 | ⇥ | Set]` · `[🗑]`.
  - *Disambiguated boundary controls:* `⇤` / `⇥` (`Home` / `End`) jump to the first / last **kept** covered frame (disabled with `"Excluded from output"` tooltip when excluded); `[Set]` (`Shift+I` / `Shift+O`) sets that edge to the playhead.
- **Right — Timeline Options:**
  - Quiet `Skim` (`S`) and `Snap` (`N`) indicator chips (`6 px` accent dot when active, subtle hover surface—no heavy bordered bricks).
  - 1-click **`[− | Fit | +]`** zoom stepper (`−` / `+` step one level immediately; clicking `Fit` / `4×` opens the full zoom ladder menu).

### 3.4 Locked-Height Adaptive Timeline Deck (`FilmstripTimeline`)
- **Two-tier ruler (`24 px`):** Top `14 px` holds source timestamps (`0:00`, `0:04`, ..., `source time` at right); bottom `10 px` holds tick marks, the `9 px` playhead cap, and the skim flag (`≈0:05.3` → `0:05.3` once exact frame arrives). Playhead cap never overlaps `0:00`.
- **Output Continuity Rail (`3 px`):** Directly above the filmstrip—`accent` over kept spans, muted `border` over trimmed/cut spans.
- **Locked Deck Height (`156 px` default / `132 px` compact — 0 px stage jump across all states):**
  - **0 covers:** Filmstrip tiles fill `114 px` (`90 px` compact)—lush 16:9 keyframe thumbnails, zero `"No covers yet"` empty box.
  - **1+ disjoint covers (interval-packed):** Filmstrip yields internally to `82 px` + one `26 px` Cover Lane (`6 px` gap).
  - **Overlapping covers:** Filmstrip yields internally to `58 px` + two `22 px` Cover Lanes (+ reserved `+N` chip at lower-right opening `Edits` at the first hidden cover).
  - **Zoomed (`> Fit`):** `8 px` interactive overview bar (`16 px` hit zone) sits cleanly at the bottom (`10 px` internal yield from filmstrip height, still `0 px` stage jump).
- **Cuts & Playhead Craft:**
  - Hatched cuts keep video thumbnails faintly recognizable underneath; a compact **`✂ 6.5 s`** pill anchors to the cut's top seam rather than blocking the middle of the frame.
  - Playhead stroke terminates cleanly at `stripRect().bottom()` so it never slices through cover bar labels.
  - Trim brackets: `11 px` accent grips with `4 px` inward / `8 px` outward hit zones (so starting a range selection near a trim edge never hijacks the bracket). Unselected cover outer edge zones narrow to `4 px` with deferred selection past the `3 px` drag dead zone.

### 3.5 Coupled Delivery Footer & Output Popover
- **Footer (`52 px`, `surface` fill, 1 px top hairline):**
  - **Far left:** `Discard…` (quiet button with `danger` hover, isolated from positive actions) · subtle divider · **Contextual status slot**:
    - *Normal:* `0:20.3 kept · ~14.2 MB` (mono digits, `textMuted`; omits size for GIF/WebP until known).
    - *Over destination limit:* Amber warning chip (`⚠ May be about 416 MB · Catbox limit is 200 MB`) + neutral secondary **`[Upload to Litterbox instead]`** button. On compact `1100×700`, the chip condenses cleanly to `⚠ ~416 MB > 200 MB` + `[Use Litterbox]` with full prose inside the popover and tooltip.
    - *Exporting (`Save a copy…` or `Upload` preparing):* Inline `Ui::ActivityStrip` progress (`Exporting MP4… 64%`) + `[Cancel]`; editing controls lock cleanly without hiding the preview.
  - **Right (causal Output → Privacy → Commit pipeline):**
    1. **`[MP4 · H.264 ▾]`** — opens the unified **Output & Delivery Popover**.
    2. **1-click `[🔊 System audio]` toggle** (named for recorded track: `System audio`, `Microphone`, or `Audio & mic`; hidden if no audio was recorded; disabled with `"GIF and WebP don't support audio"` tooltip on GIF/WebP).
    3. **`[Save a copy…]`** — full label preserved at `1100×700`.
    4. **`[🔒 Encrypt]` toggle** — shown when destination supports encryption; active accent outline when ON; locked/disabled (`Ui::setLocked`) with click-to-explain refusal when Catbox blocks >64 MB split encryption. Never duplicated inside the popover.
    5. **`[Project archive · Shared link ▾]`** — opens the **Output & Delivery Popover** focused on Destinations; ALWAYS preserves `· Shared link` / `· Private upload` even at `1100×700`.
    6. **`[↑ Upload]`** — the window's **sole neutral primary button** (`primary` fill / `bg` text). Stays **enabled** on pre-export estimates (`recording.md:75-76`); disables **only** on exact exported size refusal, unsupported file type, or while placing a cover.
- **Unified Output & Delivery Popover (`384 px` wide, max-height `480 px` in a `QScrollArea`, child `QFrame` overlay anchored `8 px` above footer right edge—never covering the center of the video or trim handles):**
  - **Format** (sentence case): 4-way `Ui::Segmented` control: **`MP4 | WebM | GIF | WebP`**.
  - **Codec:** Standard `QRadioButton` rows with live estimated size (`H.264 — Broad compatibility · ~416 MB`, `H.265 — Smaller file · ~265 MB`). For GIF/WebP shows animation limit note (`Max 60 s · 1280 px`) and `[Trim to 60 s]` if kept duration exceeds the limit.
  - **Audio:** Standard `QCheckBox` (`Include system audio`, synced with footer toggle; disabled for GIF/WebP).
  - **Destination:** Radio rows with truthful badges (`Catbox · Shared link` — `200 MB limit` in `warning`; `Litterbox · Shared link (72h)` — `Fits · 1 GB limit` in `success`; `Project archive · Private upload` — `Fits · Encrypt ready`).
  - **Limit & Encryption Note** (only when triggered, plain `voice.md` short sentences, zero semicolons): e.g., `"This clip may be about 416 MB. Catbox accepts files up to 200 MB. Encrypted clips over 64 MB upload a data file beside the page, which Catbox links can't serve."` + neutral `[Try H.265]` and `[Upload to Litterbox instead]` buttons.

---

## 4. Interaction Model, Keyboard Flow & `#1786` Feel Fixes

All validated `#1786` pointer physics and keyboard bindings are preserved and three remaining feel bugs are resolved:
1. **Calm GPU Skimming (fixes stale skim frame & 1.5 s silent expiry):** Skimming activates only on deliberate sideways intent (`≥12 px`, `3:1` horizontal) or `150 ms` rest off grips; `FrameSkimmer` leverages `#2502` VA-API/NVDEC decode for near-instant exact frames. Disengaging skim (vertical exit, grip dwell, entering cover lane) **always** clears `FrameView::skim_` with a `100 ms` crossfade even while the pointer stays inside `FilmstripTimeline`. Active skims do not silently expire after `1.5 s` while the pointer rests on the timeline: keys (`I`, `O`, `[`, `]`, `Space`, arrows) act on the visibly skimmed frame as long as the skim hairline is visible.
2. **Focus & Arrow-Key Ownership (fixes 100% zoom trap):** Buttons and `Edits` rows keep `Qt::TabFocus` so mouse clicks never hijack `Space` or `[` `]`. Clicking empty canvas **always** clears `arrowsClaimed_` and returns arrow keys to frame stepping. While `FrameView` owns arrows (selected cover or Tab-focused at 100% zoom), the header center slot shows `Arrows move cover · Esc for frames` (or `Arrows pan video · Esc for frames`), and `Esc` always releases arrows cleanly.
3. **Wheel Safety:** Every dropdown, spin box, and segmented control uses `Ui::choiceBox()` or `Ui::wheelSafe<T>()`; only `FilmstripTimeline` (`wheel-input:`) consumes wheel events to scroll/zoom.
4. **Shortcuts:** `Space` play/pause · `J`/`K`/`L` shuttle · `,`/`.` & `←`/`→` 1 frame · `Shift+←`/`→` 1 s · `↑`/`↓` edit points · `Alt+←`/`→` Edits list · `Home`/`End` cover/clip kept bounds · `I`/`O` trim · `Shift+I`/`O` cover bounds · `[`/`]` time selection · `V` Select · `C` Cut (or arm Cut Range) · `X` Redact · `B` Blur · `Delete`/`Backspace` cut selection or remove cover · `S` Skim · `N` Snap · `=`/`-`/`Shift+Z` timeline zoom · `E` Edits ledger · `Ctrl+Z` / `Ctrl+Shift+Z` Undo/Redo · `Ctrl+Enter` Upload (plain `Enter` never uploads unless Upload has focus) · `Esc` cancel drag/placement/popover/arrows.

---

## 5. Qt 6 Widgets & Agent Control Parity

- **100% native Qt 6 Widgets (Qt 6.4.2+):**
  - `ReviewWindow` (`Ui::WindowHeader::Compact` + `FrameView` + `WorkbenchBar` + `FilmstripTimeline` + `DeliveryFooter`), `EditsLedgerPopup` (`QFrame`), `DeliveryPopover` (`QFrame` + `QScrollArea`).
  - All rounded fills/outlines/clips use `Ui::paintRoundedBox`, `Ui::roundedClip`, `Ui::roundedPath`; zero stylesheet `border-radius` or `drawRoundedRect`.
  - All glyphs come from `putgd::IconArt` (`src/ui/IconArt.cpp`), adding at most 2 minimal 24-unit outline glyphs (`audio-on`, `audio-off`, `magnet` if desired for Snap) — zero external icon libraries.
  - All user-visible strings live in `src/strings/en/record.toml`.
- **Full `recording.review` & MCP Parity:** Every existing action (`seek`, `play`, `pause`, `speed`, `frameStep`, `setIn`, `setOut`, `setTrim`, `resetTrim`, `trimToLimit`, `selectRange`, `clearSelection`, `cut`, `selectCut`, `adjustCut`, `restoreCut`, `playAcross`, `undo`, `redo`, `armRedact`, `armBlur`, `cancelPlacement`, `placeMask`, `addMask`, `selectMask`, `selectEdit`, `nextEdit`, `previousEdit`, `seekCoverStart`, `seekCoverEnd`, `setCoverEdge`, `setCoverEdgeToPlayhead`, `setMaskIn`, `setMaskOut`, `coverKind`, `useSolidCover`, `strength`, `removeMask`, `timelineZoom`, `timelineFit`, `zoomIn`, `zoomOut`, `setSkimming`, `setSnapping`, `retimeCover`, `setCutEdge`, `scrollTimeline`, `moreCovers`, `markSelection`, `editPoint`, `viewerZoom`, `viewerPan`, `skim`, `skimEnd`, `format`, `destination`, `encrypt`, `saveCopyDialog`, `discard`, `retryExport`, `retryPreview`, etc.) routes through the exact same UI handlers, plus `panel` controls `EditsLedgerPopup`, `armCut` arms Cut Range mode, `setAudio` toggles the 1-click audio button, and `deliveryPopover` opens/closes the unified output popover.
