# Recording Review Window (`ReviewWindow`) — Round 1 Design Proposal
**Seat 2: Gemini 4 Hydrogen**

**Visual Mocks (rendered via `render_mock.py`):**
- [`open-dark.png`](/home/patrick/work/review-gemini-council/round1/hydrogen/open-dark.png) — Initial open, unedited (`1440×900`, Dark)
- [`edit-dark.png`](/home/patrick/work/review-gemini-council/round1/hydrogen/edit-dark.png) — Active multi-edit with `Redaction 1` selected & floating Cover HUD (`1440×900`, Dark)
- [`export-dark.png`](/home/patrick/work/review-gemini-council/round1/hydrogen/export-dark.png) — Export format, audio, encryption, destination limit warning & one-click switch (`1440×900`, Dark)
- [`open-light.png`](/home/patrick/work/review-gemini-council/round1/hydrogen/open-light.png) — Initial open, unedited (`1440×900`, Light)
- [`edit-light.png`](/home/patrick/work/review-gemini-council/round1/hydrogen/edit-light.png) — `Edits` drawer open with `Blur 2` selected & reversible-blur warning (`1440×900`, Light)
- [`compact-dark.png`](/home/patrick/work/review-gemini-council/round1/hydrogen/compact-dark.png) — Compact viewport with `Edits` drawer & `Cut` selected (`1100×700`, Dark)
- Source mock: [`mock.html`](/home/patrick/work/review-gemini-council/round1/hydrogen/mock.html)

---

## 1. Ruthless Diagnosis: Why the Current `origin/nightly` UI Looks "Claude-Designed"

Inspecting the current `origin/nightly` renders (`30-review.png` through `43-review-upload-limit.png` and `light/30-31`) against Dieter Rams' principles and put.gd's Design Manifesto exposes five structural failures that betray an additive, template-assembled layout rather than a disciplined desktop studio:

1. **The 6-Band Stack + Permanent 280 px Sidebar Starves the Video:**
   In `30-review.png` (`1440×900`), the window stacks a `40 px` title row, `52 px` tool row, `42 px` transport bar, `168 px` timeline, and `56 px` footer (`358 px` of horizontal chrome = **40% of vertical height**), while simultaneously carving off a permanent **`280 px` right sidebar** (`~20%` of width). At initial open, the actual 16:9 recording inside the dark `#121212` well shrinks to ~`950×535 px` (**only 39% of window pixels!**). Over **60%** of the screen is empty charcoal slabs, borders, and dead margins.
2. **The "Empty Onboarding Billboard" & Dead-Void Sidebar:**
   In `30-review.png` (Dark & Light), the permanent `280×804 px` sidebar renders a generic tutorial card (`"No edits yet / Upload sends the whole clip."` + 6 keyboard rows) for an action (`Upload`) the user already understands. Once edits exist (`31-review-edit.png`), the sidebar turns into two stacked sub-panes with **~190 px of empty `#191919` void** at the bottom, truncated timestamps (`2.6–29.4` dropping the `"0:"` prefix that `0:08.2` directly below still uses), and an awkward borderless `Cover` / `Redact | Blur` tab pair. In `31a-review-placing.png`, the sidebar duplicates `Cut / Redact / Blur` buttons that are *already* sitting in the top tool bar.
3. **Viewport Jumps on Operational State (`43-review-upload-limit.png`):**
   When a destination size warning appears (`43-review-upload-limit.png`), a full-width `48 px` yellow banner injects itself above the footer and **physically crushes the video stage from `Fit · 90%` down to `Fit · 79%`**. Users lose sight of frame detail simply because a destination cap was exceeded.
4. **Disconnected Control Causality & Broken Visual Hierarchy:**
   - **Visual Noise Inversion:** In `30-review.png`, `Skim` and `Snap` are heavy bordered `#2A2A2A` rectangles with strong `#7C7C78` outlines—making two secondary timeline helpers **louder than Play, Cut, Redact, or Blur**.
   - **Fragmented Output Flow:** Format/codec/audio sit in an opaque bottom-left menu (`MP4 · with system audio ⌄`), `Discard…` floats as bare unstyled text, `Destination` sits bottom-right as a secret read-only dropdown that morphs into a `QComboBox` only on limit errors, and `Encrypt` squeezes beside `Upload`.
   - **700 px Eye Ping-Pong:** Selecting a redaction on the top-left of the video (`31-review-edit.png`) forces the user to look `700+ px` away to the far-right sidebar to switch `Redact | Blur`, tweak blur strength, or jump to `Shows from` / `Until`.
   - **Filmstrip Obstruction & Empty Track Waste:** When 0 covers exist (`30-review.png`), a `38 px` empty rounded container sits at the bottom reading `"No covers yet"`. When a cut exists (`31-review-edit.png`), an opaque pill (`"Cut · 6.5 s"`) blocks the center of the thumbnails, while selecting `Redaction 1` paints a muddy amber wash over the filmstrip *plus* a lane bar *plus* a sidebar highlight.
5. **Compact Viewport Collapse (`32-review-compact.png` at `1100×700`):**
   Folding the `280 px` sidebar into a `300 px` floating `EditsOverlay` shrinks the video frame to `Fit · 57%` (`~616×346 px`, left-aligned beside a giant black empty void under the popup) while **clipping both the `Edits` list** (scrollbar after 1.5 rows) **and the bottom of the `Cut` details** (`Ends` sliced in half!).

---

## 2. Architectural Thesis: The Stage-First Precision Workbench

With `#2502`'s GPU-accelerated decode (4K60 ~60 fps scrubbing, ~150 ms end-frame filmstrip arrival), put.gd's Review Window should feel like a **surgical optical finishing bench**—not a 6-band form layout.

**Three core architectural shifts:**
1. **Kill the permanent 280 px sidebar & merge Title + Tool bars into one `48 px` Studio Header.**
   The stage claims the full window width by default (`1440 px`), expanding the fitted video area by **+46% on open** and keeping every edit button, undo/redo, zoom toggle, and privacy state in one horizontal sightline.
2. **Place Contextual Controls Directly on What You Touch (Zero Ping-Pong, Zero Jump).**
   - Selecting a **Cover** on the video frame raises an anchored, crisp **`Cover HUD Bar`** immediately adjacent to the box (`Redaction 1 | Redact / Blur | Strength | 0:08.2 → – 0:12.6 → | 🗑`).
   - Selecting a **Time Range** on the filmstrip raises an inline **`Range Action Pill`** (`0:08.2–0:12.6 · 4.4 s | Cut · Redact · Blur`) right above the selection.
   - Selecting a **Cut** raises an inline **`Cut Pill`** (`Cut · 6.5 s | ▶ Play across | ↺ Restore`) cleanly over the cut seam.
   - An on-demand **`Edits` Drawer** (`288 px` at `1440×900`, `268 px` at `1100×700`) toggles open via `Edits · N` or **`E`** whenever the user wants the full chronological list, precision `m:ss.s` numeric inputs, `Set to playhead`, or `+N` overflow covers—and because `1100×700` stage height already limits the 16:9 frame width to `768 px`, opening the `268 px` drawer at `1100×700` leaves **`832 px`** of stage width (**zero video shrinkage**!).
3. **Unify Output & Delivery into Two Cohesive Bottom Capsules with Non-Shrinking Anchored Popovers.**
   - Left-of-center **Output Capsule** (`MP4 · H.264 · System audio · ~64 MB ⌄`) opens a single **Export Format & Audio Popover** (`MP4 / WebM / GIF / WebP`, `H.264 / H.265`, audio toggle, animation limits, live size estimate).
   - Right-side **Delivery Unit** (`[🔒 Encrypt] [Destination · Sharing ▾]`) + **`Upload`** opens an anchored **Delivery & Limit Popover** right above Upload—so size/type limit warnings, destination comparisons, encryption split notices, and one-click **`Upload to <Alt> instead`** never crush or resize the video viewport.

### Exact Pixel & Grid Layout

#### Default Window (`1440 × 900`, 1.0× text scale)
| Region | Height | Width | Notes |
| --- | --- | --- | --- |
| **1. Studio Header** | `48 px` | `1440 px` | Brand mark + `"Review recording"` + `"Not uploaded"` pill · `\|` · `Select (V)`, `Cut (C)`, `Redact (X)`, `Blur (B)` · `\|` · `Undo`, `Redo` · Reserved Quiet Center Slot · `[Fit · 60% \| 100%]` · `[Edits · N]` · Window controls |
| **2. Cinema Stage** | `676 px` (unedited) / `634 px` (2 cover lanes) | `1440 px` (drawer closed) / `1152 px` (drawer open) | `#121212` well (`14 px` vertical / `16 px` horizontal pad). 16:9 clip fits at **`1148 × 646 px`** unedited (`+46%` pixel area vs current `950×535`) or **`1078 × 606 px`** with cover lanes. |
| **2b. Edits Drawer (optional)** | `634 px` | `288 px` | Closed on open; docked cleanly on right edge of workbench (`border-left: 1px solid border`). |
| **3. Horizon Timeline Deck** | `124 px` (unedited) / `166 px` (2 cover lanes) / `+14 px` (zoomed) | `1440 px` | **Transport (`38 px`)**: `▶`, `1× ▾`, `<\| \|>`, `0:07.8 / 0:20.3 output · source 0:10.4`, `Silent preview` pill, quiet `Skim` & `Snap` toggles, `[− Fit +]` zoom cluster.<br>**Ruler (`24 px`)**: labels in top `13 px`, playhead cap at `y=14 px` (never overlaps `0:00`!).<br>**Filmstrip (`54 px`)**: 12 crisp `~116×54 px` tiles (`1 px` seams).<br>**Adaptive Cover Lanes**: `0 px` when empty (replaces `"No covers yet"` box with `18 px` subtle key whisper on unedited open); `27 px` for 1 lane; `51 px` for 2 lanes (`21 px` each + `+N` chip).<br>**Overview Track (`14 px`)**: allocated *only* when `timelineZoom > 1×`. |
| **4. Output & Delivery Footer** | `52 px` | `1440 px` | `Discard…` · Output Capsule (`MP4 · H.264 · System audio · ~64 MB ⌄`) · `Save a copy…` · Delivery Unit (`[🔒] [Destination · Sharing ▾]`) · `Upload` (`primary`). |

#### Compact Window (`1100 × 700`, 1.0× text scale)
- **Header (`48 px`):** `"Review recording"` title label yields to the OS/window switcher while retaining the `put.gd` mark + `"Not uploaded"` pill (`Select` stays icon-only `32×32`, `Cut`, `Redact`, `Blur` keep full labels!), leaving `> 360 px` center space.
- **Stage (`446 px` height):** With `268 px` Edits Drawer open, stage is `832 × 446 px` → 16:9 frame fits at **`758 × 426 px`** (**+51% more pixels** than old `32-review-compact.png`'s `616×346 px`, with zero resize when toggling the drawer!).
- **Edits Drawer (`268 × 446 px`):** Compact `28 px` edit rows fit **4 full edits (`112 px`) with zero scrollbar**, leaving `~280 px` for the pinned inspector—every button (`Restore`, `▶ Play across`, `Starts`, `Ends`, `Set to playhead`) fits cleanly with zero clipping (`compact-dark.png`).
- **Horizon Deck (`154 px` with 2 lanes, `118 px` unedited):** `34 px` transport (`Silent preview` badge & codec micro-label collapse cleanly into tooltips), `24 px` ruler, `48 px` filmstrip, `43 px` 2 cover lanes.

#### Enlarged Text (`150%` Text Scaling / `PUTGD_TEXT_SCALE=1.5`)
- All row heights derive from `QFontMetrics::height()`: header scales `48 → 62 px`, transport `38 → 48 px`, footer `52 → 64 px`, ruler `24 → 32 px`, cover lane `21 → 28 px`.
- The `Edits` drawer widens proportionally (`288 × 1.35 ≈ 388 px`) and wraps its `inspector` scroll area cleanly inside while keeping `Edits` list rows readable without truncating `"0:"` from `0:08.2–0:12.6`.
- If the header's quiet center slot drops below `380 scaled px` at `150%` text or compact widths, any active placement prompt or blur warning promotes smoothly into a **top-center translucent pill anchored inside the well margin** (overlaying the dark/light `#121212`/`#EDEDEA` gutter without moving or shrinking the video frame).

---

## 3. What This Removes

Every element below from `origin/nightly` is **explicitly eliminated** (Rams 10 — *"As little design as possible"*):

1. **Separate `40 px` Title Row (`reviewTitle`):** Merged into the unified `48 px` Studio Header (using the desktop frame for full window title when `PUTGD_SYSTEM_DECORATIONS=1`).
2. **Permanent `280 px` Right Sidebar on Open & Empty-State Tutorial Card:** Removed `"No edits yet / Upload sends the whole clip."` and the 6-row static hotkey billboard (`225,120 px²` reclaimed for the video!). Replaced by a single `18 px` quiet whisper bar under the unedited filmstrip (`Drag filmstrip to select · I O trim · C cut · X redact · B blur`) that vanishes automatically on the first edit.
3. **Permanent `38 px` `"No covers yet"` Rounded Box:** Cover lanes collapse to `0 px` when 0 covers exist and appear seamlessly (`1` or `2` lanes) when needed.
4. **Full-Width `48 px` Upload Limit Warning Banner (`uploadWarningStrip_`):** No longer crushes the video frame (`90% → 79%`). Limit warnings live inside the anchored bottom-right Delivery Popover + warning highlight on the Delivery Unit.
5. **Heavy Bordered `Skim` & `Snap` Toggle Bricks:** Replaced with calm `26 px` quiet chips (`selected` fill + `6 px` accent status dot when active).
6. **Opaque `"Cut · 6.5 s"` Center-Tile Pill:** Replaced by a subtle diagonal hatch + thin top-seam `✂ 6.5 s` tab so the cut footage underneath remains recognizable.
7. **Opaque `Fit · 90% ▾` Binary Dropdown:** Replaced by a 1-click segmented switch `[ Fit · 60% | 100% ]`.
8. **Duplicate `Cut / Redact / Blur` Buttons & Truncated `2.6–29.4` Timestamps:** Removed redundant sidebar action buttons in range-selection mode; fixed row padding so full `0:02.6–0:29.4` timestamps always match the inspector (`0:08.2`, `0:12.6`) consistently.
9. **Empty `12 px` Zoom Overview Gutter at `1×` Fit:** Overview scrollbar allocates height (`14 px`) *only* when zoomed past `Fit`.
10. **Cryptic `clip · rec` & Noisy `🔇 Preview is silent` Essay:** Replaced `clip · rec` with plain English `output · source` (and `source · cut` when parked on excluded footage), and condensed silence into a calm `Silent preview` pill (collapsing to icon+tooltip at compact widths).

---

## 4. Complete State Coverage

### 4.1 Initial Open / Unedited (`open-dark.png`, `open-light.png`)
- Opens paused at `0:00.0`, `Select (V)` active, `Cut / Undo / Redo` disabled cleanly (`0.55` opacity), `Upload` (`Ctrl+Enter`) as the primary button, `Edits` drawer closed.
- Privacy pill truthfully reads `Not uploaded`.
- Filmstrip displays 12 progressive keyframe tiles (`Trim` calipers parked at `0:00` and `0:32.0`); no empty cover container.

### 4.2 Active Editing — Trim + Cut + Cover Selected (`edit-dark.png`, `edit-light.png`)
- **Trim (`0:02.6–0:29.4`):** Amber caliper brackets mark kept bounds; outer regions dim smoothly (`72%` well scrim).
- **Cut (`0:13.0–0:19.5`):** Kept visible in place with translucent diagonal hatch and `✂ 6.5 s` top-seam tag.
- **Cover (`Redaction 1`, `0:08.2–0:12.6`):** Opaque black rectangle with **dual-contrast selection outline** (`1 px` dark outer + `1.5 px` `accent` inner + 8 `7×7 px` corner/edge handles) so edges stay sharp over both pale IDE panes and dark terminals (`visual-language.md` §Recording).
- **Floating Cover HUD Bar** (when Drawer closed): Anchored just below/above the selected cover box (flipping automatically to avoid frame edges or covering the box): `Redaction 1 | [Redact | Blur] | 0:08.2 → – 0:12.6 → | 🗑`.
- **On-Demand `Edits` Drawer** (when opened via `E` or `Edits · 4`): Shows all edits chronologically with full `m:ss.s` spans + pinned Inspector below (`Shows from →`, `Until →`, `Set to playhead`, `Redact | Blur`, `Strength`).

### 4.3 Time Selection & Cut Selection Inline Pills
- **Range Selected (filmstrip drag or `[` `]`):** Dashed/solid `2 px` `accent` perimeter around the selected filmstrip span + **Range Action Pill** floating directly above the ruler (`0:08.2–0:12.6 · 4.4 s | ✂ Cut · ▬ Redact · 💧 Blur · ✕`).
- **Cut Selected (click cut on filmstrip or in Drawer):** Cut borders switch to `accent` with draggable side edge grips + **Cut Action Pill** floating cleanly above the cut (`Cut · 6.5 s | ▶ Play across | ↺ Restore`). If the `Edits` drawer is open (`compact-dark.png`), `Restore`, `▶ Play across`, `Starts`, and `Ends` appear pinned below the edit list without duplicating a redundant inline row verb.

### 4.4 Placing a Cover (`X` / `B`)
- Pressing `X` (`Redact`) or `B` (`Blur`) arms placement for the active time selection (or `"whole recording"` when no range is selected).
- The **Header Quiet Center Slot** displays: `Draw redaction · 0:08.2 – 0:12.6  [Cancel Esc]` (or `"Draw blur (text can be recovered) · …"` for Blur, with `"Loading frame…"` if waiting `>100 ms`).
- Viewer cursor becomes a precision crosshair; `Save a copy…` and `Upload` disable cleanly with explanatory tooltips until placed or cancelled (`Esc` or `Ctrl+Z`).
- Dragging draws a live dual-contrast preview box; clicking (`< 8×8 px`) drops a sensible `20% × 8%` default box centered on the cursor; pressing `Enter` while placing drops a centered `50% × 50%` box.

### 4.5 Blur Selected & Mandatory Reversible-Blur Warning (`edit-light.png`)
- **Non-negotiable privacy contract:** Whenever Blur is armed (`B`) or a Blur cover is selected (`Blur 2`), the UI **must visibly state** that blurred text can sometimes be recovered and recommend `Redact` for private information.
- **No duplicate warnings:**
  - When the `Edits` drawer is **closed**, the warning displays in the **Header Center Slot** (`warningSurface` pill: `⚠ Blur may be reversible. Use Redact for secrets. [Switch to Redact]`).
  - When the `Edits` drawer is **open** (`edit-light.png`), the warning lives prominently at the top of the `Blur 2` Inspector (`Blurred text can sometimes be recovered. Use Redact for private information.` + `[Switch to Redact]`), keeping the Header Center serene.
- Blur preview renders true Gaussian/box blur over live pixels with an adjustable `Strength` stepper (`2–64 px`, coalesced at `350 ms` with live visual preview).

### 4.6 Export, Format, Audio, Encrypt, Destination & Limit Warning (`export-dark.png`)
- **Output Capsule Popover (bottom-left):**
  - **Format:** `MP4` | `WebM` | `GIF` | `WebP`
  - **Codec:** `H.264 (Broad playback)` | `H.265 (Smaller file size)` — selecting H.265 shows a calm note recommending H.264 for broadest link playback.
  - **Audio:** `[✓] Include system audio` (or `microphone` / `system audio and microphone` per recorded tracks; disabled with `"GIF/WebP has no sound"` for animations).
  - **Animation limits:** For GIF/WebP over `animationMaxUs` or `animationMaxEdge`, displays kept length vs limit with one-click **`Trim to 60s`** (or **`Use MP4 (H.264)`**) right inside the popover and an amber dot on the Output Capsule.
  - **Size readout:** Live kept-footage estimate (`~416 MB`) or exact byte size once locally exported.
- **Delivery & Limit Popover (bottom-right, above Upload):**
  - Triggered automatically as an anchored warning callout (without resizing the stage!) whenever the active destination cannot accept the clip's size, file type, or encrypted `.html + .bin` split format (`>64 MB`), and openable anytime via the **Delivery Unit** (`[🔒] [Destination · Sharing ▾]`).
  - Shows exact problem (`Over Catbox limit: Estimated ~416 MB exceeds Catbox's 200 MB limit`), compares every saved destination (`Catbox · Over limit` vs `Litterbox · Recommended · Up to 1 GB` vs `Project archive · Fits`), shows **Encrypt** status & split-file support (`Uploads as a private page + split data file`), offers **`Try H.265`** and one-click **`Upload to Litterbox instead`**.
  - `Upload` disables truthfully (`opacity: 0.45`, explanatory tooltip) when blocked by an exact size or unsupported file type; estimates warn without falsely blocking before export. Clicking disabled `Encrypt` when unsupported explains why in an anchored info notice right above the Delivery Unit (`showEncryptReason()`).

### 4.7 Operational, Loading, Exporting, Error & Saved States
- **Initial Loading / GPU Decoding:**
  - Window opens immediately (`< 50 ms`, zero splash block). Stage shows a calm centered skeleton card in `surface` (`#202020`) with a subtle `Ui::ActivityStrip` (`"Opening video frame…"`); end filmstrip tiles land within `~150 ms`, populating inward with zero flash, and first frame replaces the skeleton cleanly.
- **Exporting Progress (`Save a copy…` or `Upload` waiting):**
  - **`Upload`:** Flushes any pending nudge/field (`uploadWaiting`), waits for revision ack, then closes the window immediately while background encoding/upload continues in the tray (reopening cleanly with `reopen()` if the export or destination check fails).
  - **`Save a copy…`:** Keeps review open; footer disables editing controls cleanly while the **Output Capsule** becomes a crisp deterministic progress pill (`Saving copy… 64%`) with a `Cancel` stop action; stage stays visible.
- **Saved Copy Feedback (`setSavedCopy`):**
  - After local save succeeds, a calm `successSurface` toast pill docks cleanly at the bottom-left above the Output Capsule (or in the Header Center): `✓ Saved clip-edited.mp4 (42.6 MB) · [Show in folder] [Copy path] [✕]`. Editing after saving turns it to `"Earlier copy saved…"`.
- **Preview Decode Error / Export Failure / Budget-Stop Notice:**
  - **Preview decode failure:** Shows the last good frame dimmed slightly (`stale()`) with an `error` notice in the Header Center (`Couldn't decode frame at 0:14.2 · [Retry preview]`).
  - **Export failure / Reopen:** Anchors an `errorSurface` card above the Delivery Unit naming the exact failure cause, code, and action (`[Try again]`, `[Details]`, `[Dismiss]`)—never clipping recovery instructions.
  - **Budget-stop notice (`setNotice`):** Recording stopped automatically by disk/size limit renders as an anchored `info` strip floating inside the top-center well margin (`"Recording stopped automatically at the 200 MB limit."` + `[✕]`), never squeezing the video frame.

---

## 5. Interaction Model, Pointer Physics & Keyboard Shortcuts

### Pointer Physics & GPU Skimming (`#2502`)
1. **Intent-Gated GPU Skimming (`S`):**
   - Hovering over the ruler/filmstrip requires deliberate intent (`12 px` horizontal travel at `3×` vertical delta, or `150 ms` dwell off grips) so crossing from stage to footer never flickers the viewer.
   - Once engaged, a crisp `1 px` `accent` hairline + ruler flag (`≈0:14.2`, dropping `"≈"` the instant `#2502` GPU decode returns the exact frame) previews the frame with active covers composited.
   - **Stale-skim fix:** One atomic `SkimState` owner clears `FrameView::skim_` immediately on any leave, grip dwell, edit commit, or `setFrame`, and eliminates the invisible 1.5 s silent expiry.
2. **Direct Manipulation & Unified Hit Priority:**
   - **Stage handles:** All 8 `7×7 px` visual handles (`16×16 px` corner targets, `6 px` side bands) resize around the opposite edge with flip-over, `4 px` dead zone, directional cursors, live composited cover preview (pending old rect stays softly outlined while uncovered base decodes), and `Esc` / right-click / `Ctrl+Z` revert.
   - **Timeline hits:** Priority `(1) nearest edge grip (trim / cut / cover / selection)` → `(2) playhead cap` → `(3) cut/cover body` → `(4) overview thumb` → `(5) empty ruler / strip / lane`. Edge drags use relative pointer delta (`4 px` dead zone), pixel-consistent snapping (`6 px` reach with `3 px` hysteresis, `N` toggle or `Ctrl` bypass), jitter-free tabular readouts, and quadratic autoscroll when zoomed.
3. **Wheel Safety & Focus Discipline:**
   - Closed dropdowns/steppers inside the `Edits` drawer and `Output`/`Delivery` popovers strictly use `Ui::choiceBox()` and `Ui::wheelSafe<T>()` (`Ui::leaveWheelToPane`), so scrolling never alters blur strength, format, or destination.
   - `FilmstripTimeline` owns `wheelEvent` (`wheel-input:` annotated): plain/Shift wheel scrolls horizontally when zoomed; `Ctrl+wheel` / trackpad pinch zooms smoothly around the pointer time (`Fit, 2×, 3×, 4×, 6×, 8×, 12×, 16×, 24×, 32×`).
   - Buttons and `Edits` rows use `Qt::TabFocus` so clicking them never steals `Space` or `[` / `]` from playback/selection.
   - **No 100% Arrow Trap:** When `FrameView` holds arrow focus (`arrowsClaimed`), the Header Center displays `Arrows move box · Esc for frames` (or `Arrows pan · Esc for frames` at 100%); clicking empty canvas or pressing `Esc` cleanly releases arrow focus back to the timeline.

### Complete Keyboard Map
| Key(s) | Action |
| --- | --- |
| `Space` | Play / pause silent preview (promotes live skim frame if showing) |
| `L` / `K` / `J` | Shuttle: `L` plays / steps speed up (`1× → 2× → 4×`); `K` pauses & resets `1×`; `J` steps speed down / pauses / steps `-1 s` |
| `,` / `.` and `←` / `→` | Step `1` frame back / forward (when timeline owns arrows; `Shift+←/→` steps `1 s`) |
| `↑` / `↓` | Jump to previous / next edit point (trim, kept cut seam, cover edge) |
| `Alt+←` / `Alt+→` | Select previous / next entry in `Edits` |
| `Home` / `End` | Selected cover's first / last kept frame, else clip's first / last kept frame |
| `I` / `O` | Set Trim start / end at playhead (`Shift+I` / `Shift+O` set selected cover's start / end) |
| `[` / `]` | Mark Time Selection start / end at playhead |
| `V` / `C` / `X` / `B` | Select · Cut selection · Arm Redact · Arm Blur |
| `E` | Toggle `Edits` drawer open / closed |
| `Delete` / `Backspace` | Cut time selection, else remove selected cover (never restores cuts—use `Restore` or `Ctrl+Z`) |
| `S` / `N` | Toggle Skimming / Snapping |
| `=` (`+`) / `-` / `Shift+Z` | Timeline Zoom In / Out / Fit |
| `Ctrl+Z` / `Ctrl+Shift+Z` (`Ctrl+Y`) | Undo / Redo (200-step resident history; cancels active drag/placement first) |
| `Esc` | Cancel drag → cancel placement → release viewer arrows → close popover/drawer → clear selection |
| `Enter` | Press focused button/row, commit focused field, or place centered box while placing (never uploads unless `Upload` has focus) |
| `Ctrl+Enter` | Upload immediately (commits pending field/nudge, waits for revision ack; blocked while placing/dragging) |

---

## 6. Qt 6 Widgets Realism & `recording.review` Parity

Every surface in this redesign compiles cleanly in **C++20 + Qt 6 Widgets (`>= 6.4.2`)** with **zero web views and zero external icon packs**:

1. **Custom Painted Surfaces & `Ui::paintRoundedBox`:**
   - **Studio Header, Horizon Deck & Footer:** Built from `Ui::Surface` containers and `Ui::toolButton` / `Ui::choiceBox` / `Ui::wheelSafe<QSpinBox>`. Every rounded pill, button, segmented track, HUD card, and popover border paints via `Ui::paintRoundedBox` and `Ui::roundedPath` (`src/ui/RoundedBox.h`), obeying `tests/ci/test_rounded_corners.py` and `test_wheel_input.py`.
   - **Anchored Popovers & Floating HUDs (`CoverHudOverlay`, `RangeActionPill`, `OutputPopover`, `DeliveryPopover`):** Implemented as child `QFrame` overlays inside `ReviewWindow` / `FrameView` (positioned via `QWidget::move()` on `resizeEvent`, cover rect updates, or timeline selection changes—zero OS popup-grab bugs on Wayland, full `Esc` handling, full `QAccessible` child exposure!).
   - **`FilmstripTimeline` (`QPainter`):** Draws the two-tier ruler (`y=0..13` labels, `y=14..24` playhead cap), `54 px` tile strip with `1 px` seams, trim dim scrims + caliper brackets, diagonal-hatched cuts with `Ui::paintRoundedBox` top-seam chips, adaptive `0–2` cover lanes, and conditional `14 px` overview track using strictly `Theme::current()` tokens.
2. **IconArt 24-Unit Duotone Glyphs (`src/ui/IconArt.cpp`):**
   - Reuses existing glyphs verbatim: `select`, `cut`, `redact`, `blur`, `undo`, `redo`, `play`, `pause`, `frame-back`, `frame-forward`, `trim-in`, `trim-out`, `remove`, `save`, `upload`, `lock`, `lock-open`, `zoom`, `zoom-fit`, `zoom-actual`, `panel-right`, `alert`, `info`, `chevron-down`, `video`.
   - Adds just **1 minimal vector glyph** to `IconArt.cpp`: `volume-off` (speaker silhouette + diagonal slash, 1.8 stroke width on 24-unit grid) for the calm `Silent preview` pill.
3. **String Catalog (`src/strings/en/record.toml`):**
   - Every visible label, warning (`"Blur may be reversible. Use Redact for private information."`, `"Over %{dest} limit: Estimated %{size} exceeds %{limit}."`), and button text lives in `src/strings/en/record.toml`, passing `tests/ci/test_strings.py`.
4. **1:1 `recording.review` & MCP Control Parity:**
   - Every UI handler continues routing through `ReviewWindow::drive(params)`:
     - Header tools → `cut`, `armRedact`, `armBlur`, `undo`, `redo`, `viewerZoom`
     - `Edits` toggle (`E`) → `panel {open}` (now supported at *all* window sizes, not only `<1180×720`!)
     - Floating `Cover HUD` & `Range/Cut` pills → `coverKind`, `strength`, `seekCoverStart`, `seekCoverEnd`, `removeMask`, `playAcross`, `restoreCut`
     - `Output Popover` → `format`, `trimToLimit` (plus existing `includeAudio` toggle)
     - `Delivery Popover` → `destination`, `encrypt`, `retryExport`, `upload` (and `recording.upload` via MCP/CLI).
   - `inspect` continues returning `video`, `viewer`, `timeline`, `edits`, `panel`, `upload`, and `statusFacts` with exact coordinates of the stage, cover handles, and drawer state.

---

## 7. Design Manifesto Self-Audit (12-Item Review Bar)

- **1. Useful:** Eliminates the 280 px onboarding billboard and dead whitespace; gives +46% more screen area to inspecting real desktop footage.
- **2. Understandable:** Every edit mode (`Trim` calipers, `Cut` hatch, `Redact` opaque vs `Blur` soft hatch, `Output` vs `Delivery`) explains itself visually and places contextual actions right on the active selection.
- **3. As little design as possible:** Cuts 6 stacked bands + 280 px permanent sidebar down to 3 calm strata; collapses cover lanes and overview scrollbar to 0 px when unused.
- **4. Unobtrusive:** Neutral `#121212` / `#EDEDEA` stage frames user footage first; `Skim`/`Snap` lose loud raised borders; reversible warnings and limit alerts never crush the video.
- **5. Honest:** `Not uploaded` privacy status stays explicit; `Blur` visibly states it may be reversible with one-click `Switch to Redact`; estimates say `~416 MB` (not fake exactness) and distinguish warnings from exact refusals.
- **6. Aesthetic & Thorough:** Built strictly from `Theme.cpp` tokens, IBM Plex Sans/Mono tabular digits, 4 px grid, and unified `m:ss.s` timestamps across ruler, HUD, timeline, and drawer in Dark, Light, and Compact `1100×700`.
- **7. Long-lasting:** Calm matte charcoal/paper geometry with restrained amber editing affordances—zero trendy gradients or glassmorphism gimmicks.
- **8. Stewardship over choice:** Sensible defaults (`Fit`, `MP4 H.264`, `Skim`, `Snap`); rare format/codec/destination details tuck neatly behind one-click capsules until needed or triggered by a limit.
- **9. Purpose over art:** Every floating HUD, popover, and adaptive lane serves immediate spatial causality (`Cover HUD` next to box, `Delivery Popover` above `Upload`).
- **10. Realism & Communication:** Pure `QPainter` + `QFrame` + `putgd::Ui` widgets (`<= Qt 6.4.2`), zero external dependencies, full `recording.review` parity.
- **11. Feedback & Recovery:** Deterministic `Save a copy…` progress, instant `Show in folder`/`Copy path`, non-destructive in-place cuts with `Play across`/`Restore`, atomic `Esc`/`Ctrl+Z` gesture cancellation, and actionable limit/error guidance.
- **12. Calm & Posture:** Holds sovereign single-purpose studio stillness—quiet center header at rest, zero jumping viewports, and explicit `Ctrl+Enter` / `Upload` gate before anything leaves the machine.
