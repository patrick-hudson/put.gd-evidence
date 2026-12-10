# Recording Review Window (`ReviewWindow`) — Seat 4 (Argon) Redesign Proposal

> **Council:** Gemini 4 Design Council — Round 1 Independent Proposal  
> **Target:** `src/record/ReviewWindow.{h,cpp}`, `src/record/ReviewPanel.{h,cpp}`, `src/record/FilmstripTimeline.{h,cpp}`  
> **Hardware Context:** GPU decode with automatic software fallback (#2502), enabling ~60 fps 4K60 scrubbing/playback and ~150 ms end-tile filmstrip generation.

---

## 1. Ruthless Diagnosis: Why Current `origin/nightly` (`#1613` / `#1786`) Looks "Claude-Designed"

Inspecting the live `origin/nightly` renders (`current-renders/dark/{30-review,31-review-edit,31a-review-placing,31b-review-blur-selected,32-review-compact,43-review-upload-limit}.png` and `light/{30-review,31-review-edit}.png`) alongside `ReviewWindow.{h,cpp}`, `ReviewPanel.{h,cpp}`, and `FilmstripTimeline.{h,cpp}` exposes **six structural failures** characteristic of safe, formulaic "box-and-sidebar" layout assembly:

### 1.1 Bento-Grid Chrome Bloat vs. Empty Horizontal Space
At `1440×900`, the current window stacks **6 permanent horizontal bands** (`40 px` title + `52 px` tool row + `42 px` transport + `168 px` timeline + `56 px` footer = `358 px` vertical chrome) plus a **permanent `280 px` right sidebar** (`ReviewPanel`, `ReviewPanel.cpp:510`). When a destination size warning appears (`43-review-upload-limit.png`), a **7th horizontal band** (`uploadWarningStrip_`, `ReviewWindow.cpp:1387`, ~`44 px`) pushes into the vertical stack, expanding vertical chrome to `402 px` (`44.7%` of the window height) and shrinking the video viewport from `Fit · 90%` down to `Fit · 79%`.

- **Video Stage Starvation:** At `1440×900`, the video well is confined to `1160 × 542 px` (`48.5%` of the `1,296,000 px²` window), and drops to `44.6%` when the upload warning appears.
- **Over 3,100 Linear Pixels of Wasted Horizontal Void:** Across `30-review.png`, the Title bar leaves `~1,110 px` completely blank, the Tool row leaves `~970 px` blank, the Transport bar leaves `~450 px` blank, and the Footer leaves `~580 px` blank. Stacking empty horizontal strips while clamping a full-height `280 px` column on the right produces cramped forms alongside vast dead voids.

### 1.2 The `225,120 px²` "Claude Tutorial Wall" (`30-review.png`)
On initial open (`30-review.png`), `ReviewPanel` fills its entire `280 × 804 px` column (`225,120 px²`, `17.4%` of the screen) with a 6-row keyboard cheat sheet (`[I][O]`, `drag`, `[ [ ] [ ] ]`, `[C][Del]`, `[X][B]`, `[Ctrl+Z]`) separated by five horizontal hairlines. This directly violates **Rams 10 ("As little design as possible")**, **Rams 5 ("Unobtrusive")**, and **Review Item 3**, treating the primary workspace of a private review tool like an onboarding brochure.

### 1.3 Quadruple-Redundant Edit State & Inconsistent Timestamp Truncation (`31-review-edit.png`)
When `Redaction 1` is selected in `31-review-edit.png`, the same edit is represented **four separate times**:
1. The amber-framed box on the video stage.
2. The `Redaction 1` bar + amber span tint on the timeline.
3. The selected row inside the sidebar's `Edits` list.
4. The dedicated `Redaction 1` form directly below it in the same sidebar.

Worse, because the sidebar is only `280 px` wide and `EditRow` reserves `28 px` on the right for its trailing trash/verb button (`ReviewPanel.cpp:268`), `ReviewPanel::updateSpanForm()` (`ReviewPanel.cpp:497-506`) is forced to strip `"0:"` from every timestamp in the `Edits` list (`8.2–12.6`, `13.0–19.5`), visually contradicting `0:08.2` and `0:12.6` printed **120 px below** in the exact same column (`31-review-edit.png`).

### 1.4 Layout Shift & Compact-Mode Collapse (`31a`, `31b`, `32-review-compact.png`)
- **Compact Mode Collapse (`32-review-compact.png`):** Below `1180×720` (`ReviewWindow.h:306`), hiding the sidebar triggers an `EditsOverlay` (`300 px` wide) anchored over the right third of the viewer. That crushes the video stage into a `Fit · 57%` left-aligned corner while the overlay itself clips `Blur 2` and `Ends` behind an inner scrollbar (`ReviewPanel::fitRows()`, `ReviewPanel.cpp:1035-1047`) and duplicates the `Restore` action (once inside the selected `Cut` row or beside `Play across`).
- **Disparate Alert Surfaces:** Placing a cover (`31a`) or selecting a blur (`31b`) shoves text into the middle of the tool row while upload limits (`43`) inject a full-width strip above the footer that visibly jumps and resizes the video picture.

### 1.5 Wasted Timeline Real Estate & Buried Output Controls
- `FilmstripTimeline` allocates `168 px` of height (`FilmstripTimeline.h:146`), including a `~44 px` empty `"No covers yet"` rounded trough on initial open (`30-review.png`) and an empty `12 px` overview track gap at `Fit` (`ab-neon.md`).
- The transport bar wastes horizontal budget on two oversized `36 px` bordered toggles (`Skim`, `Snap`) and uses a two-click `Fit ▾` dropdown instead of a direct toggle/ladder (`ab-neon.md`).
- **Audio inclusion is hidden** inside the `MP4 · with system audio ▾` menu (`ReviewWindow.h:595`) instead of being a direct, scannable output control.

### 1.6 Remaining Feel Defects from `#1786` (`ab-neon.md`)
1. **Stale Skim Frame & Silent 1.5 s Expiry:** Disengaging skim inside `FilmstripTimeline` (moving vertically into the Covers track or resting on a grip) leaves the skimmed frame stuck in `FrameView::skim_` (`ab-neon.md` §4.1), while holding still over a skimmed frame silently expires after `1.5 s`, causing `I`/`O`/`[`/`]`/`Space` to act on an unseen playhead frame.
2. **Overlay Height Miscalculation:** `EditsOverlay` calls `fitRows()` before layout reattachment, leaving `rowsArea_` taller than the remaining overlay budget.
3. **100% Zoom Arrow-Key Trap:** Clicking empty canvas after a cover click leaves `arrowsClaimed_ == true` (`ReviewWindow.cpp:440, 683-684`), hijacking arrow keys for panning with no status cue and a dead `Esc` key (`ab-neon.md` §4.3).

---

## 2. Architectural Thesis: "Full-Bleed Stage + Horizontal Contextual Inspector + Integrated Timeline Workbench"

To earn a 10 across Rams' principles and the Pragmatic Design Manifesto, we **abolish the permanent 280 px right sidebar** and **lock the video stage height across every editing, warning, and export state**.

Instead of stacking narrow vertical forms beside a shrunken preview, we harness the `1440 px` horizontal span (`1100 px` compact) into a **5-band single-axis studio layout**:

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ 1. TOP HEADER & EDIT TRAIL (38 px)                                                                   │
│    Review recording · Not uploaded  |  [Trim 0:02.6–0:29.4] [Redaction 1 0:08.2–0:12.6 🗑] ...  | 1280×720 · 60fps  — □ × │
├──────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 2. TOOL & CONTEXTUAL INSPECTOR RIBBON (46 px)                                                        │
│    [Select V][Cut C][Redact X][Blur B] | [↶][↷]  |  Redact|Blur · From [0:08.2][Set] · Until [0:12.6][Set]  | [Fit · 81% ▾] │
├──────────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                      │
│ 3. FULL-BLEED LOCKED-GEOMETRY VIDEO STAGE                                                            │
│    (612 px tall at 1440×900 · 414 px tall at 1100×700)                                               │
│    Never moves or resizes for warnings, placement prompts, blur advisories, or compact overlays.     │
│    Selected cover carries a compact floating frame pill (First ⇤ / Last ⇥) anchored outside box.    │
│                                                                                                      │
├──────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 4. TRANSPORT, DUAL-CLOCK & PRECISION STRIP (38 px)                                                   │
│    [▶][1× ▾] [|⏮][⏭|] [⇤][⇥]  |  0:07.8 / 0:20.3 clip · rec 0:10.4  🔇 Preview is silent  | [Skim S][Snap N] [− Fit + ▾] │
├──────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 5. INTEGRATED FILMSTRIP & SMART-LANE TIMELINE (114 px)                                               │
│    Ruler (22 px) · 13-Tile Filmstrip + Trim/Cuts/Selection (54 px) · Smart Cover Lanes / Overview (34 px) │
├──────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 6. OUTPUT, PRIVACY & DELIVERY BAR (52 px)                                                            │
│    [MP4 · H.264 ▾] [🔊 System audio ✓] Est. ~14.8 MB | (Inline warning / saved receipt / progress) | Discard… [Save a copy…] [🔒] [Project archive · Shared link ▾] [↑ Upload] │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

*(Note: Bands 4 and 5 form one cohesive lower timeline workbench separated by a subtle 1 px hairline, so visually the screen reads as **Top Strip → Full-Bleed Stage → Bottom Timeline + Delivery Workbench** — three clean structural zones instead of seven fractured bento boxes.)*

### Key Architectural Breakthroughs
1. **+39% Video Stage Area at `1440×900` (`+67%` in Compact `1100×700`):**
   Total chrome height drops from `358 px` (`402 px` with upload warning) to **`288 px` locked**, and width grows from `1160 px` to **`1440 px`**. A `1280×720` recording scales to **`1036 × 583 px` (`Fit · 81%`)** inside a `1440 × 612 px` well (`67.8%` of total window area!). A `1024×576` or `960×560` capture renders at **full `100%` native sharpness** without downscaling.
2. **In-Place Horizontal Contextual Inspector (Zero Mode Jump, Zero Vertical Shift):**
   All edit details (`Trim`, `Selected time`, `Cut`, `Redact`, `Blur`, `Blur warning`, `Placing`, `Frame decode error`) live inside the **`46 px` center slot of Band 2** — the exact horizontal space that sat `970 px` empty in `30-review.png`. Switching from `Select` to `Placing` to `Cover` to `Cut` updates only that inline slot on a fixed baseline. Nothing above or below it ever shifts by 1 pixel.
3. **Source-Ordered Edit Trail in the Top Header (`38 px`):**
   Every edit appears in source order as a crisp single-line chip with **full `m:ss.s–m:ss.s` timestamps** (never dropping `"0:"`). Selecting a chip selects the edit on the timeline and frame; hovering a chip highlights its timeline bar and canvas mask (`hover-linking`); a reserved trailing verb icon (`×` Remove / `↩` Restore / `↺` Reset) fades in on selection, focus, or 150 ms hover without shifting chip width. When >5 edits exist (up to 64 cuts + 64 covers), an `[All edits (N) ▾]` dropdown list opens cleanly without altering the stage.
4. **Smart-Lane Timeline (`114 px` Constant Height):**
   - Replaces the dead `44 px` `"No covers yet"` box with an ultra-clean **Output Map & Smart Cover Track** (`30 px` + `4 px` gap).
   - When 0 covers exist, a slim `6 px` kept-span output ribbon maps kept vs. trimmed/cut footage alongside muted `"No covers yet — X to redact, B to blur"`.
   - When covers exist, non-overlapping covers expand to a generous **`24 px` full-height lane**; only when two covers overlap in time does the track split cleanly into two `13 px` lanes (`2 px` gap) + `[+n]` overflow chip at the right end.
   - When timeline zoom > `1×`, an `8 px` interactive overview scrubber occupies the bottom slot seamlessly without adding height to the widget.
5. **Explicit Audio Toggle & Non-Shifting Inline Delivery Bar (`52 px`):**
   - Audio inclusion (`[🔊 System audio]`, `[🎙 Microphone]`, or `[🔊 System + Mic]`) sits directly beside `[MP4 · H.264 ▾]` as a 1-click toggle pill — visible at a glance, never hidden in a menu, and clearly disabled (`No audio in GIF`) when animated formats are chosen.
   - Destination size/type warnings (`⚠ ~416 MB exceeds Catbox 200 MB limit` + `[Upload to Litterbox instead]`), saved-copy receipts (`✓ Saved copy · [Show in folder] [Copy path]`), and encoding progress (`Ui::ActivityStrip`) render **inline inside the center slot of Band 6** (or as a quiet `32 px` slim pill anchored inside the top-left corner of the stage well for standing budget-stop notices), **never adding a 7th horizontal band that shrinks the video frame**.

---

## 3. Exact Pixel & Grid Budget (`1440×900`, `1100×700`, and `150%` Text Scale)

### 3.1 Vertical & Horizontal Geometry Table

| Band / Region | `1440×900` (Default, 1.0× text) | `1100×700` (Compact, 1.0× text) | `1440×900` at `150%` Text Scale | Behavior / Lock Rule |
|---|---|---|---|---|
| **1. Top Header & Edit Trail** | `1440 × 38 px` | `1100 × 38 px` | `1440 × 48 px` | `QFontMetrics` + `Ui::scaled(10)` vertical padding; edit trail overflows cleanly into `[Edits (N) ▾]` button when chips exceed available center width |
| **2. Tool & Contextual Inspector** | `1440 × 46 px` | `1100 × 44 px` | `1440 × 58 px` | Fixed height per scale tier; at `<1180 px` width or `150%` text, tools compact to tight labels (`Cut`, `Redact`, `Blur`) and inspector spills secondary controls (`Starts`/`Ends` fine-tune) into `[More ▾]` popover while keeping primary verbs (`Restore`, `Play across`, `Redact|Blur`, `Set ⇧I/⇧O`) inline |
| **3. Video Stage (`FrameView`)** | **`1440 × 612 px`** (`68.0%` height, `100%` width) | **`1100 × 414 px`** (`59.1%` height, `100%` width) | `1440 × 548 px` | **Zero layout shift.** Never displaced by banners, blur warnings, destination warnings, or compact overlays |
| **4. Transport & Precision Strip** | `1440 × 38 px` | `1100 × 38 px` | `1440 × 46 px` | Play, Speed (`0.5×`–`4×`, fixed width for `0.5×`), Frame back/forward, Edit-point prev/next, Dual clock, Silent note, `Skim` (`S`), `Snap` (`N`), `− / Fit / + ▾` zoom |
| **5. Filmstrip & Smart-Lane Timeline** | `1440 × 114 px` (`20` ruler + `56` strip + `4` gap + `30` lanes + `4` pad) | `1100 × 114 px` | `1440 × 136 px` | `20`→`26 px` ruler, `56`→`64 px` strip, `30`→`40 px` smart lanes; overview scrubber uses bottom `8 px` inside lane zone at zoom > `1×` |
| **6. Output & Delivery Bar** | `1440 × 52 px` | `1100 × 52 px` | `1440 × 64 px` | Format+Codec dropdown, Audio pill, Est. size, inline warning/receipt slot, `Discard…`, `Save a copy…`, `Encrypt`, Destination dropdown, `Upload` |
| **Total Chrome Height** | **`288 px` (32.0%)** | **`286 px` (40.9%)** | **`352 px` (39.1%)** | Compare to `origin/nightly`: `358 px`–`402 px` + `280 px` sidebar |
| **Uncovered Stage Area** | **`881,280 px²` (`68.0%`)** | **`455,400 px²` (`59.1%`)** | **`789,120 px²` (`60.9%`)** | Compare to `origin/nightly`: `628,720 px²` (`48.5%`) / `266,760 px²` (`34.6%` w/ compact overlay) |

### 3.2 `1440×900` Band 2 Horizontal Budget (Worst-Case `Blur 2` Selected)
- Left Tool Cluster (`Select`, `Cut`, `Redact`, `Blur`, `|`, `Undo`, `Redo`): `36 + 64 + 80 + 68 + 9 + 30 + 30 + gaps = 336 px`.
- Right Viewer Zoom (`[Fit · 81% ▾]`): `104 px`.
- Center Contextual Inspector (`1440 - 32 padding - 336 - 104 = 968 px`):
  - `[Redact | Blur]` segmented: `108 px`
  - `Strength [− 16 + px]`: `116 px`
  - `From [0:22.1] [Set ⇧I]`: `156 px`
  - `Until [0:24.9] [Set ⇧O]`: `156 px`
  - `⚠ Reversible — use Redact` pill: `192 px`
  - `[🗑]`: `30 px`
  - Gaps (`8 px × 6`): `48 px`
  - **Total = `806 px` inside `968 px` (`162 px` comfortable breathing room!)**

### 3.3 `1100×700` Compact Mode & `150%` Text Scaling Adaptation
- **Never hides the editor behind an overlay that covers the video!**
- **At `1100×700` (`compact`):**
  - Top Header: Edit Trail shows up to 3 chips + `[Edits (4) ▾]` button; clip spec (`1280×720 · 60fps`) moves into the tooltip of the title/info button so chips keep full `m:ss.s` timestamps.
  - Band 2 Tools: At `<1180 px` compact widths (or when a full-sentence Blur advisory shares Band 2), `Select`, `Cut`, `Redact`, and `Blur` compact cleanly to 30 px icon buttons (with full accessible names and `V`/`C`/`X`/`B` tooltips), keeping the entire contextual inspector unobstructed on one row.
  - Band 2 Inspector: For `Cut` (`Restore`, `Play across`, `Starts [0:13.0] [Set]`, `Ends [0:19.5] [Set]`), all controls fit cleanly on one row (`~610 px` inside `770 px`). For `Blur`, the mandatory reversible-blur advisory (`Blurred text can sometimes be recovered. Use Redact for secrets.`) displays at full readability while `From`/`Until` compact to `[0:22.1–0:24.9 ▾]` timing popover if width < `1140 px`, ensuring the **mandatory warning never truncates**.
  - Band 4 Transport: `"Preview is silent"` shortens to `[🔇 Silent]` (`80 px` saved) while keeping full accessible text and tooltip.
  - Band 6 Footer: Destination button shows concise `"Project archive · Shared"` or `"Catbox · Shared"` and `Upload to Litterbox instead` fits inline next to `"~416 MB > 200 MB Catbox limit"`.
- **At `150%` Text Scaling (`PUTGD_TEXT_SCALE=1.5`):**
  - All band heights derive from `QFontMetrics` + `Ui::scaled()` (`352 px` chrome total, leaving `548 px` stage at `1440×900`).
  - When a cover is selected at `150%` text, `Strength` + `Redact|Blur` + `⚠ Reversible` remain inline, while `From`/`Until` collapse into a single `[0:22.1 – 0:24.9 · Edit timing ▾]` button opening an aligned `Ui::paintRoundedBox` popover anchored cleanly beneath Band 2 without pushing the stage.

---

## 4. What This Removes

| Removed Element (in `origin/nightly`) | Why It Was Removed | Where Its Capability Lives Now |
|---|---|---|
| **Permanent `280 px` right sidebar (`ReviewPanel`)** | Stole `19.4%` of window width (`225,120 px²`) and forced duplicate vertical forms and clipped timestamps. | Band 1 **Edit Trail** + Band 2 **Horizontal Contextual Inspector** + Canvas floating cover edge badge. |
| **Compact `300 px` `EditsOverlay` drawer** | Covered the video stage in `1100×700`, caused double scrollbars (`fitRows()` bug), and duplicated `Restore`. | No longer needed: all controls remain single-row inline at `1100×700` (with lightweight `[Edits (N) ▾]` dropdown only when >3–5 edits overflow). |
| **The 6-row "No edits yet" tutorial card (`30-review.png`)** | Visual clutter teaching hotkeys statically across `280×804 px` of prime screen space. | Single quiet header phrase (`No edits yet — Upload sends the full 0:32.0 clip`) + single-line Band 2 gesture hint + `?` Shortcuts sheet (`Ui::showHelp`). |
| **7th horizontal `uploadWarningStrip_` band (`43-review-upload-limit.png`)** | Pushed footer up and shrank video stage from `90%` to `79%` whenever a clip exceeded a host limit. | Inline warning pill + 1-click `[Upload to <alt> instead]` inside Band 6's center slot; stage height never moves. |
| **Abbreviated `8.2–12.6` timestamps in `Edits` list** | Dropping `"0:"` in `updateSpanForm()` broke visual consistency with `0:08.2` directly underneath. | Every edit chip and field always renders full `m:ss.s` tabular mono timestamps. |
| **44 px empty `"No covers yet"` trough + `12 px` dead overview gap at Fit** | Wasted `56 px` of vertical timeline space when idle or unzoomed. | Integrated `30 px` Smart-Lane Covers + Output Map (`24 px` single lane, splitting to `2×13 px` only on overlap; `8 px` overview track only when zoomed). |
| **Oversized `36 px` bordered `Skim`/`Snap` buttons & 2-click `Fit ▾` zoom menu** | Visual noise in transport and extra click to inspect timeline zoom. | Calm `26 px` flat toggle pills (`Skim S`, `Snap N`) and a split `[−] [Fit] [+] ▾` zoom cluster. |
| **Hidden audio toggle inside Format menu** | Users could not see or toggle system/mic audio without opening the `MP4 · with system audio ▾` dropdown. | Direct `[🔊 System audio ✓]` toggle pill beside `[MP4 · H.264 ▾]` in Band 6. |

---

## 5. Complete State-by-State Specification

### State 1: Initial Open / Unedited (`open-dark.png`, `open-light.png`)
- **Window:** Opens paused on frame `0` (`0:00.0 / 0:32.0`), Upload as default action (`Ctrl+Enter`), nothing uploaded.
- **Band 1:** `Review recording` · `Not uploaded` | `No edits yet — Upload sends the full 0:32.0 clip` | `1280×720 · 60 fps`.
- **Band 2:** `[↖ Select]` active · `[✂ Cut]` disabled (no time selection) · `[▬ Redact]` · `[💧 Blur]` · `[↶]` `[↷]` disabled | subtle hint: `Drag filmstrip to select · I / O trim · X Redact · B Blur` | `[Fit · 81% ▾]`.
- **Stage:** Full-bleed crisp frame centered in well with subtle 1 px `border` frame ring. Zero banners over pixels.
- **Band 4:** `[▶]` `[1× ▾]` `[|⏮]` `[⏭|]` `[⇤]` `[⇥]` · `0:00.0 / 0:32.0 clip time` · `🔇 Preview is silent` · `[Skim S]` `[Snap N]` `[−] [🔍 Fit] [+] ▾`.
- **Band 5:** Ruler `0:00`–`0:32`, 13 sharp 16:9 keyframe tiles (`100×56 px` each) framed by amber Trim brackets (`[`, `]`), white/opposing-outline playhead at `0:00`, slim `6 px` kept-span output ribbon (`100%` kept) + muted `No covers yet`.
- **Band 6:** `[MP4 · H.264 ▾]` `[🔊 System audio ✓]` `Est. ~14.8 MB` | *(empty center slot)* | `Discard…` `[Save a copy…]` `[🔒]` `[Project archive · Shared link ▾]` `[↑ Upload]`.

### State 2: Active Editing (`edit-dark.png`, `edit-light.png`)
- Shown with Trim (`0:02.6–0:29.4`), `Redaction 1` (`0:08.2–0:12.6`, **selected**), `Cut` (`0:13.0–0:19.5`), and `Blur 2` (`0:22.1–0:24.9`).
- **Band 1 Edit Trail:** Four source-ordered chips with full timestamps: `[Trim 0:02.6–0:29.4]` · **`[Redaction 1 0:08.2–0:12.6 🗑]`** (selected chip highlighted with `selected` fill + `2 px` accent indicator + visible Remove button) · `[Cut 0:13.0–0:19.5]` · `[Blur 2 0:22.1–0:24.9]`.
- **Band 2 Contextual Inspector (Cover — Redact):**
  `Redaction 1` · `Covered pixels removed from export` · `[Redact | Blur]` (Redact active) · `From` `[⇤]` `[0:08.2]` `[Set ⇧I]` · `Until` `[0:12.6]` `[⇥]` `[Set ⇧O]` · `[🗑 Remove]`.
- **Stage:** `Redaction 1` drawn on video with **solid black opaque fill** + crisp `2 px` amber bounding ring + **8 visible `8 px` handles** (2 px border contrast against both dark and pale frames) + a compact **floating cover tag** anchored cleanly **above** the bounding box (`Redaction 1 · 0:08.2–0:12.6` — flips below if box touches top edge) so users never lose context while working eyes-on-canvas.
- **Band 4:** `0:07.8 / 0:20.3 clip · rec 0:10.4` (amber `rec 0:10.4` clarifies source vs. kept output time).
- **Band 5:** Dimmed outside trim (`0:00–0:02.6` and `0:29.4–0:32.0`); `Cut · 6.5 s` hatched diagonal block in place (`0:13.0–0:19.5`); `Redaction 1` span projected onto filmstrip with `18%` accent tint + `3 px` amber underline; Smart-Lane Cover Track renders both `Redaction 1` (amber selected with side handles) and `Blur 2` (neutral) on a single crisp `24 px` lane because their spans are disjoint!

### State 3: Placing a Cover (`armRedact` / `armBlur`)
- Triggered by clicking `[▬ Redact X]` or `[💧 Blur B]` (or pressing `X` / `B`).
- **Band 2:** `[▬ Redact]` (or `[💧 Blur]`) holds checked highlight; center inspector switches **in place** to:
  - Redact: `[▬ Draw redaction on frame · 0:08.2–0:12.6]` (or `· whole recording`) · `Click for default box or Enter to center` · `[Cancel Esc]`.
  - Blur: `[💧 Draw blur · 0:08.2–0:12.6]` · `⚠ Blurred text can sometimes be recovered. Use Redact for secrets.` · `[Use Redact]` · `[Cancel Esc]`.
- **Stage:** Crosshair cursor; dragging draws a live preview rect (`>= 2×2` source px) or clicking `< 8×8` view px places the `20% × 8%` default box; `Save a copy…` and `Upload` stay disabled until placement completes or cancels.

### State 4: Blur Selected (with Mandatory Reversible-Blur Warning)
- Selecting `Blur 2` (`0:22.1–0:24.9`) switches Band 2 inspector **in place** to:
  `[Redact | Blur]` (`Blur` active) · `Strength [− 16 + px]` (`2–64 px`, coalesced 350 ms, live canvas preview) · `From` `[⇤]` `[0:22.1]` `[Set ⇧I]` · `Until` `[0:24.9]` `[⇥]` `[Set ⇧O]` · **`⚠ Blurred text can sometimes be recovered. Use Redact for secrets.`** (`warningSurface` / `warning` pill with 1-click `[Switch to Redact]`).
- **Canvas:** Shows live Gaussian blur inside the 8-handle amber selection box; if the selected cover lies entirely inside trimmed/cut footage, `⇤`/`⇥` seek buttons disable and Band 2 notes `Excluded from output`.

### State 5: Output, Export, Format, Audio, Encrypt, Destination & Limit Warning (`export-dark.png`)
- Demonstrates the complete delivery workflow **without shrinking or shifting the stage**:
  - **Format & Codec (`[MP4 · H.264 ▾]`):** Opens clean menu with `MP4 (H.264 — fastest)`, `MP4 (H.265 — smaller file)`, `WebM (VP9)`, `GIF (max 15s / 800px)`, `Animated WebP (max 30s / 1080px)`. Selecting GIF/WebP over limits triggers an inline Band 6 warning (`⚠ Clip exceeds 15 s GIF limit · [Trim to 15.0 s]`) and disables the Audio pill (`No sound in GIF`).
  - **Audio Pill (`[🔊 System audio ✓]`):** Directly toggles `audioIntent_` on/off; updates label truthfully (`System audio`, `Microphone`, `System + Mic`, or `Audio muted` when off).
  - **Encrypt Toggle (`[🔒]`):** Checked amber/accent ring when active (`Encrypt upload`); if destination cannot serve split `.html + .bin` files over 64 MB, clicking `[🔒]` surfaces `"Encrypted, this clip needs a data file beside its page, which Backup's links can't serve."` in the inline center slot without an ugly modal.
  - **Destination Limit Warning (`export-dark.png`):** When active destination (`Catbox · Shared link`, 200 MB cap) is smaller than the clip (`~416 MB`), Band 6's **center status slot** renders an unmistakable `warningSurface` pill (`⚠ This clip may be about 416 MB. Catbox accepts files up to 200 MB.` + **`[Upload to Litterbox instead]`** button) and the Destination selector converts into the eligible-destinations switcher (`Catbox · Shared link` / `Litterbox · Shared link` / `Project archive · Shared link`).
    - For an **estimated** video size: warning shows, `Upload` remains enabled (resident checks exact bytes on export).
    - For an **exact** size (from a saved copy or reopened refused export) or unsupported file type: `Upload` disables with exact tooltip explanation (`Catbox accepts files up to 200 MB`) while `[Upload to Litterbox instead]` or `[Trim / smaller format]` remains 1 click away.

### State 6: Initial Loading / Decoding
- Window opens immediately (<16 ms); before frame `0` decodes, the Stage displays a centered subtle `Ui::ActivityStrip`-styled frame placeholder (`1280×720` aspect outline + `"Opening recording…"` with sweeping 3 px amber track), while Filmstrip tiles start as quiet `surface` placeholders and pop in progressively (end frames first in ~150 ms, remaining 11 tiles by ~430 ms per `#1613` worker metrics). Scrubbing and UI controls stay responsive immediately.

### State 7: Exporting Progress (Save a Copy or Upload)
- **Save a copy…:** Keeps window open; Band 6 center slot displays a clean `Ui::ActivityStrip` progress bar (`"Saving copy… 64% · encoding kept spans"` + `[Cancel]`), disables edit mutations (`Select`/`Cut`/`Redact`/`Blur`/`Save`/`Upload`) while keeping preview inspectable, then transitions smoothly into State 9.
- **Upload:** Once resident accepts the latest revision, window closes immediately and background operation continues in tray/History (or if reopened on refusal, brings back State 8 or State 5 with exact size).

### State 8: Error & Recovery (Preview Decode Error, Export Failure, Budget-Stop Notice)
- **Preview Decode Error:** Shown inline in Band 2 center slot (`⚠ Couldn't decode frame at 0:14.2: keyframe packet corrupt` + `[Retry preview]` + `[Details]`). If an earlier valid frame exists, `FrameView` retains it softly dimmed with a subtle `Stale frame` tag in the corner rather than flashing black.
- **Export Failure / Refused Reopen:** Shown inline in Band 6 center slot (`dangerSurface` / `danger` token: `⚠ Export failed: couldn't write output stream` + `[Try again]` + `[Details]`), keeping every edit intact and private.
- **Budget-Stop Notice:** Shown as a sleek `30 px` dismissible `warningSurface` pill floating cleanly at top-left inside the `well` margin (`⚠ Recording stopped automatically: 2 GB disk budget reached` + `[Dismiss ×]`), never refitting the video picture.

### State 9: Saved Copy Feedback
- After `Save a copy…` succeeds, Band 6 center slot shows a calm `successSurface` / `success` pill: `✓ Saved clip-2026-12-09.mp4 (14.2 MB)` + `[Show in folder]` + `[Copy path]` + `[×]`. Window stays open so the user can immediately click `Upload` with zero friction (and `Upload` knows the exact exported byte size for limit checks!).

### State 10: Compact `1100×700` Layout (`compact-dark.png`)
- **Zero modal/overlay drawer over the video stage.**
- Band 1 shows up to 3 chips + `[Edits (4) ▾]` button; Band 2 compacts `[Select]`, `[Cut]`, `[Redact]`, `[Blur]`, `[↶]`, `[↷]` to 30 px icon buttons and displays the full inline Cut inspector (`Cut · 6.5 s left out · [↩ Restore] [▶ Play across] · Starts [0:13.0] [Set] · Ends [0:19.5] [Set]`) + `[Fit · 54% ▾]`.
- Stage holds `1100 × 414 px` unobstructed!

---

## 6. Interaction Model, Pointer Physics & Keyboard Shortcuts

### 6.1 Pointer Hit Priority, Dead Zones & Snapping
`FilmstripTimeline` and `FrameView` preserve every battle-tested `#1786` pointer guarantee:
- **Timeline Hit Priority:** (1) Nearest edge grip within zone (`TrimStart`/`TrimEnd` `13+8 px`, `SelectionStart`/`SelectionEnd` `6 px`, selected `Cut`/`Cover` edges `8+8 px`, unselected `Cut`/`Cover` edges `4 px` outside / `8 px` inside) → (2) Playhead cap (`24 px` across ruler) → (3) `Cut` or `Cover` body / `[+n]` chip → (4) Overview track (`16 px` hit) → (5) Empty ruler, strip, or smart lane.
- **Dead Zones & Relative Deltas:** `3 px` for ruler/playhead scrub; `4 px` for selected edges, trim brackets, and selected cover slide; `6 px` for time-selection drag on strip; `8 px` to slide an unselected cover on initial press. Always apply pointer delta from grab offset (never snap-jump to pointer `x`).
- **60 ms / 8 px Late-Press Tolerance:** Preserved on both timeline grips and canvas cover handles for middle-button emulation / Wayland pointer timing.
- **Snapping with Hysteresis (`N` / `Ctrl` bypass):** `6 px` grab reach + `3 px` hysteresis on edge/selection drags (`3 px` non-holding snap on scrubs) to playhead, trim bounds, cut edges, visible cover edges, `0:00.0`, and clip duration. `1 px` full-height amber snap guide + tabular-digit floating drag readout (`0:08.2 · +3 f`).
- **Optimistic Pending Hold & Cancel:** Released drags hold optimistic visual position until resident revision arrives (or ease back over `120 ms` on refusal). `Esc`, right-click, `Ctrl+Z`, or window deactivation cancels any in-flight drag cleanly and restores scroll/playhead/selection.

### 6.2 Fixes for All Three `#1786` Feel Bugs (`ab-neon.md`)
1. **Zero Stale Skim Frame & No Silent 1.5 s Expiry:**
   - Whenever `FilmstripTimeline` disengages skim (moving vertically into the Covers track, resting 150 ms on a grip, or `clearSkim()`), it **unconditionally** emits `skimLeft()`, clearing `FrameView::skim_` (with 100 ms crossfade after 250 ms unless re-entered) regardless of `timeline_->underMouse()`. `setEdit()` and `arm()` likewise force-clear stale skim state.
   - Replace the invisible `1.5 s` `skimMovedClock_` expiry with explicit visual fidelity: as long as the skim line and `FrameView::skim_` remain visible on screen, keys (`I`, `O`, `[`, `]`, `Space`, arrows, `,`, `.`) act cleanly on the frame the user is actually looking at (`adoptSkim()`), and leaving the strip cleanly exits skim.
2. **Elimination of `EditsOverlay` `fitRows()` Race:**
   - Removing `EditsOverlay` eliminates the entire `EditsOverlay::place()` / `fitRows()` layout race; for >5 edits, a standard Qt `QMenu`/`QWidgetAction` dropdown (`[Edits (N) ▾]`) computes fixed row heights directly from `QFontMetrics` without nested scrollbars fighting a dynamic top details pane.
3. **No 100% Zoom Arrow-Key Trap:**
   - Clicking empty canvas outside a cover at `100%` zoom **always clears `arrowsClaimed_`** and returns arrow keys to frame-stepping (`timeline_` focus). At `100%` zoom, panning works via pointer drag anywhere off a cover, or explicitly when `FrameView` holds Tab focus (shown clearly in Band 2: `"Arrows pan view · Esc for frames"`), and pressing `Esc` **always** releases arrows back to frame stepping even when no cover is selected.

### 6.3 Wheel Safety (`docs/design/visual-language.md`)
- `Format`, `Destination`, `Playback Speed`, and `Zoom` controls are built with `Ui::choiceBox()` / `QToolButton` popups or guarded with `Ui::leaveWheelToPane(this)`, so scrolling anywhere outside the open dropdown list never mutates format, codec, speed, or destination.
- `FilmstripTimeline::wheelEvent()` carries the mandatory `// wheel-input:` comment: `Ctrl+wheel` zooms around the pointer time; plain wheel / `Shift+wheel` scrolls horizontally when zoomed above `1×`.

### 6.4 Complete Keyboard Map

| Key(s) | Action |
|---|---|
| `Space` | Play / Pause (from live skim frame if skimming) |
| `K` / `L` / `J` | `K`: Pause & reset `1×`; `L`: Play / cycle `1× → 2× → 4×` (or `0.5×`); `J`: Step speed down / Pause / step `-1.0 s` |
| `,` / `.` or `←` / `→` | Step `-1` / `+1` frame (or nudge cover `1 px` / pan `40 px` when `FrameView` explicitly claims arrows) |
| `Shift+←` / `Shift+→` | Step `-1.0 s` / `+1.0 s` (or resize cover `1 px` / pan quarter-view when canvas owns arrows) |
| `↑` / `↓` | Jump to previous / next edit point (trim ends, kept side of cut seams, cover edges) |
| `Alt+←` / `Alt+→` | Step to previous / next edit in the Top Header Edit Trail |
| `Home` / `End` | Selected cover's first / last kept frame, else clip's kept start / end |
| `I` / `O` | Set Trim In / Out at current frame |
| `Shift+I` / `Shift+O` | Set selected Cover's `From` / `Until` edge to current frame |
| `[` / `]` | Mark Time Selection start / end at playhead (from any non-field focus) |
| `V` / `C` / `X` / `B` | Select (cancel placement) / Cut selection / Arm Redact / Arm Blur |
| `Delete` / `Backspace` | Cut time selection, else remove selected cover (never restores a cut; Band 2 notes `Use Restore or Ctrl+Z`) |
| `S` / `N` | Toggle Skimming / Toggle Snapping |
| `=` (`+`) / `-` / `Shift+Z` | Zoom timeline in / out / Fit |
| `Ctrl+Z` / `Ctrl+Shift+Z` (`Ctrl+Y`) | Undo / Redo (200 steps; cancels placement, drag, or pending nudge first) |
| `Enter` | Activates focused control; places centered cover when placing; commits focused field; **never uploads** unless `Upload` has focus |
| `Ctrl+Enter` | Explicit **Upload** from anywhere (ignored while placing, dragging, exporting, or menu open) |
| `Esc` | Cancel drag → cancel placement → revert field/nudge → release canvas arrows → clear selection |

---

## 7. Qt 6 Widgets Realism & `recording.review` Parity

Every surface and interaction in this proposal maps cleanly to **C++20 + Qt 6.4.2 Widgets** with zero external icon fonts or web views:

| Proposed Component | Qt 6 Widgets Implementation | Shared `putgd::Ui` & CI Compliance |
|---|---|---|
| **Band 1: Header & Edit Trail** | Custom `HeaderTrailBar : public QWidget` containing `Ui::WindowHeader` controls, a horizontal `QHBoxLayout` of `EditChipButton` (`QAbstractButton` subclass painted via `QPainter` + `Ui::paintRoundedBox`), and an overflow `[Edits (N) ▾]` `QMenu` | Uses `Theme::current()` (`bg`, `surface`, `selected`, `accent`, `text`); `Ui::paintRoundedBox` (`tests/ci/test_rounded_corners.py`); zero literals (`src/strings/en/record.toml`, `tests/ci/test_strings.py`). |
| **Band 2: Tool & Contextual Inspector** | `ContextualRibbon : public QWidget` with fixed-width left `QToolButton` tool cluster, `QStackedWidget` center inspector (`EmptyHintPage`, `SelectionPage`, `PlacingPage`, `CoverPage`, `CutPage`, `TrimPage`, `ErrorPage`) with fixed height so switching pages causes zero layout bounce, and right `QToolButton` zoom button | All buttons use `Qt::TabFocus` so clicks never hijack timeline shortcuts; `QComboBox`/`QSpinBox` use `Ui::choiceBox()` / `Ui::wheelSafe<QSpinBox>()` (`tests/ci/test_wheel_input.py`). |
| **Band 3: Video Stage (`FrameView`)** | Existing `FrameView` with floating `CoverBadge` drawn directly in `FrameView::paintEvent` (using `Ui::paintRoundedBox` + `Theme::surfaceRaised` + contrasting `Theme::borderStrong`) anchored outside the selected cover's bounding box; optional top-left `NoticePill` for budget stops | Zero `drawRoundedRect`; `live` cover preview, 8-handle hit-test, and `QImage` scaling stay intact. |
| **Band 4 & 5: Transport & `FilmstripTimeline`** | Slim `TransportBar` (`38 px`) + `FilmstripTimeline` (`114 px`) painting ruler, progressive `Filmstrip` keyframe tiles, trim/cut/selection overlays, and Smart-Lane cover bars (`1` `24 px` lane or `2×13 px` overlapping lanes + `8 px` overview track when `zoom_ > 1`) | `wheel-input:` documented on `FilmstripTimeline::wheelEvent`; every rounded chip, cap, and bar uses `Ui::paintRoundedBox` / `Ui::roundedPath`. |
| **Band 6: Output & Delivery Bar** | `DeliveryBar : public QWidget` with `FormatBox` (`Ui::leaveWheelToPane`), explicit `AudioTogglePill` (`QToolButton`, checkable), `EstSizeLabel`, `QStackedWidget` center feedback slot (Empty / Destination Limit `Ui::Banner` / `Ui::ActivityStrip` Export Progress / Export Error / Saved Copy Receipt), `Discard`, `Save a copy`, `Encrypt`, `DestinationChoice` (`Ui::choiceBox()`), and primary `Upload` | Uses `Ui::ActivityStrip` (`src/ui/ActivityStrip.h`) and `Theme::primary` (`#DEDED8` / `#292926`) for `Upload`; `Ui::confirm` for `Discard…`. |
| **Icons (`IconArt.cpp`)** | Reuses existing 24-unit duotone glyphs: `select`, `cut`, `redact`, `blur`, `undo`, `redo`, `play`, `pause`, `frame-back`, `frame-forward`, `trim-in`, `trim-out`, `trim-reset`, `mask-in`, `mask-out`, `remove`, `save`, `upload`, `lock`, `lock-open`, `zoom`, `zoom-fit`, `zoom-actual`, `alert`, `info`, `refresh`, `copy`, `open-external`, `chevron-down`, `video`. Add 2 tiny 24-unit glyphs if desired: `audio-on` / `audio-muted` (speaker + wave / slash) and `edit-prev` / `edit-next` (or reuse `trim-in`/`trim-out` style vertical steppers). | Zero third-party icon packs; all glyphs scale cleanly at 1×, 1.5×, and 2× DPR. |

### `recording.review` & `inspect` Contract Parity
Every existing `recording.review` action (`seek`, `play`, `pause`, `speed`, `setIn`, `setOut`, `setTrim`, `resetTrim`, `selectRange`, `clearSelection`, `cut`, `selectCut`, `adjustCut`, `restoreCut`, `playAcross`, `armRedact`, `armBlur`, `placeMask`, `cancelPlacement`, `selectCover`, `setCoverEdge`, `setCoverEdgeToPlayhead`, `coverKind`, `strength`, `removeMask`, `useSolidCover`, `undo`, `redo`, `timelineZoom`, `timelineFit`, `zoomIn`, `zoomOut`, `viewerZoom`, `viewerPan`, `frameStep`, `skim`, `skimEnd`, `setSkimming`, `setSnapping`, `format`, `destination`, `trimToLimit`, `saveCopyDialog`, `discard`, `retryExport`, `retryPreview`, etc.) routes through the exact same widget handlers.

- `panel` action (`toggle` / `open` / `close`): Maps to opening/closing the overflow `[Edits (N) ▾]` / extended timing popover when overflowing, while `inspect.panel` continues reporting `{mode, title, rows, buttons}` from the Edit Trail + Band 2 Contextual Inspector so existing automated tests and MCP tools remain 100% compatible.
- `inspect.upload.warning` and `inspect.viewer`: Report the inline Band 6 warning state and full-bleed stage geometry (`Fit · 81%` / `100%`).
