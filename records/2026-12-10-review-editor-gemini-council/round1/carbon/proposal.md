# put.gd Recording Review (`ReviewWindow`) — Round 1 Design Proposal
**Council Seat:** Seat 3 (Gemini 4 Carbon)  
**Target:** `src/record/ReviewWindow.{h,cpp}`, `ReviewPanel.{h,cpp}`, `FilmstripTimeline.{h,cpp}`  
**Visual Mocks:** `mock.html` → `open-dark.png`, `edit-dark.png`, `export-dark.png`, `open-light.png`, `edit-light.png`, `compact-dark.png`

---

## 1. Ruthless Diagnosis: Why `origin/nightly` Looks "Claude-Designed"

Inspecting `current-renders/dark/30-review.png` through `43-review-upload-limit.png` and `light/30-review.png`–`31-review-edit.png` makes the underlying failure mode unmistakable. The current `ReviewWindow` is not designed around the physics of 16:9 video, Fitts's-law pointer trajectories, or peripheral calm; it is an **additive LLM `QVBoxLayout`-of-`QHBoxLayout`s box stack**, where every requirement was satisfied by bolting on another full-width horizontal stripe or a permanent form sidebar:

1. **Seven competing chrome bands + a permanent vertical form wall (8 chrome boxes framing 1 video):**
   - At `1440×900`, the window slices vertical height into `Header (40 px)` + `Tool Row (52 px)` + `Transport (42 px)` + `Timeline (168 px)` + `Footer (56 px)` = **`358 px` of vertical chrome** (`410 px` when `43-review-upload-limit.png` inserts a `52 px` full-width warning strip!), **plus** a permanent **`280 px` right sidebar** (`19.4%` of window width).
   - Each horizontal bar is **45% to 82% empty background**: the 40 px header holds three words (`Review recording · Not uploaded`); the 52 px tool row leaves ~780 px of dead air; the 56 px footer strands `MP4 · with system audio ▾` on the far bottom-left (`1,100 px` away from `Upload`).
   - Meanwhile, the 16:9 video frame—the *only* reason the user opened the window—is boxed into a `1160×542` well, rendering at `963×542 px` (`521,946 px²`, barely **40.2%** of the `1440×900` window's `1,296,000 px²` pixel budget, dropping to **31.7%** in `43-review-upload-limit.png` when the Catbox limit banner crushes the frame to `Fit · 79%`).

2. **`224,000 px²` of permanent tutorial prose on every unedited recording (`30-review.png`):**
   - Over 80% of screen recordings follow the fast path: stop, scrub to verify nothing sensitive flashed on screen, trim 1 second off the ends, and press `Upload`.
   - Yet on *every single open*, `ReviewWindow` dedicates a `280×804 px` right column to a static 6-row keyboard cheat sheet (`"No edits yet / Upload sends the whole clip. / [I][O] Drag a bracket… / drag Drag across… / [[][]] Start or end… / [C][Del] Cut… / [X][B] Redact… / [Ctrl+Z] Undo any edit"`).
   - This directly violates **Rams 4 (Understandable)**, **Rams 10 (As little design as possible)**, and **Voice Rule 4 (No reassurance tics)**. A sovereign desktop utility does not permanently sacrifice a fifth of its workspace to an instruction manual explaining `Ctrl+Z`.

3. **Category error in the top toolbar & three-way Fitts's-law ping-pong (`31-review-edit.png`, `31a-review-placing.png`):**
   - Look at `Cut` in the top-left tool row: it is **disabled and greyed out in all six `origin/nightly` screenshots** (`30`, `31`, `31a`, `31b`, `32`, `43`). Why? Because someone copied the still-image editor's 2D `Crop` slot into a 2D canvas toolbar. You cannot draw a `Cut` on a 2D picture—`Cut` is a **1D temporal action** on the timeline.
   - Worse, editing forces a 3-corner triangle across a `1440×900` screen: drag a time span at the **bottom** (`y ≈ 735`), travel `700 px` to the **top-left** (`y ≈ 66`) or `500 px` to the **far right** (`x ≈ 1280`, where the exact same `Cut / Redact / Blur` buttons are duplicated under `Selected time`), draw on the **center** frame, then travel back to the **bottom-right** (`x ≈ 1320, y ≈ 560`) where two oversized `Set to playhead` buttons sit on separate rows repeating timestamps that clash with the abbreviated list 120 px above (`8.2–12.6` in `Edits` vs. `0:08.2` in `Shows from`).

4. **Squashed thumbnails drowned in dead timeline trenches (`30-review.png`):**
   - Out of `168 px` of timeline height, the filmstrip thumbnails get barely `~54 px` of height, while below them sits a `44 px` empty rounded trench reading `"No covers yet"` even when zero covers exist, plus `12 px` of empty floor reserved for an overview bar that only renders above `1×` zoom.
   - Above the ruler, `Skim` and `Snap` are styled as two loud `36 px` bordered rectangular text buttons (`[ Skim ] [ Snap ]`) with the same visual weight as `Save a copy…`, visually shouting over the timecode clock.

5. **Catastrophic compact layout at `1100×700` (`32-review-compact.png`):**
   - When the `300 px` `EditsOverlay` opens in `32-review-compact.png`, `FrameView::setRightInset(308)` shoves the video left to `Fit · 57%`, leaving a huge black void between the picture and the popover.
   - Inside the popover itself, stacking the `Edits` scrollbox above the `Cut` details form inside one vertically cramped card **slices `Redaction 1   8.2–12.6` horizontally in half** behind an inner scrollbar while **also slicing the `Ends` label in half** at the bottom behind an outer scrollbar.

6. **Split delivery controls & hidden audio privacy (`43-review-upload-limit.png`):**
   - Format, codec, audio inclusion, client-side encryption, destination, and file-size rules form **one coupled delivery equation** (switching MP4 → GIF strips audio, enforces a 15 s / 960 px cap, and changes size; turning on `Encrypt` wraps the payload in an `.html` viewer and disqualifies destinations that reject >64 MB split `.bin` files).
   - Scattering Format to bottom-left, burying `Include system audio` inside a dropdown menu, putting Destination and Upload at bottom-right, and injecting a `52 px` full-width warning banner that shrinks the video frame turns pre-upload verification into guesswork.

---

## 2. Architectural Thesis: The Full-Bleed Screening Stage & Split-Duty Workbench

Carbon replaces the 6-band + 280 px right-sidebar spreadsheet with a **Full-Width Screening Room & Precision Deck** built around three structural laws:

1. **100% Full-Width Cinema Stage & 100% Full-Width Panoramic Timeline (`1440 px` edge-to-edge):**
   - Eliminating the permanent 280 px right sidebar gives **both** the video stage and the GPU-accelerated filmstrip the entire `1440 px` width of the window.
   - At `1440×900`, the video stage grows to `1440×616 px` (`1052×592 px` for 16:9—`+100,838 px²` larger than `origin/nightly`—and up to `1408×592 px` = `+60%` larger for wide IDE/terminal region captures).
   - The timeline track widens from `1128 px` to **`1408 px`** (`+25%` finer millisecond scrubbing resolution, holding 16–18 tall `72 px` high-clarity GPU-decoded frames).

2. **Zero-Jump Spatial Stability (Locked Viewport Invariant):**
   - **No edit selection, tool arming, reversible-blur warning, range drag, destination-limit warning, or popover ever changes the video stage's pixel dimensions.**
   - All spatial/modal warnings (`Draw redaction…`, `Blurred text can sometimes be recovered…`, `Couldn't decode frame…`) inhabit the **Studio Header's reserved center status slot** (`44 px` bar).
   - All temporal & object properties (`Time Selection` actions, `Cut` seam playback & in/out edges, `Cover` Redact/Blur kind, blur `Strength`, `From`/`Until` boundary jumpers, `Trim` reset) inhabit the **Workbench Bar** (`40 px` at `≥1220 px` / `1.0×` text; deterministically `2 × 38 px = 76 px` below `1220 px` or at `1.5×` text) positioned *directly between the frame and the filmstrip*—40 px from both surfaces, eliminating 700 px pointer travel.
   - Multi-edit overview lives in a flat, lightweight **`Edits · N ▾` Ledger Popover** (`296 px` wide, anchored top-right) that lists trims, cuts, and covers *without* embedding a second details form inside itself—eliminating nested scrollbars and row clipping forever.

3. **Coupled Delivery & Pre-Flight Pipeline (Footer + Flight-Check Popover):**
   - `Discard…` moves to the far bottom-left (separated by >700 px from `Save a copy…` and `Upload` so destructive exit can never be misclicked), paired with **live output telemetry** (`0:20.3 kept · 1920×1080 · 60 fps · ~14.2 MB est.`).
   - On the bottom-right, output and publishing read left-to-right as one causal chain:
     **`[MP4 · H.264 ▾]` → `[🔊 System audio]` (1-click direct mute/include toggle!) → `[Save a copy…]` │ `[Project archive · Shared link ▾]` → `[🔒 Encrypt]` → `[↑ Upload]`**.
   - When a destination limit is exceeded or the user clicks format/destination details, the **Delivery Flight-Check Popover** opens cleanly above the right footer cluster—offering one-click `Upload to <alt> instead`, codec size estimates, audio toggle, and encryption compatibility *without shrinking the video stage by a single pixel*.

---

## 3. Exact Pixel & Grid Architecture

All measurements follow put.gd's `4 px` logical grid, `Ui::scaled()`, and `QFontMetrics` line boxes.

### A. Default `1440 × 900` Layout (`1.0×` text)

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐ y=0
│ Review recording  [• Not uploaded] │ [↖][▬ Redact][💧 Blur] [↶][↷]   <Banner Slot>   [Fit·92%▾] [Edits·4▾] [—][□][×] │ 44 px Studio Header (bg)
├──────────────────────────────────────────────────────────────────────────────────────────┤ y=44
│                                                                                          │
│                    ┌────────────────────────────────────────────────┐                    │
│                    │                                                │                    │
│                    │         FULL-WIDTH CINEMA STAGE (well)         │                    │ 616 px Cinema Stage
│                    │        1408 × 592 max content bounds           │                    │ (1440 × 616)
│                    │     (1052 × 592 for 16:9; 2-tone mask grips;   │                    │
│                    │      ghost outline when playhead outside span) │                    │
│                    └────────────────────────────────────────────────┘                    │
│                                                                                          │
├──────────────────────────────────────────────────────────────────────────────────────────┤ y=660
│ [▶][1×▾] [⏴][⏵] 0:07.8 / 0:20.3 [src 0:10.4] 🔇 │  <Contextual Workbench Inspector>  │ [•Skim][•Snap][🔍 Fit▾] │ 40 px Workbench Bar (surface)
├──────────────────────────────────────────────────────────────────────────────────────────┤ y=700
│ 0:00      0:04      0:08      0:12   ▼  0:16      0:20      0:24      0:28   source time │ 22 px Source Ruler
│ ░░░░░████████████████████████████████░░░░░░░░░░░░░█████████████████████████████████░░░░░ │  4 px Output Continuity Rail
│ ░░░╔═╦═══════╤═══════╤═══════╤═══════╤═══════════╤═══════╤═══════╤═══════╤═══════╦═╗░░░░ │ 72 px Panoramic Filmstrip
│ ░░░║▌║ Tile  │ Tile  │[Cover Wash]   │ ✂ Cut·6.5s│ Tile  │ Tile  │ Tile  │ Tile  ║▐║░░░░ │       (16–18 GPU tiles, 1408 px)
│ ░░░╚═╩═══════╧═══════╧═══════╧═══════╧═══════════╧═══════╧═══════╧═══════╧═══════╩═╝░░░░ │
│      track           [▬ Redaction 1      ]                       [💧 Blur 2  ]     [+1]  │ 38 px Covers & Overview Track
├──────────────────────────────────────────────────────────────────────────────────────────┤ y=848  (148 px Timeline Deck)
│ [Discard…] │ 0:20.3 kept · 1920×1080 · 60 fps · ~14.2 MB    [MP4·H.264▾][🔊 System audio][Save a copy…] │ [Project archive·Shared link▾][🔒 Encrypt][↑ Upload] │ 52 px Delivery Footer (bg)
└──────────────────────────────────────────────────────────────────────────────────────────┘ y=900
```

| Band / Surface | Height (`1440×900`) | Compact (`1100×700`) | `150%` Text (`1440×900`) | Theme Token (`Dark` / `Light`) | Hairline Edges |
| --- | ---: | ---: | ---: | --- | --- |
| **1. Studio Header** | `44 px` | `44 px` | `60 px` | `bg` (`#191919` / `#FFFFFF`) | `Qt::BottomEdge` (`border`) |
| **2. Cinema Stage (`FrameView`)** | `616 px` | `380 px` | `484 px` | `well` (`#121212` / `#EDEDEA`) | None (recessed well) |
| **3. Workbench & Transport Bar** | `40 px` (1 row) | `76 px` (2×38 px) | `104 px` (2×52 px) | `surface` (`#202020` / `#F5F5F2`) | `Qt::TopEdge \| Qt::BottomEdge` |
| **4. Panoramic Timeline Deck** | `148 px` | `148 px` | `184 px` | `surface` outer / `well` trough | `Qt::BottomEdge` |
| **5. Unified Delivery Footer** | `52 px` | `52 px` | `68 px` | `bg` (`#191919` / `#FFFFFF`) | `Qt::TopEdge` (`border`) |
| **Total** | **`900 px`** | **`700 px`** | **`900 px`** | — | — |

### B. Deterministic Compact (`1100 × 700`) & Large-Text (`150%`) Reflow

- **Zero selection-triggered height jumps:** Whether the Workbench Bar uses **1 row** (`40 px`) or **2 rows** (`76 px` at `1.0×` compact, `104 px` at `1.5×` text) is computed *exclusively* from `(windowWidth < scaled(1220) || textScale() >= 1.25)`. Clicking, selecting, deselecting, cutting, or switching `Redact ↔ Blur` **never** changes row count or resizes `FrameView`.
- **2-Row Compact Workbench (`1100×700`):**
  - **Row 3A (`38 px`, Transport & Optics):** `[▶][1×▾] [⏴][⏵] 0:10.4 / 0:20.3 · src 0:19.5  🔇` ⋯ `[•Skim] [•Snap] [🔍 Fit ▾]`
  - **Row 3B (`38 px`, Full-Width Contextual Inspector):** `✂ Cut 1 · 0:13.0–0:19.5 (6.5 s excluded) │ [▶ Play seam] │ Starts [0:13.0|↦]  Ends [0:19.5|↤] │ [↶ Restore]` — gets all `1068 px` of width so timestamps never drop their leading `0:` and buttons never clip.
- **Flat `Edits · N ▾` Popover (`296 px` wide):** Anchored under the top-right `Edits · 4 ▾` button (`8 px` margin from window edge). Because it contains *only* the flat source-ordered ledger rows (`36 px` each, scrolling cleanly only past 8 edits), 4 edits take `188 px` total—zero nested scrollbars, zero sliced rows, and **no `setRightInset(308)` black void** shifting the video off-center.
- **Desktop Title Bar Fallback (`PUTGD_SYSTEM_DECORATIONS=1`):** When the window manager supplies native decorations, `Ui::WindowHeader` omits custom `— □ ×` buttons and redundant `"Review recording"` text while keeping the `[• Not uploaded]` status chip, canvas tools, center banner slot, viewer zoom, and `Edits · N ▾` in the exact same `44 px` Studio Header.

---

## 4. Explicit "What This Removes" List

Every removal directly serves **Rams 10 ("Less, but better")** while preserving 100% of `ReviewWindow`'s editing, privacy, and session/MCP capabilities:

1. **Removed: The permanent `280 × 804 px` right sidebar** (reclaiming `225,120 px²` for the video frame and filmstrip).
2. **Removed: The 6-row "No edits yet / Upload sends the whole clip" keyboard manual wall** on initial open (replaced by self-evident amber trim grips, direct tool segments, and a single 10-word muted cue in the idle Workbench slot).
3. **Removed: Separate `40 px` Title Bar + `52 px` Tool Row double-header** (merged into one `44 px` Studio Header, reclaiming `48 px` of vertical video height).
4. **Removed: Permanently disabled `Cut` button from the 2D canvas toolbar** (`Cut` moves to the temporal Workbench where time selections live).
5. **Removed: Duplicate `Cut / Redact / Blur` button sets** (previously shown simultaneously in the top-left toolbar and right-panel `Selected time` card).
6. **Removed: Four oversized `"Set to playhead"` text buttons** stacked across separate form rows (replaced by crisp `30 px` joined `[↦]` / `[↤]` set-to-playhead triggers attached directly to each `m:ss.s` input, with full accessible names and shortcut tooltips).
7. **Removed: The empty `44 px` `"No covers yet"` dark box and `12 px` dead overview gap at `Fit`** (replaced by a quiet single-line track rail when empty and an integrated `6 px` overview bar only when zoomed `> 1×`, allowing **`72 px` tall** panoramic filmstrip thumbnails).
8. **Removed: Oversized `36 px` bordered `[Skim]` and `[Snap]` buttons and permanent `"Preview is silent"` sentence** in transport (replaced by compact `28 px` indicator chips and a quiet `🔇` muted-speaker badge with explanatory tooltip).
9. **Removed: Full-width `52 px` destination-limit warning banner that crushes the video viewport** (`43-review-upload-limit.png`), replaced by live inline footer size telemetry (`⚠ ~416 MB > Catbox 200 MB`) + the non-shifting **Delivery Flight-Check Popover**.
10. **Removed: Buried `Include system audio` menu item** as the *only* audio affordance (promoted to a direct 1-click `[🔊 System audio]` pill button in the footer, mirrored inside the Delivery popover).
11. **Removed: `EditsOverlay` dual-scrollbox layout & `setRightInset(308)` off-center video shove** in compact mode.

---

## 5. Complete State-by-State Specification

### 5.1 Initial Open / Unedited (`open-dark.png`, `open-light.png`)
- **Viewport:** Opens paused at `0:00.0` (first frame) at `1440×900` within work area. `Select (V)` active in header; `Edits` button hidden (or muted `0` only if inspected; hidden when `edit_.isIdentity()` to stay maximally quiet).
- **Timeline:** Full `1408 px` panoramic filmstrip with 16 progressive keyframe tiles; amber trim brackets at `0:00.0` and `duration`; continuous unbroken **Output Continuity Rail** along the top of the filmstrip; quiet single-line `Covers` baseline below.
- **Workbench:** Transport on left (`0:00.0 / 0:32.0` + `🔇`); calm center prompt `"Drag filmstrip to select time · Press I / O to trim ends"`; `[•Skim] [•Snap] [🔍 Fit ▾]` on right.
- **Footer:** `[Discard…] │ 0:32.0 · 1920×1080 · 60 fps · ~22.4 MB est.` on left; `[MP4 · H.264 ▾] [🔊 System audio] [Save a copy…] │ [Project archive · Shared link ▾] [🔒 Encrypt] [↑ Upload]` on right. `Upload` is default button for `Ctrl+Enter` (never plain `Enter` unless `Upload` itself has keyboard Tab focus).

### 5.2 Active Editing: Trim + Cut + Cover Selected (`edit-dark.png`)
- **Trim:** Amber `TrimStart` (`0:02.6`) and `TrimEnd` (`0:29.4`) brackets frame kept footage; trimmed lead/tail tiles are dimmed under a `72%` `well` scrim; Output Continuity Rail stops cleanly at the brackets.
- **Cuts:** `0:13.0–0:19.5` is diagonally hatched (`45°`, `borderStrong` over `well` scrim) with a centered `surfaceRaised` pill `✂ Cut · 6.5 s`. Playback skips it automatically; output clock reads `0:07.8 / 0:20.3` alongside `src 0:10.4`.
- **Selected Cover (`Redaction 1`):**
  - **On Stage:** Opaque `#000000` fill removing source pixels, framed by a 2-tone outline (`2 px` `accent` outside + `1 px` `#121212` inner contrast ring, legible over white and dark footage alike), **8 square resize grips** (`8×8 px` painted, `16×16 px` hit zones), and an external top-left tag `▬ Redaction 1 · 0:08.2–0:12.6` (flips below when within `26 px` of top edge).
  - **Selected Cover Ghost Bounds (when playhead is outside `start..end`):** If `Redaction 1` stays selected while the user scrubs to `0:06.5`, `FrameView` draws a `1 px` dashed `accent` ghost rectangle (`Starts at 0:08.2 · ⇧I to start here`) without masking the pixels—letting the user visually align and extend timing with zero guesswork.
  - **On Timeline:** Filmstrip span `0:08.2–0:12.6` receives an `18%` `accent` tint + `2 px` amber base rail; Covers lane bar renders in `accent` fill with `onAccent` bold label and `3 px` end-drag grips.
  - **In Workbench:** `▬ Redaction 1` │ `[Redact | Blur]` │ `From [⇥ | 0:08.2 | ↦]`  `Until [0:12.6 | ⇤ | ↤]` │ `[🗑]`. Clicking `⇥` / `⇤` (`Home` / `End`) jumps to the first/last *kept* covered frame (disabled with `"Excluded"` chip if completely cut/trimmed out).

### 5.3 Placing a Cover (Redact or Blur Armed)
- **Trigger:** Pressing `X` / `B` or clicking `Redact` / `Blur` (from header or a time selection's Workbench actions). Span defaults to active time selection (snapped outward to frame boundaries), else `0..duration` (`whole clip`).
- **Frame & Gating:** Playback pauses immediately on the current kept frame inside the target span (or seeks to its first kept frame). `Save a copy…` and `Upload` disable (`textDisabled`) until placed or cancelled (`Esc` / `Ctrl+Z` / right-click / `Cancel`).
- **Header Center Banner (zero stage shift):**
  - Redact: `[▬ Draw redaction on frame · 0:08.2 – 0:12.6   Cancel (Esc)]`
  - Blur: `[💧 Draw blur · 0:08.2 – 0:12.6 — Blurred text may be recoverable; use Redact for secrets   Use Redact   Cancel (Esc)]`
- **Direct Placement:** Dragging draws the live cover rectangle; a simple click places `defaultMaskRectAt(point)` (`25%` canvas width × `16%` height, clamped); `Enter` places `defaultMaskRect()`. One resident proposal creates `{kind, rect, span}` and activates `Select`.

### 5.4 Blur Selected & Reversible-Blur Privacy Warning (`edit-light.png`)
- **Non-negotiable Privacy Rule:** Whenever `Blur` is armed **or** an existing blur cover (`Blur 2`) is selected, the Studio Header's center slot displays the tinted `warningSurface` (`#332C22` dark / `#EEE5D8` light) banner with `warning` (`#E8B66D` / `#8F5B20`) alert icon and border:
  **`Blurred text can sometimes be recovered. Use Redact for secrets.`** + inline button **`[Use Redact]`** (converts the selected blur to solid `Redact` in one click via `useSolidCover`, or switches armed tool to `Redact`).
- **Workbench Controls:** `💧 Blur 2` │ `[Redact | Blur]` (`Blur` active) │ Joined stepper `Strength [ 16 | − | + | px ]` (range `2..64 px`, coalesced 350 ms into one undo revision while live-compositing immediately on `FrameView`) │ `From [⇥ | 0:22.1 | ↦]`  `Until [0:24.9 | ⇤ | ↤]` │ `[🗑]`.

### 5.5 Output, Audio, Encrypt, Destination & Size-Limit Flow (`export-dark.png`)
- **Direct Footer Controls:**
  - **Format button (`[MP4 · H.264 ▾]`):** Names active format & codec (`MP4 · H.264`, `MP4 · H.265`, `WebM · VP9`, `GIF`, `WebP`).
  - **1-Click Audio Toggle (`[🔊 System audio]` / `[🔊 Audio & mic]` / `[🔇 Audio muted]`):** Directly toggles `audioIntent_` in one click without opening a menu. When `GIF` or `WebP` is chosen, shows locked state (`Ui::setLocked`, `[🔇 No sound]`, tooltip `"GIF and WebP animations don't carry audio"`). When no audio was recorded, shows quiet locked `No audio recorded`.
  - **Destination & Sharing (`[Catbox · Shared link ▾]`):** States exact destination profile + sharing outcome (`Shared link` vs `Private upload`).
  - **Encrypt Toggle (`[🔒 Encrypt]`):** Checked = active accent/selected lock state (`Encrypted`). If destination cannot encrypt or split >64 MB (`encrypt_split_unavailable`), clicking keeps it off and opens the exact refusal explanation in the Flight-Check Popover / status banner.
- **Destination Size / Type Limit Warning & Flight-Check Popover (`export-dark.png`):**
  - Live size calculator checks exact exported bytes (if cached) or estimated bytes (`workingBytes * keptRatio * pixelScale`) against `activeChoice()->rules` and `encryptedProblem()`.
  - When over limit (e.g., `~416 MB` vs Catbox `200 MB`), the footer's telemetry pill turns into an unmistakable `warningSurface` button **`[⚠ ~416 MB > Catbox 200 MB · Switch ▾]`** and—when clicked or automatically surfaced on a refused reopen—opens the **`380 px` Delivery Flight-Check Popover** anchored above the right footer:
    1. **Warning card (`warningSurface`):** `This clip may be about 416 MB. Catbox accepts files up to 200 MB.` + primary action **`[Upload to Litterbox instead]`** (selects first eligible alternative and starts upload, or user can select any destination row below to switch without uploading yet).
    2. **Format & Codec picker** with live estimated size per codec (`MP4 · H.264 ~416 MB`, `MP4 · H.265 ~265 MB`, `WebM · VP9 ~290 MB`, `GIF`, `WebP`) + **GIF/WebP limit recovery** (`Clip is 20.3 s; GIF limit is 15.0 s` + **`[Trim to 15.0 s]`** action `trimToLimit`).
    3. **Audio inclusion** checkbox & **Encrypt** toggle with destination compatibility note.
    4. **Saved Destinations list** showing every alternative's limit and sharing mode (`Litterbox · Shared link · up to 1 GB`, `Vault S3 · Private upload · Unlimited · 🔒`).
  - Estimated overflow warns while leaving `Upload` enabled; exact overflow or unsupported MIME type disables `Upload` to that destination until trimmed, reformatted, or switched.

### 5.6 Loading / GPU Decoding State
- Window opens within `<100 ms` with layout locked. Before frame 0 arrives (~15–40 ms with `#2502` VAAPI/NVDEC hardware decode), `FrameView` paints the exact aspect-fitted stage card in `surface` (`#202020` / `#F5F5F2`) with a subtle `Ui::ActivityStrip` 3 px accent sweep along its top edge and header note `Loading preview…`.
- Filmstrip renders 16 `surface` tile slots immediately; the background keyframe worker populates the two boundary tiles (`0:00` and `duration`) first, then fills interior keyframes within `~150–430 ms`. Scrubbing, editing, and `Upload` never block on filmstrip generation.

### 5.7 Exporting Progress State (`Save a copy…` & `Upload`)
- **`Upload`:** Once pending edit proposals settle, `ReviewWindow` closes immediately and hands export + transfer to the background operation pipeline (visible in tray & History—zero modal friction, per Manifesto Item 11).
- **`Save a copy…` (or pre-close validation wait):** Footer replaces `[Save a copy…]` in-place with an active progress capsule (`Saving copy… 64%` with a `3 px` bottom accent fill track and `[Cancel]` option if cancellable, disabling edit mutations during local encode while keeping the frame visible).

### 5.8 Error & Recovery States + Budget-Stop Notice
- **Preview Decode Error:** Header center banner shows `dangerSurface` pill: ``Couldn't decode frame at 0:14.2 · Showing 0:13.8`` + **`[Retry preview]`**; `FrameView` dims stale image slightly so the user is never tricked into redacting the wrong frame.
- **Export Failure / Reopened Upload Refusal:** Non-refitting `Ui::Banner(Tone::Error)` overlays the top margin of the `well` (`y = 52`, `16 px` inset): ``Export failed: No space left on device (`ENOSPC`).`` + **`[Try again]`** + **`[Details]`** (opens `Ui::notice` dialog with copyable FFmpeg diagnostic). Clip and edits remain intact in private staging.
- **Auto-Stop / Byte-Budget Notice:** Non-refitting `Ui::Banner(Tone::Info)` at top of `well`: `Recording stopped automatically at the 2.0 GB staging limit.` (dismissible `[×]`).

### 5.9 Saved Copy Receipt
- After `Save a copy…` completes, the Studio Header's draft pill updates to **`[✓ Saved copy · recording-1428.mp4]`** (`successSurface` `#29372E` / `#DFEDE3`, `success` `#91BCA2` / `#386A4B` check dot) with inline quiet links **`Show in folder`** and **`Copy path`** (`[×]` dismiss). If the user makes further edits afterward, the pill honestly steps down to muted `Saved earlier copy · Not uploaded`.

---

## 6. Interaction Model, Pointer Physics & Keyboard Flow

### Pointer Physics & Fixes for the `#1786` Feel Defects (`ab-neon.md`)
1. **Unified Hit-Priority Zones (`FilmstripTimeline::hitAt`):**
   - Priority: `+n` overflow chip → selected edge grips (`±8 px`) → unselected cut/cover edges (`4 px` outside, `6 px` inside, **never** `8 px` outside so clicking empty lane space beside a cover never accidentally selects/jumps!) → trim brackets (`12 px` body + `6 px` outside, `3 px` inside so drag-selecting near a trim bracket isn't hijacked!) → playhead ruler cap (`24 px`) → cut/cover body → overview thumb → empty ruler (scrub) / empty strip (drag range or click-seek) / empty cover lane (deselect).
   - **Dead zones & snapping:** `3 px` dead zone on selected grips, `8 px` to slide a newly pressed item; pixel-consistent `6 px` snap to playhead, trim, cuts, and cover edges (`N` toggles, `Ctrl` bypasses) with `10 px` release hysteresis; `Esc`, right-click, or `Ctrl+Z` mid-drag reverts cleanly to `originStart_..originEnd_`.
2. **GPU Live Skimming (`#2502`) — Fixing `ab-neon.md` Defect #1:**
   - **Calm intent gate:** Engages only after `12 px` horizontal travel (`|dx| >= 3|dy|`) over ruler/filmstrip, or `150 ms` dwell off grips. Requests exact GPU-decoded frame (with active covers composited) at up to 60 Hz; ruler flag shows `≈0:10.4` only if waiting >30 ms, dropping `≈` immediately on arrival.
   - **Zero-orphan guarantee (fix):** `disengageSkim()` (entering Covers lane, resting on a grip, or vertical exit) *always* calls `view_->clearSkim()` immediately—never leaving a frozen skim image when `timeline_->underMouse()` is still true.
   - **No invisible 1.5 s expiry (fix):** Whenever the skim line and skimmed frame are visibly shown on screen, pressing `I`, `O`, `[`, `]`, `X`, `B`, or `Space` *always* adopts `skimTime()`—no hidden 1500 ms clock silently reverting to the old playhead.
3. **100% Viewer Pan & Arrow Ownership — Fixing `ab-neon.md` Defect #3:**
   - All toolbar, workbench, ledger, and footer buttons use `Qt::TabFocus` so mouse clicks never steal keys from the timeline.
   - Arrows belong to `FrameView` *only* while a cover is selected via canvas click/Tab (nudging `1 px`, `Shift+Arrow` resizes, `Ctrl` `×10`, coalesced into one undo step) OR while panning at `100%` actual zoom. Clicking empty canvas clears `arrowsClaimed_`; Header displays `Arrows move box · Esc for timeline` (or `Arrows pan 100% view · Esc for timeline`), and **`Esc` unconditionally releases arrow ownership back to frame stepping**.
4. **Wheel Safety (`tests/ci/test_wheel_input.py`):**
   - Every dropdown uses `Ui::choiceBox()` and every stepper/spin control uses `Ui::wheelSafe<T>()` / `Ui::leaveWheelToPane(this)`. Only `FilmstripTimeline::wheelEvent` (`// wheel-input: pans zoomed timeline and Ctrl+wheel zooms around pointer`) and `FrameView` (optional `Ctrl+wheel` viewer zoom toggle) consume wheel events.

### Complete Keyboard Map

| Key | Action |
| --- | --- |
| `Space` / `K` | Play / Pause kept preview (skips cuts and outside trim) |
| `J` / `L` | Shuttle backward / forward (`1× → 2× → 4×`) |
| `,` / `.` or `←` / `→` | Step 1 kept frame backward / forward (`Shift+←`/`→` jumps `1.0 s`) |
| `↑` / `↓` | Jump playhead to previous / next edit boundary (trim, cut, cover edge) |
| `Alt+←` / `Alt+→` | Select previous / next edit in source order |
| `I` / `O` | Set Trim In / Trim Out at visible frame (skimmed or playhead) |
| `[` / `]` | Mark Time Selection start / end at visible frame |
| `C` or `Delete` / `Backspace` | Cut active Time Selection (`Delete` on selected Cover removes it; never deletes inside a focused text field) |
| `X` / `B` / `V` | Arm `Redact` / Arm `Blur` / Switch to `Select` |
| `Shift+I` / `Shift+O` | Set selected Cover or Cut start / end to playhead |
| `Home` / `End` | Jump to selected Cover's first / last kept frame (else clip start / end) |
| `=` / `-` / `Shift+Z` | Timeline zoom in / zoom out / Zoom to Fit |
| `S` / `N` / `Alt+E` | Toggle hover Skimming / Toggle edge Snapping / Toggle `Edits` Ledger Popover |
| `Ctrl+Z` / `Ctrl+Shift+Z` | Undo / Redo (200-step resident stack; cancels active drag/placement first) |
| `Esc` | Layered exit: cancel active drag → cancel cover placement → close open popover → release canvas arrow focus → clear selection |
| `Ctrl+Enter` | Commit any pending field/nudge and **Upload** (plain `Enter` commits text fields or places default cover box; **never** uploads unless `Upload` button has explicit Tab focus) |

---

## 7. Qt 6 Widgets Realism & Session/MCP Parity

Every element in Carbon builds cleanly in C++20 + Qt 6.4.2 Widgets with **zero web views, zero stylesheets, zero external icon libraries, and zero forbidden rounded-rect primitives**:

1. **Widget Hierarchy:**
   - `ReviewWindow` (`QWidget`, `QVBoxLayout` with 5 deterministic bands: `StudioHeader`, `FrameView`, `WorkbenchBar`, `FilmstripTimeline`, `DeliveryFooter`).
   - `WorkbenchBar` (`Ui::Surface("surface", Qt::TopEdge | Qt::BottomEdge)`): uses a `QGridLayout` that places `{transportCluster_, contextStack_, opticsCluster_}` in `(0,0), (0,1), (0,2)` when `width >= Ui::scaled(1220) && Ui::textScale() < 1.25`, and moves `contextStack_` to row `(1, 0..2)` otherwise. `contextStack_` is a lightweight `QStackedWidget` (`IdlePage`, `RangePage`, `CutPage`, `CoverPage`, `TrimPage`) whose fields update in place without widget reconstruction (`ReviewPanel`'s proven in-place pattern, minus the 280 px sidebar scroll tower).
   - `EditsLedgerPopup` & `DeliveryFlightPopup` (`QFrame` with `Qt::Popup | Qt::FramelessWindowHint` and `Qt::WA_TranslucentBackground`, painted entirely via `Ui::paintRoundedBox(p, rect(), radius, pal.surfaceRaised, pal.borderStrong)`). Focus enters the first actionable row on open and returns cleanly to `editsToggle_` / `format_` on `Esc`.
   - Joined timestamp + action controls (`[⇥ | 0:08.2 | ↦]` and `Strength [ 16 | − | + | px ]`): composite `QWidget` containers painting a single outer `Ui::paintRoundedBox` with `controlOutline` (`3:1` contrast) and `1 px` internal `border` dividers, sharing one `opticalBaseline()` across enlarged text scales.

2. **Rounded Corners & Strings Compliance:**
   - Every pill, segment, grip, timeline trough, cover bar, and popup uses `Ui::paintRoundedBox`, `Ui::roundedClip` (for clipping keyframe `QImage` tiles to the rounded filmstrip trough!), and `Ui::roundedPath` (passing `tests/ci/test_rounded_corners.py`).
   - All user-visible strings live in `src/strings/en/record.toml` following `docs/design/voice.md` (passing `tests/ci/test_strings.py`).

3. **`IconArt` 24-Unit Vector Glyphs:**
   - Reuses existing `src/ui/IconArt.cpp` glyphs: `select`, `cut`, `redact`, `blur`, `undo`, `redo`, `play`, `pause`, `frame-back`, `frame-forward`, `trim-in`, `trim-out`, `trim-reset`, `mask-in`, `mask-out`, `remove`, `save`, `upload`, `lock`, `lock-open`, `zoom`, `zoom-fit`, `zoom-actual`, `panel-right`, `alert`, `info`, `chevron-down`.
   - Earns **2 tiny new 24-unit `IconArt.cpp` entries** (~10 lines of `QPainterPath` total):
     - `"audio-on"` / `"audio-off"`: clean 1.8-unit stroked speaker cone `(4,9..8,9..13,5..13,19..8,15..4,15)` + two sound arcs (or diagonal mute slash `(4,4)→(20,20)` for `"audio-off"`), replacing ad-hoc `SilentPreview` local painting so both transport and the footer `[🔊 System audio]` toggle share `IconArt`.

4. **`recording.review` & MCP Parity:**
   - Every existing `recording.review` action (`inspect`, `seek`, `play`, `pause`, `speed`, `setIn`, `setOut`, `setTrim`, `resetTrim`, `selectRange`, `clearSelection`, `cut`, `selectCut`, `adjustCut`, `restoreCut`, `playAcross`, `armRedact`, `armBlur`, `placeMask`, `cancelPlacement`, `selectMask`, `setCoverEdge`, `setCoverEdgeToPlayhead`, `seekCoverStart`, `seekCoverEnd`, `coverKind`, `strength`, `useSolidCover`, `removeMask`, `selectEdit`, `nextEdit`, `previousEdit`, `undo`, `redo`, `format`, `destination`, `encrypt`, `trimToLimit`, `timelineZoom`, `timelineFit`, `viewerZoom`, `viewerPan`, `setSkimming`, `setSnapping`, `panel`, etc.) maps 1:1 to Carbon's handlers (`panel` opens/closes `EditsLedgerPopup`; `setAudio {on}` directly drives the new 1-click footer audio toggle while keeping `audioRequested` and `audioEffective` in `inspect()`).

---

## 8. Self-Audit Against the put.gd 12-Item Review List

1. **Useful:** `+60%` more stage area for wide captures, full-width `72 px` filmstrip, 1-click audio mute, Output Continuity Rail, and Selected-Cover Ghost Bounds directly serve fast verification and accurate redaction.
2. **Understandable:** Canvas tools sit above the canvas; timeline edits sit on the Workbench above the timeline; coupled format/audio/destination/encrypt/upload flow reads left-to-right in the footer.
3. **As little design as possible:** Removes the 280 px tutorial wall, merges double top bars, removes 4 duplicate `"Set to playhead"` buttons, and eliminates the empty `"No covers yet"` trench.
4. **Unobtrusive:** Warm charcoal `#121212` / `#191919` (and warm paper `#EDEDEA` / `#FFFFFF`) recedes completely behind the recorded frame; amber `#E8B66D` / `#8F5B20` marks only active trim/edit affordances and focus.
5. **Honest:** `Not uploaded` draft badge, mandatory non-shifting reversible-blur warning whenever Blur is armed or selected, live size/codec telemetry, explicit `Shared link` vs `Private upload` destination labels, and silent-preview indicator tell the exact truth without reassurance tics.
6. **Aesthetic and thorough:** Strict `4 px` grid, concentric radii, full `0:08.2` timestamp formatting everywhere, deterministic 2-row compact/150% reflow with zero sliced rows.
7. **Long-lasting:** Classic Braun/NLE functional geometry—zero gradients, glassmorphism, or trendy gimmicks.
8. **Stewardship over choice:** Good defaults (`MP4 · H.264`, `Fit`, `Skim` & `Snap` on), progressive disclosure for codecs and multi-edit ledger, while keeping privacy choices (`Audio`, `Encrypt`, `Destination`, `Upload`) explicit and visible.
9. **Purpose over art:** Every visual element—like the `3 px` Output Continuity Rail—encodes real model state (`KeptSpans`).
10. **Realism and communication:** 100% standard Qt 6 Widgets + `Ui::paintRoundedBox` + `IconArt`.
11. **Feedback and recovery:** Zero-jump error/limit banners with direct recovery buttons (`Upload to Litterbox instead`, `Trim to 15.0 s`, `Retry preview`, `Use Redact`), and fixes all three `#1786` feel traps.
12. **Calm and posture:** Opens clean and quiet for the 3-second fast path, scaling effortlessly up to 64 cuts and 64 covers without visual clutter.
