# Recording Review Window Redesign — Seat 1 (Gemini 4 Neon)

## **The Full-Bleed Darkroom Workbench**

**Rendered Visual Mocks (`mock.html` → headless Chrome + bundled IBM Plex + exact `Theme.cpp` tokens):**
- [open-dark.png](/home/patrick/work/review-gemini-council/round1/neon/open-dark.png) — Initial open / unedited (`1440×900`, Dark)
- [edit-dark.png](/home/patrick/work/review-gemini-council/round1/neon/edit-dark.png) — Active editing: Trim + Cut + Redaction 1 selected + Encrypt ON (`1440×900`, Dark)
- [export-dark.png](/home/patrick/work/review-gemini-council/round1/neon/export-dark.png) — Delivery & Export flow: ~416 MB clip over Catbox 200 MB limit + unified Output & Delivery Popover (`1440×900`, Dark)
- [open-light.png](/home/patrick/work/review-gemini-council/round1/neon/open-light.png) — Initial open / unedited (`1440×900`, Light)
- [edit-light.png](/home/patrick/work/review-gemini-council/round1/neon/edit-light.png) — Active editing: Blur 2 selected + mandatory honest reversible-blur warning + Blur Strength (`1440×900`, Light)
- [compact-dark.png](/home/patrick/work/review-gemini-council/round1/neon/compact-dark.png) — Compact layout: Cut selected (`Play across` + `Restore`), centered stage, zero clipping (`1100×700`, Dark)
- Source mock: [mock.html](/home/patrick/work/review-gemini-council/round1/neon/mock.html)

---

## 1. Ruthless Diagnosis — Why `origin/nightly` Looks "Claude-Designed"

Inspecting the current `origin/nightly` renders (`30-review.png` through `43-review-upload-limit.png`) side by side reveals one unifying architectural failure: **the window is structured as a stack of seven half-empty enterprise form slabs plus a permanent 280 px documentation sidebar**, rather than a visual post-recording instrument.

### Concrete visual and pixel evidence

1. **The recording gets only 35.8% of the window (and drops to 27.6% on upload warnings).**
   - At `1440×900` (`1,296,000 px²`), the current window spends **358 px vertically** on six stacked horizontal bands — Title (`40 px`), Tool Row (`52 px`), Transport (`42 px`), Timeline (`168 px`), Footer (`56 px`) — and **280 px horizontally** on a permanent Right Panel (`280 × 752 = 210,560 px²`, or **16.2% of the entire window**).
   - In `30-review.png`, the video frame shrinks to `~860 × 540 px` (`464,400 px²`, `Fit · 90%` of a synthetic small frame). When a destination size warning appears (`43-review-upload-limit.png`), a **7th horizontal band (`48 px`)** injects between the timeline and footer, shoving the timeline upward and crushing the frame down to `Fit · 79%`.

2. **16.2% of the initial screen is a permanent keyboard-shortcut cheat-sheet wall.**
   - In `30-review.png` and `43-review-upload-limit.png`, the entire `280 × 752 px` right sidebar sits permanently occupied by `"No edits yet"`, `"Upload sends the whole clip."`, and **six prose-and-keycap tutorial rows** (`[I][O] Drag a bracket…`, `[drag] Drag across…`, `[[][]] Start or end…`, `[C][Del] Cut…`, `[X][B] Redact or blur…`, `[Ctrl+Z] Undo any edit`).
   - This is the hallmark of an LLM-generated "helpful" dashboard: distrusting spatial affordances and filling dead real estate with onboarding prose instead of giving that space to the user's actual footage.

3. **Three half-empty horizontal chrome slabs scatter related actions up to 750 px apart.**
   - **Tool Row (`52 px`):** Five controls cluster on the far left (`Select | Cut Redact Blur | Undo Redo`), followed by **~600 px of empty black void**, then `Fit · 90% v` alone on the far right — **640 vertical pixels away** from the filmstrip where time ranges are dragged before clicking `Cut`/`Redact`/`Blur`.
   - **Footer (`56 px`):** `MP4 · with system audio v` sits stranded on the far bottom-left, separated by **~520 px of dead air** from `Discard…`, `Save a copy…`, `Project archive · Shared link v`, `Encrypt`, and `Upload` on the far bottom-right — splitting one mental decision ("how and where am I shipping this clip?") across opposite corners of a 1440 px window.
   - **Transport (`42 px`):** Awkwardly separates `▶` from `v 1×` (chevron *before* the speed value!), pairs `0:07.8 / 0:20.3 clip · rec 0:10.4` with two loud bordered toggle boxes (`[Skim]` `[Snap]`) and a two-click dropdown (`🔍 Fit v`), while leaving ~240 px of empty strip in the middle.

4. **Dead timeline real estate and visual collisions.**
   - In `30-review.png`, a **`36 px` gray rectangle reading `"No covers yet"`** sits permanently under a cramped `54 px` filmstrip, plus **`12 px` of empty overview gutter** beneath it (`ab-neon.md` §3) — **48 px of dead space** on every unedited clip.
   - In `31-review-edit.png`, the vertical playhead line cuts straight through the selected `Redaction 1` bar in the Covers track and pokes past its bottom edge into empty space.
   - In `31-review-edit.png` and `31b-review-blur-selected.png`, the right panel stacks form rows vertically with inconsistent timestamp formats (`8.2–12.6` in Edits vs `0:08.2` directly below), uses a non-standard underlined-text toggle for `Redact | Blur` instead of a real segmented control, and whispers the mandatory reversible-blur warning in low-contrast gray `textMuted` prose (`31b-review-blur-selected.png`) instead of put.gd's unmistakable `warningSurface` / `warning` callout.
   - In `31a-review-placing.png`, arming Redact duplicates the exact same mode in two opposite corners: `"Draw the redaction · 0:08.2 – 0:12.6  Cancel [Esc]"` in the top tool row AND `"Selected time 0:08.2 – 0:12.6 · 4.4 s [Cut] [Redact] [Blur]"` (with Redact pressed) in the right sidebar.
   - In `32-review-compact.png` (`1100×700`), folding the sidebar creates an awkward 300 px floating card that shoves the video off-center to the left (`Fit · 57%`), clips `Redaction 1` in half, clips `Ends` behind an inner scrollbar, and duplicates the `Cut` undo icon directly above the primary `Restore` button.

---

## 2. Architectural Thesis — The Full-Bleed Darkroom Workbench

> **A post-recording video review window is not a form with a video preview — it is a precision darkroom desk with exactly three structural zones: a unified Delivery Header, a sacred Full-Bleed Cinema Stage, and a full-width Timeline Studio Deck.**

### Core Structural Breakthroughs

1. **Kill the permanent 280 px right sidebar completely — at every window size.**
   - The video stage and filmstrip span the **full width of the window (`1440 px` / `1100 px`)** in every state.
   - Because there is no sidebar to fold, `1440×900` and `1100×700` share the **exact same spatial mental model** (no mode-switching overlay that shoves the video off-center).
   - The **Edits list** becomes an on-demand anchored popover (`[☰ Edits · 4]`) right on the Console Bar: zero pixels stolen when unedited or working directly on the frame/timeline, one click (or `Alt+←/→` without even opening it) to inspect all edits in source order.

2. **Collapse Title Bar + Tool Row + Footer + Warning Slab (4 bands = 196 px) into TWO purposeful instruments: Unified Delivery Header (`48 px`) + Precision Console Bar (`44 px`).**
   - **Zone 1 — Unified Command Header (`48 px`, top):** Holds window identity (`Review recording` · `Not uploaded`), safe left-isolated `Discard…`, and the **entire shipping pipeline together in one right-aligned cluster**: the compound **Output & Delivery Capsule** (`MP4 · System audio │ Project archive · Shared link ▾`), a direct 1-click **`🔒 Encrypt`** toggle right beside shipping actions, **`Save a copy…`**, and high-contrast **`Upload`** (`Ctrl+Enter`).
   - **Zone 3A — Precision Console Bar (`44 px`, directly atop the filmstrip):** Places `Select | Cut | Redact | Blur`, `Undo / Redo`, and `Edits` **immediately above the filmstrip** where time spans are selected (eliminating the 640 px vertical mouse commute), centers **Transport + Monospace Timecode + Silent indicator** dead-center beneath the video frame, and docks **Picture Zoom + quiet icon-only Skim/Snap toggles + 1-click Timeline Zoom stepper (`− Fit +`)** on the right.

3. **Zero-Shift Optical Gallery Framing ("Top Mat + Bottom Mat") inside the Full-Bleed Stage.**
   - In museum framing and industrial design, optical balance weights the bottom mat slightly deeper than the top mat (`40 px` top mat, `54 px` bottom mat at `1440×900`).
   - On initial open (`open-dark.png`, `open-light.png`), both mats are **pure, calm darkroom space** (`well` `#121212` / `#EDEDEA`) — zero chrome, zero text, zero boxes.
   - The instant an edit is selected, a cover is armed, a blur warning triggers, an upload limit warns, or a copy saves:
     - **Bottom Mat (`54 px`):** hosts a single-line, centered **Contextual Inspector Island (`40 px`)** directly between the video frame and the timeline — **0 px of video covered, 0 px of video shift or resize**.
     - **Top Mat (`40 px`):** hosts transient privacy/operational callout pills (`30 px`: mandatory amber reversible-blur warning with 1-click `Switch to Redact`, upload limit warning with `Upload to <alt> instead`, saved-copy confirmation with `Show in folder` / `Copy path`, preview/export errors with `Retry`, budget-stop notice, or export progress) — **0 px of video covered, 0 px of video shift or resize**.

4. **Zero-Shift Adaptive Timeline Deck (`174 px` locked height).**
   - No `"No covers yet"` rectangle on unedited clips, and no dead `12 px` overview gutter at `Fit`.
   - Unedited (`0` covers): the filmstrip luxuriates across the full **`96 px` height** (`~12–15` crisp 16:9 tiles generated in ~150 ms via `#2502` GPU decode).
   - Once ≥ 1 cover exists: the filmstrip yields `30 px` (`66 px` filmstrip + `6 px` gap + `24 px` Cover Lane) inside the **same locked `174 px` deck height** — zero vertical stage shift! With 2 overlapping cover lanes, the filmstrip yields to `52 px` + two `20 px` lanes. Above `Fit` zoom, a sleek `6 px` overview scroll thumb appears inside the `10 px` bottom deck margin (`0 px` wasted at `Fit`).

5. **Unified Output & Delivery Popover (replacing 4 scattered widgets + the 7th warning slab).**
   - Clicking the Header's **Delivery Capsule** opens a single, calm `416 px` anchored popover containing Format (`MP4 / WebM / GIF / WebP`), Codec (`H.264 / H.265 / VP9`), Audio inclusion toggle, Destination comparison list with live `Fits` / `Over limit` badges and estimated/exact clip size, and Encrypt details/refusal explanation — all in one coherent decision surface.

---

### Exact Pixel & Grid Layout

All spacing follows put.gd's **4 px baseline grid** (`8 / 12 / 16 / 20 / 24 px` steps) and `Ui::paintRoundedBox` radii (`4 / 5 / 6 / 8 / 10 px`).

#### A. Default Window: `1440 × 900` (`PUTGD_TEXT_SCALE=1.0`)

| Zone | Coordinates (`y`) | Height | Width | Background Token | Contents & Pixel Budget |
| --- | --- | --- | --- | --- | --- |
| **1. Unified Header** | `0 .. 48` | `48 px` | `1440 px` | `bg` + `1 px` bottom `border` | Left (`~285 px`): `Review recording` · `Not uploaded` · `│` · `Discard…`. Right (`~775 px`): Delivery Capsule (`~305 px`) · `Encrypt` (`84 px`) · `Save a copy…` (`126 px`) · `Upload` (`92 px`) · `│` · `— □ ×` (`100 px`). Center void: `~350 px` calm breathing room. |
| **2. Cinema Stage** | `48 .. 726` | `678 px` | `1440 px` | `well` | `24 px` left/right padding (`1392 px` usable). **Top Mat:** `40 px` (`y = 48..88`). **Video Viewport:** `584 px` (`y = 88..672`) → `16:9` clip renders at **`1038 × 584 px` (`606,192 px²`, +30.5% larger than nightly)**. **Bottom Mat:** `54 px` (`y = 672..726`). |
| **3A. Console Bar** | `726 .. 770` | `44 px` | `1440 px` | `bg` + `1 px` top/bottom `border` | 3-column CSS/Qt grid (`1fr auto 1fr`, `16 px` side pad). Left (`~365 px`): Tool Capsule `[⬈ | ✂ Cut | ▬ Redact | 💧 Blur]` · `↶ ↷` · `[☰ Edits · N]`. Center (`~360 px`, optically centered): `◀| ▶ |▶ 1×▾` · `0:07.8 / 0:20.3` (`rec 0:10.4`) · `🔇 Silent preview`. Right (`~255 px`): `Fit · 54% ▾` · `│` · `[Skim]` `[Snap]` · `[− | Fit | +]`. |
| **3B. Timeline Body** | `770 .. 900` | `130 px` | `1440 px` | `surface` | `18 px` left/right inset (`1404 px` track). Top pad `4 px` · Ruler `19 px` + `3 px` gap · **Unedited:** `94 px` filmstrip + `10 px` bottom pad. **With 1 cover lane:** `64 px` filmstrip + `6 px` gap + `24 px` cover lane + `10 px` bottom pad. **With 2 cover lanes:** `48 px` filmstrip + `5 px` gap + `41 px` (2 × `19 px` + `3 px` gap) + `10 px` bottom pad. |

#### B. Compact Window: `1100 × 700` (triggered below `1180 px` width or `740 px` height)

| Zone | Coordinates (`y`) | Height | Width | Adaptations (Same 3-Zone Architecture — Zero Sidebar Fold!) |
| --- | --- | --- | --- | --- |
| **1. Unified Header** | `0 .. 46` | `46 px` | `1100 px` | Delivery Capsule drops `· Shared link` suffix (remains in tooltip & popover); `Encrypt` collapses to `32×32` icon-only lock button (`lock-open` / `lock` amber); `Save a copy…` shortens to `Save…`. Total occupied: `~830 px` (`270 px` open breathing room). |
| **2. Cinema Stage** | `46 .. 538` | `492 px` | `1100 px` | `16 px` side padding. **Top Mat:** `32 px`. **Video Viewport:** `412 px` → `16:9` clip renders **dead-centered at `732 × 412 px`** (never shoved left!). **Bottom Mat:** `48 px` (fits Contextual Inspector Island `38 px` tall on one crisp line). |
| **3A. Console Bar** | `538 .. 580` | `42 px` | `1100 px` | `12 px` side padding. Tighter tool padding (`7 px`); `Silent preview` → `Silent`; `rec 0:10.4` moves to timecode tooltip when edited. Total occupied: `~846 px` (`230 px` open breathing room). |
| **3B. Timeline Body** | `580 .. 700` | `120 px` | `1100 px` | `14 px` side inset (`1072 px` track). Ruler `19 px` + `3 px` gap · Filmstrip `87 px` (unedited) or `60 px` + `5 px` gap + `22 px` Cover Lane (1 lane) + `8 px` bottom pad. |

#### C. Enlarged Text Scaling (`PUTGD_TEXT_SCALE=1.5`, tested at `1440×900` and `1920×1080`)
- All band heights derive from `QFontMetrics` (`Ui::scaled()` + font height floor), never hard-coded px:
  - Header height: `max(48, fm.height() + 22)` (`~56 px` at 1.5×). Destination name inside Delivery Capsule elides cleanly before `· Shared link`; Encrypt switches to icon-only `lock` when horizontal slack drops below `48 px`.
  - Console Bar height: `max(44, fm.height() + 20)` (`~52 px` at 1.5×). Progressive non-destructive shedding order only if width tightens: (1) `rec m:ss.s` chip folds into timecode tooltip, (2) `Silent preview` → icon-only `🔇` (tooltip + accessible name preserved), (3) `Fit · 54%` → `54%`. Tool verbs (`Cut`, `Redact`, `Blur`) and primary actions (`Upload`, `Save a copy…`, `Discard…`) **never** elide or clip.
  - Contextual Inspector Island: when single-line hint exceeds `stageWidth - 32`, its `QHBoxLayout` cleanly switches to a centered **two-row compact island** (`68 px`, growing the Bottom Mat dynamically at 1.5× only) — zero clipped time fields, zero scrollbars!
  - Timeline Cover Lane height: `max(22, fm.height() + 6)` per lane (`~28 px` at 1.5×); Deck height grows gracefully from `174 px` to `~202 px` while keeping ≥ `500 px` for the video frame.

---

## 3. Explicit "What This Removes" List

Applying Rams Principle #10 (*"As little design as possible"*), this redesign permanently removes:

1. **The permanent 280 px right-hand sidebar (`ReviewPanel` dock)** — reclaims `210,560 px²` (16.2% of the window) and centers the recording across the full window width.
2. **The 6-row keyboard-shortcut tutorial wall (`"No edits yet"` + 6 keycap rows)** — replaced by unmistakable direct affordances (labeled tools, tactile amber trim brackets, clickable Cut tool, tooltips with shortcuts).
3. **The separate `52 px` Top Tool Row** — editing tools move to the Precision Console Bar directly atop the filmstrip, killing 600 px of empty bar and the 640 px vertical mouse commute.
4. **The separate `56 px` Bottom Footer bar** — Format, Audio, Destination, Encrypt, Save, Upload, and Discard unify into the single `48 px` Top Command Header.
5. **The full-width `48 px` 7th horizontal Upload-Limit Warning Slab** — replaced by the amber warning state on the Delivery Capsule + zero-shift Top Mat callout pill + inline alert inside the Output & Delivery Popover (the video never shrinks to 79%).
6. **The permanent `36 px` `"No covers yet"` empty rectangle under the filmstrip** — cover lane appears adaptively only once ≥ 1 cover exists; unedited clips get a 78% taller filmstrip instead.
7. **The wasted `12 px` empty overview gutter at `Fit` zoom** — overview scrollbar paints inside the bottom margin only when `zoom > 1`.
8. **The two noisy bordered `[Skim]` and `[Snap]` text pills in the transport bar** — replaced by quiet, optically aligned 24-unit IconArt toggles with subtle `2 px` amber active indicator pips.
9. **The awkward `v 1×` reversed-chevron speed button and two-click `🔍 Fit v` timeline zoom dropdown** — replaced by `1× ▾` and a direct 1-click `[− | Fit | +]` zoom stepper.
10. **The `EditsOverlay` compact mode-switch and its clipping inner scroll area** — replaced by the single-line Contextual Inspector Island (identical at `1440×900` and `1100×700`) and a clean on-demand Edits popover (`[☰ Edits · N]`).
11. **Duplicate mode banners (`31a-review-placing.png`) and inconsistent truncated timestamps (`8.2–12.6` vs `0:08.2`)** — single source of truth in the Contextual Inspector Island and uniform `m:ss.s` formatting everywhere.
12. **Redundant `"clip time"` / `"recording time"` dual-label clutter on unedited clips** — shown only when trim or cuts make output time diverge from source time.

---

## 4. Complete State Matrix (Every State Specified)

### 4.1 Initial Open / Unedited (`open-dark.png`, `open-light.png`)
- Opens paused on Frame 0 (`0:00.0 / 0:32.0`), `Upload` armed as `Ctrl+Enter` action (never plain `Enter` unless focused), `Select` active, `Undo`/`Redo` disabled, `Edits` quiet (no badge).
- Top Mat and Bottom Mat are completely empty. Filmstrip fills the full `94 px` height with crisp 16:9 tiles and tactile amber trim brackets at `0:00` and `0:32.0`.
- Header shows honest `Not uploaded` status, `MP4 · System audio │ Project archive · Shared link ▾`, `Encrypt` toggle (`lock-open` muted when off, `lock` amber when on), `Save a copy…`, and primary `Upload`.

### 4.2 Active Editing — Trim + Cut + Cover Selected (`edit-dark.png`)
- **Video Frame:** locked at exact `1038 × 584 px` (zero shift!). Selected cover (`Redaction 1`) paints live composited solid black removal with dual-stroke amber selection frame (`2 px` `#E8B66D` over `4 px` dark halo) and 8 `8×8 px` visual handles (`16×16 px` hit targets).
- **Bottom Mat — Cover Inspector Island (`40 px`, centered):**
  `[│ ▬ Redaction 1]` · `[ Redact | Blur ]` (true pill segmented switch) · `│` · `From [0:08.2] [⇤] [Set]` · `│` · `Until [0:12.6] [⇥] [Set]` · `│` · `[🗑] [×]`
  - `[⇤]` / `[⇥]` jump to the **first / last kept covered frame** (`Home` / `End`) so the user can step one frame outward (`,` / `.`) to verify zero leaked frames. If the cover falls completely inside a cut or outside trim, both jump buttons disable and a muted `Excluded from output` badge replaces them.
  - `[Set]` snaps the respective edge to the current playhead (`⇧I` / `⇧O`).
- **Timeline Deck:** locked at `174 px`. Console bar displays `[☰ Edits · 4]` badge and `0:07.8 / 0:20.3` + `rec 0:10.4` chip. Ruler adds subtle right-aligned `source time` caption. Filmstrip (`64 px`) displays dimmed trimmed tails, amber brackets, 18% amber tint + `3 px` bottom accent bar over `0:08.2–0:12.6`, and hatched `✂ Cut · 6.5 s`. Playhead needle terminates cleanly at the bottom edge of the filmstrip. Adaptive Cover Lane (`24 px`) renders selected `Redaction 1` in `accent`/`onAccent` with left/right resize grips and idle `Blur 2` in `surfaceRaised`.

### 4.3 Blur Selected — Mandatory Reversible-Blur Warning (`edit-light.png`)
- **Top Mat (`40 px` — zero video shift!):** Unmistakable warm-amber warning pill (`warningSurface` fill, `warning` ink & alert glyph, `accent-border` outline):
  `⚠ Blur may be reversible. Use Redact for private information.` + inline 1-click **`[ Switch to Redact ]`** button (invokes existing `useSolidCover()`).
- **Bottom Mat — Blur Inspector Island (`40 px`):** Identical single-line rhythm to Redact, adding a wheel-safe **`Strength [ − | 16 px | + ]`** stepper (`2–64 px`, coalescing rapid clicks for `350 ms` into one undo step with instant live canvas blur preview).

### 4.4 Placing a Cover (`X` Redact or `B` Blur Armed)
- Viewer cursor becomes `Qt::CrossCursor`. If the playhead lies inside the target span's kept footage, stays there; otherwise seeks to the first kept frame in the span (or first source frame with `Excluded from output` badge).
- **Bottom Mat — Placement Island (`40 px`):**
  `[│ ▬ Drag on the video to redact · 0:08.2 – 0:12.6 ]` (or `· whole recording`, plus quiet hint `Click for center box`) · **`[ Cancel  Esc ]`**
- If **Blur** is armed, the **Top Mat** simultaneously shows the amber reversible-blur warning pill + **`[ Switch to Redact ]`** (switches placement kind in place without losing the time selection!).
- `Save a copy…` and `Upload` disable cleanly while placing; `Ctrl+Z` or `Esc` cancels placement immediately. Dragging a rectangle previews the live black cover or Gaussian blur in real time.

### 4.5 Cut Selected (`compact-dark.png`) & Time Selection Active
- **Cut Selected:** Selected cut on the filmstrip receives a `2 px` amber border and tactile left/right edge drag handles. Bottom Mat shows the **Cut Inspector Island**:
  `[│ ✂ Cut · 6.5 s left out ]` · `Starts [0:13.0] [Set]` · `Ends [0:19.5] [Set]` · **`[ ▶ Play across ]`** (plays from 1 s of kept footage before the seam across the jump) · **`[ ↶ Restore ]`** (accent button) · `[×]`.
- **Time Selection Active (dragged on filmstrip or marked with `[` / `]`):** Dashed amber range with left/right edge grips on the filmstrip. Bottom Mat shows the **Selection Action Island**:
  `[│ Selected · 0:08.2 – 0:12.6 (4.4 s) ]` · **`[ ✂ Cut  C ]`** · **`[ ▬ Redact  X ]`** · **`[ 💧 Blur  B ]`** · `[ Clear  Esc ]`.
- **Trim Selected (from Edits popover):** Bottom Mat shows:
  `[│ ⌶ Trim · 0:02.6 – 0:29.4 (26.8 s kept) ]` · `Start [0:02.6] [Set I]` · `End [0:29.4] [Set O]` · **`[ Reset trim ]`** · `[×]`.

### 4.6 On-Demand Edits Popover (`[☰ Edits · N]`)
- Clicking `[☰ Edits · 4]` opens a `312 px` wide anchored popover (`surface`, `1 px` `border-mid`, `10 px` radius, floating shadow, max `280 px` height) positioned `6 px` above the `Edits` button (`bottom-left` of stage, dismissing on `Esc` or outside click; focus returns to `Edits` toggle).
- Lists every edit in source order with **strictly uniform `m:ss.s` spans** (`0:02.6 – 0:29.4`, `0:08.2 – 0:12.6`, `0:13.0 – 0:19.5`, `0:22.1 – 0:24.9`), IconArt kind glyph, name, and trailing quick-action icon (`Reset` / `Restore` / `Remove`) shown on selection/focus or after 150 ms hover — **never** duplicated when the active Inspector Island already shows that verb.
- Hovering a row highlights the matching cut/cover on both the filmstrip and video canvas (bi-directional hover linking).

### 4.7 Export, Format, Audio, Destination, Encrypt & Limit Warning (`export-dark.png`)
- **Closed (steady state):** Header Delivery Capsule summarizes everything in one glance: `MP4 · System audio · ~14 MB │ Project archive · Shared link ▾` + direct `[🔒 Encrypt]` button.
- **Limit Warning (closed popover):** When estimated/exact size or format violates the active destination's `fileRules`:
  1. Delivery Capsule turns warm amber (`warningSurface` + `alert` glyph + `~416 MB`).
  2. **Top Mat** renders a centered zero-shift amber warning pill:
     `⚠ This clip may be about 416 MB. Catbox accepts files up to 200 MB.` + 1-click **`[ Upload to Litterbox instead ]`** (immediately rebinds & uploads per `docs/design/recording.md`).
  3. An **estimate** warns only (`Upload` remains clickable); an **exact** size refusal (from saved copy or reopened export) or unsupported file type disables `Upload` for that destination with clear guidance (`Trim the clip, choose a smaller format, or switch destination`).
- **Open Output & Delivery Popover (`export-dark.png`, `416 px` wide, right-aligned flush with Delivery Capsule):**
  - **Alert banner** (only when warning/blocked): full honest limit explanation.
  - **Format & Codec:** 4-column segmented bar (`MP4 | WebM | GIF | WebP`) + codec cards (`H.264 Recommended for sharing` / `H.265 Smaller files · Limited browser`, or `VP9` for WebM). Selecting **GIF** or **WebP** disables Audio with `"GIF doesn't support audio"` and shows animation limits (`Max 15 s · 1280 px`) plus a 1-click **`[ Trim to 15 s ]`** recovery button whenever kept duration exceeds `animationMaxUs`.
  - **Sound:** Single switch (`Include system audio` / `Include microphone` / `Include system audio and microphone`), disabled honestly when no audio was recorded or format is silent.
  - **Destination:** Lists the current destination and eligible saved alternatives from `OperationService::uploadChoices` (`op.settings` snapshot), each showing name, sharing mode, size rule, and live `Over limit` (amber) / `Fits` (green `successSurface`) badge. Clicking an eligible destination switches immediately without uploading; clicking the footer CTA (`Upload to Litterbox instead`) switches and uploads in one click.
  - **Privacy / Encrypt:** Mirrors the Header's `Encrypt` toggle with honest scope (`Only someone with the link can view it`). When unavailable or when the clip exceeds the 64 MB inline limit on a destination that cannot serve split `.html + .bin` encrypted uploads (like Catbox), displays the exact refusal reason right below the toggle (and clicking the header `Encrypt` button opens the popover focused on this explanation instead of silently doing nothing).

### 4.8 Initial Loading / Decoding State (GPU Decode #2502)
- Window appears in `< 50 ms` at final `1440×900` geometry (`Header`, `Stage`, `Timeline Deck` all locked — zero reflow when media arrives).
- Inside the centered aspect-ratio frame box (`surface` fill, `1 px` hairline), a calm centered `Ui::ActivityStrip` micro-row (`Loading frame…`) shows until Frame 0 lands (typically 20–60 ms via VA-API/NVDEC).
- Filmstrip displays neutral `surfaceRaised` 16:9 tile placeholders (ends decoded first, then interior batch in ~150 ms via `#2502`), fading tiles in smoothly over `80 ms` (instant with reduced motion). Scrubbing and `Upload` never block on filmstrip completion.

### 4.9 Exporting Progress State (`Save a copy…` or `Upload` Encoding)
- Header status swaps `Not uploaded` → `Exporting MP4… 64%`, and a crisp `2 px` amber progress rule glides along the bottom edge of the `48 px` Header (`Ui::roundedPath`, fractional precision).
- **Top Mat** shows a centered neutral progress pill: `[ ◐ Exporting MP4 (H.264)… 64% ]` · **`[ Cancel ]`** (cancels local save or pending upload export cleanly).
- Editing controls, format/destination switches, `Save a copy…`, `Upload`, and `Discard…` disable cleanly while preserving readability of the current video frame.
- On **Upload**: the instant the resident accepts the exported clip into the upload pipeline, `ReviewWindow` closes immediately (no lingering "Uploading…" screen).

### 4.10 Saved Copy Feedback State (`Save a copy…` Completed)
- Window remains open so the user can still upload afterward.
- Header status updates subtly to `Saved copy` (`success` dot + text); **Top Mat** shows a calm `successSurface` / `success` pill:
  `✓ Saved to clip-2026-12-09.mp4` · **`[ Show in folder ]`** · **`[ Copy path ]`** · `[×]`.
- Any subsequent edit (`revision` bump) or output format/audio change automatically clears the saved-copy pill and returns header status to `Not uploaded` (100% truthful).

### 4.11 Error & Recovery States + Budget-Stop Notice
- **Preview decode error:** If an earlier frame is visible, dims it by `40%` and shows a `dangerSurface` / `danger` pill in the **Top Mat**:
  `⚠ Couldn't decode frame at 0:14.2 (showing 0:10.4).` · **`[ Retry preview ]`** (never elides the recovery button). If no frame ever decoded, displays the same message + `Retry preview` centered in the frame placeholder.
- **Export failure / Reopened upload refusal:** **Top Mat** shows a `dangerSurface` / `danger` pill:
  `⚠ Export failed: Couldn't send a video frame to the graphics card.` · **`[ Try again ]`** · **`[ Details ]`** · `[×]`.
  For a reopened destination size refusal (`reopen()` with exact `exported.bytes`), omits `Try again`, locks `Upload` for that destination, marks the Delivery Capsule amber/danger, and surfaces exact size + `Upload to <alt> instead` in the Top Mat and Delivery Popover.
- **Budget-stop notice:** When recording stopped automatically (disk/size/window-closed budget), **Top Mat** shows a calm `surface` info pill (`info` glyph):
  `Recording stopped automatically to keep free disk space.` · `[×]` — zero video shift.

---

## 5. Interaction Model, Pointer Physics & Keyboard Shortcuts

This design preserves every feel improvement validated in `#1786` (`ab-neon.md` Version Q) while fixing **all remaining feel bugs** documented in `ab-neon.md` §3–4:

### 5.1 Pointer Physics & Direct Manipulation
- **Filmstrip & Ruler:**
  - Single priority hit-test (`hitAt`): nearest edge (`trim`, `cut`, `cover`, `selection`) → `playhead` → `cut` / `cover` body → empty ruler / strip / lane.
  - **Tightened outer grab zones (fixes `ab-neon.md` §3):** Unselected covers narrow their outer edge grab zone from `8 px` to **`4 px`** and defer selection until past the `3 px` drag dead zone (matching unselected cuts). Trim brackets narrow their *inward* grab zone to **`4 px`** so starting a range selection near a trim edge never hijacks the trim bracket.
  - Relative-delta edge drags with `3 px` dead zone, `6 px` magnetic snapping with hysteresis (`N` toggles, holding `Ctrl` bypasses temporarily), jitter-free time readout flag above the dragged edge, quadratic autoscroll near track ends when `zoom > 1`, optimistic `pending_` visual hold on release, and `Esc` / right-click / `Ctrl+Z` cancellation.
  - **No dead `Cut` button:** Dragging on empty filmstrip selects a time range (`C` / `Del` cuts it). Clicking **`Cut`** with no time selection activates **Cut Range** mode (scissors cursor over filmstrip; drag directly to cut a span in one gesture, `Esc`/`V` leaves). Clicking **`Cut`** with an active selection cuts immediately.
- **GPU-Accelerated Hover Skimming (`#2502`, fixes `ab-neon.md` §4 Bug #1):**
  - Intent gated (`12 px` horizontal travel at 3:1 aspect ratio, or `150 ms` dwell off grips; travel-only after a press).
  - Decodes exact target frame immediately on GPU (~16 ms at 4K60, cached up to 30 frames / 64 MiB), showing a thin hairline + exact `m:ss.s` flag on the ruler (`≈` prefix only during software fallback before exact frame lands).
  - **Bug fix — guaranteed clean disengage:** Whenever skimming disengages for *any* reason (vertical drift ≥ `8 px`, dwelling on a grip, entering the cover lane, or leaving the timeline), `ReviewWindow` **unconditionally** calls `view_->clearSkim()` (`80 ms` fade) regardless of `timeline_->underMouse()`.
  - **Bug fix — zero invisible 1.5 s expiry:** Remove the silent `skimMovedClock_ > 1500` expiry. As long as the skim hairline and frame are visibly on screen, pressing `I`, `O`, `[`, `]`, `Space`, or `,`/`.` ALWAYS operates on the frame currently displayed (WYSIWYG).
- **Video Canvas (`FrameView`):**
  - All 8 handles resize smoothly (with flip-over and directional cursors), body drags move, live composited redaction/blur moves in real time with the box, `4 px` dead zone (`8 px` on press-to-select).
  - **Bug fix — arrow-key trap at 100% zoom (`ab-neon.md` §4 Bug #3):** Clicking empty canvas ALWAYS clears `arrowsClaimed_` and returns arrow ownership to the timeline. Whenever `FrameView` claims arrows (cover selected or Tabbed in at 100% zoom), the Top Mat displays a subtle non-shifting micro-pill (`Arrows move cover · Esc for frames` or `Arrows pan video · Esc for frames`), and `Esc` ALWAYS releases arrows back to the timeline.

### 5.2 Wheel Safety & Focus Discipline
- **Wheel safety (`docs/design/visual-language.md`):**
  - Every dropdown uses `Ui::choiceBox()`; every custom spinner/slider (Blur Strength) uses `Ui::wheelSafe<T>()`. Scrolling past any closed control never mutates its value.
  - `FilmstripTimeline::wheelEvent` (`// wheel-input: timeline scrolls horizontally and Ctrl+wheel zooms around pointer`) keeps wheel zoom/pan; `FrameView` at 100% zoom supports pan drag + Space-drag; at `Fit`, wheel over the stage is ignored (never accidental zoom).
- **Focus discipline:**
  - All toolbar, header, console, and Edits popover buttons use `Qt::TabFocus` so pointer clicks never steal `Space`, `J`/`K`/`L`, `[`/`]`, or frame-step arrows from the timeline.
  - Full keyboard Tab traversal across Header → Delivery Popover → Stage (`FrameView`) → Contextual Inspector Island → Console Bar → Timeline; every icon-only button (`Select`, `Undo`, `Redo`, `Prev/Next frame`, `Skim`, `Snap`, `Remove`, `Edge jump`, compact `Encrypt`) provides an exact accessible name and tooltip with shortcut.
  - **Privacy safety:** Plain `Enter` **never** triggers `Upload` unless the `Upload` button itself has explicit keyboard focus.

### 5.3 Keyboard Shortcuts

| Context | Key | Action |
| --- | --- | --- |
| **Playback & Navigation** | `Space` / `K` | Play / Pause silent preview |
| | `L` / `J` | Forward shuttle (`1× → 2× → 4×`) / Reverse step-shuttle (GPU decode `#2502`) |
| | `,` `.` or `←` `→` | Step exactly 1 frame backward / forward |
| | `Shift+←` / `Shift+→` | Jump 1.0 s backward / forward |
| | `↑` / `↓` | Jump to previous / next edit point (trim, cut, cover edge) |
| | `Home` / `End` | Jump to first / last kept covered frame (if cover selected), else kept clip start / end |
| | `Alt+←` / `Alt+→` | Cycle selected edit in source order |
| **Tools & Editing** | `V` / `C` / `X` / `B` | Select / Cut (selected range or arm Cut Range) / Arm Redact / Arm Blur |
| | `I` / `O` | Set Trim start / end at playhead (or active skim) |
| | `[` / `]` | Mark Time Selection start / end at playhead (global focus) |
| | `Delete` / `Backspace` | Cut active time selection, or remove selected cover (never restores a cut; never fires in text fields) |
| | `Shift+I` / `Shift+O` | Set selected cover's `From` / `Until` edge to playhead |
| | `Ctrl+Z` / `Ctrl+Shift+Z` | Undo / Redo (200-step resident history; cancels active drag/placement first) |
| **View & Timeline** | `S` / `N` | Toggle Hover Skim / Magnetic Snapping |
| | `=` / `-` / `Shift+Z` | Timeline zoom in / zoom out / Fit (`Ctrl+Wheel` & pinch zoom around pointer) |
| | `0` / `1` | Video zoom Fit / 100% |
| **Shipping & Popovers** | `Ctrl+Enter` | Commit pending edit and **Upload** (disabled while placing or popover open) |
| | `Ctrl+S` | **Save a copy…** |
| | `Esc` | Cancel drag/placement → close open popover → release `FrameView` arrows → clear selection |

---

## 6. Qt 6 Widgets Realism & Implementation Blueprint

Every single element in [mock.html](/home/patrick/work/review-gemini-council/round1/neon/mock.html) builds cleanly in **C++20 + Qt 6 Widgets (min Qt 6.4.2)** using put.gd's existing painting primitives with **zero external dependencies**:

### 6.1 Widget Tree & Layout Architecture (`src/record/ReviewWindow.cpp`)
- **Root (`QVBoxLayout`, margins 0, spacing 0):**
  1. **`ReviewHeader` (`Ui::Surface("bg", Qt::BottomEdge)`):**
     - Integrates with `Ui::WindowHeader` when `Ui::WindowHeader::customFrame()` is true (placing our left + right controls in `header_->setLeading()` / `setTrailing()` so `QWindow::startSystemMove()` works on the empty center drag region on both X11 and native Wayland!).
     - Under `PUTGD_SYSTEM_DECORATIONS=1`, renders directly as the top `48 px` row without window buttons (`— □ ×`).
     - **`DeliveryCapsuleButton` (`QToolButton` subclass):** custom `paintEvent` using `Ui::paintRoundedBox` (`radius = 6`), painting format/audio, vertical `1 px` divider, elidable destination name + sharing suffix, optional amber `warningSurface` fill + `IconArt::symbol("alert")`, and `Ui::paintChevron`.
     - **`encrypt_` (`QPushButton`, checkable):** `Ui::paintRoundedBox`, switches between `IconArt::symbol("lock-open")` and `IconArt::symbol("lock")` in `accent` on `warningSurface`.
  2. **`CinemaStage` (`Ui::Surface("well")`, `QVBoxLayout`, stretch 1):**
     - **`topMat_` (`QWidget`, fixed height `Ui::scaled(40)` / `32` compact):** `QHBoxLayout` with stretches on both sides hosting **`StageCalloutPill`** (`Ui::paintRoundedBox`, tones: `Info`, `Warning`, `Success`, `Error`, `Progress`) — hidden when empty, **fixed parent mat height guarantees zero `FrameView` resize**.
     - **`view_` (`FrameView`, stretch 1):** existing GPU-fed custom painted canvas; paints subtle `1 px` `border` ring around `imageRect()`, dual-stroke cover outlines, and 8 resize grips.
     - **`bottomMat_` (`QWidget`, fixed height `Ui::scaled(54)` / `48` compact):** `QHBoxLayout` with stretches hosting **`ContextInspectorIsland`** (`QFrame` painted via `Ui::paintRoundedBox` with `surfaceRaised`, `1 px` border, `radius = 8`, subtle `QGraphicsDropShadowEffect` or 3-pass soft alpha `Ui::paintRoundedBox` halo — zero QSS `border-radius`!). Contains a `QStackedLayout` of 5 lightweight pre-built sub-bars (`Cover`, `Cut`, `Selection`, `Placement`, `Trim`) updated in place without layout teardown.
  3. **`TimelineDeck` (`Ui::Surface("surface", Qt::TopEdge)`, fixed height `174 px` scaled by `QFontMetrics`):**
     - **`consoleBar_` (`Ui::Surface("bg", Qt::BottomEdge)`):** custom `QGridLayout` (`col 0` stretch 1 left-aligned, `col 1` center-aligned Transport, `col 2` stretch 1 right-aligned) so Play + Timecode stays dead-center beneath the video regardless of left/right label width changes.
     - **`timeline_` (`FilmstripTimeline`):** existing custom `QPainter` widget updated with:
       - `Ui::roundedClip` (`radius = 6`) for the filmstrip strip;
       - dynamic filmstrip vs cover-lane height split inside fixed widget height (`0` lanes → `94 px` strip, `1` lane → `64 px` strip + `24 px` lane, `2` lanes → `48 px` strip + `41 px` lanes);
       - `playhead` vertical stroke clipped strictly to `rulerRect().top() .. stripRect().bottom()`;
       - `overviewRect()` painted in the `10 px` bottom inset only when `zoom_ > 1`.
- **Anchored Floating Popovers (zero layout impact):**
  - **`DeliveryPopover` (`QFrame`, child of `ReviewWindow` raised above stage, or `Qt::Popup` with `Ui::paintRoundedBox` `radius = 10`):** Built strictly with standard Qt layouts (`QVBoxLayout` / `QGridLayout`), custom painted segmented format selector, `Ui::wheelSafe` switch controls, clickable destination rows (`QAbstractButton` subclasses with `Qt::TabFocus`), and honest encryption refusal box. Closes on `Esc`, outside click, or re-clicking `DeliveryCapsuleButton`; returns keyboard focus cleanly.
  - **`EditsPopover` (`QFrame`, anchored `6 px` above `editsToggle_`):** Reparents a streamlined `EditsListWidget` (`QScrollArea`, consistent `m:ss.s` spans, `2 px` amber selection bar, 150 ms hover verb reveal).

### 6.2 `IconArt` Additions (Zero External Icon Libraries)
All glyphs stay inside `src/ui/IconArt.cpp` on the shared 24-unit grid (`1.8` stroke, round caps/joins, `18%` secondary wash):
- **Reused verbatim:** `select`, `cut`, `redact`, `blur`, `undo`, `redo`, `play`, `pause`, `frame-back`, `frame-forward`, `save`, `upload`, `lock`, `lock-open`, `alert`, `info`, `remove`, `zoom-fit`, `zoom-actual`, `chevron-down`, `muted-speaker` (`Ui::paintChromeGlyph`).
- **4 minimal new 24-unit glyphs (~15 lines total in `IconArt.cpp`):**
  - `edits-list` (3 horizontal rows with subtle top-row wash — cleaner than `panel-right` now that Edits is an on-demand popover)
  - `skim` (rounded frame outline crossed by vertical skim needle with small top pointer cap)
  - `snap` (clean minimalist U-magnet outline with two short pole ticks)
  - `edge-start` / `edge-end` (vertical bar + inward arrow for `Jump to first/last kept covered frame`)

### 6.3 `recording.review` & MCP Parity
- **100% backward-compatible with every existing `recording.review` action** listed in `ReviewWindow.h:282-294`: `inspect`, `seek`, `play`, `pause`, `speed`, `setIn`, `setOut`, `setTrim`, `resetTrim`, `addMask`, `selectMask`, `placeMask`, `setMaskIn`, `setMaskOut`, `strength`, `removeMask`, `useSolidCover`, `format`, `destination`, `encrypt`, `trimToLimit`, `dismissStatus`, `showInFolder`, `copyPath`, `dismissSavedCopy`, `retryExport`, `retryPreview`, `saveCopyDialog`, `discard`, `confirmDiscard`, `selectRange`, `clearSelection`, `cut`, `selectCut`, `adjustCut`, `restoreCut`, `playAcross`, `undo`, `redo`, `armRedact`, `armBlur`, `cancelPlacement`, `selectEdit`, `nextEdit`, `previousEdit`, `seekCoverStart`, `seekCoverEnd`, `setCoverEdgeToPlayhead`, `setCoverEdge`, `coverKind`, `timelineZoom`, `timelineFit`, `viewerZoom`, `viewerPan`, `frameStep`, `skim`, `skimEnd`, `setSkimming`, `setSnapping`, `zoomIn`, `zoomOut`, `retimeCover`, `moreCovers`, `markSelection`, `editPoint`, `setCutEdge`, `scrollTimeline`, `panel` (mapped to `EditsPopover` open/close!).
- **Additive `recording.review` actions:** `deliveryPopover {open}`, `armCut` (activates one-drag Cut Range mode), `shuttle {direction: -1|0|1}`. `inspect()` exposes `deliveryPopoverOpen`, `inspectorMode` (`none|cover|cut|selection|placement|trim`), and `topCallout` (`{tone, text, actions}`).
- All visible copy lives in `src/strings/en/record.toml` following `docs/design/voice.md` (short plain-English sentences, zero reassurance tics, exact facts).

---

## 7. Design Manifesto Alignment Summary

| Principle / Review Item | How "The Full-Bleed Darkroom Workbench" Earns It |
| --- | --- |
| **1. Useful** (Rams 2) | Every pixel serves inspecting, trimming, cutting, redacting, or shipping the clip. No tutorial filler, no dead `"No covers yet"` trough. |
| **2. Understandable** (Rams 4) | Tools live directly over the filmstrip; shipping controls live together in the header; every selected edit exposes exact controls right below the frame. |
| **3. As little design as possible** (Rams 10) | Cuts 7 slabs + 280 px sidebar down to 3 quiet zones; removes 12 redundant UI artifacts while retaining 100% of capabilities. |
| **4. Unobtrusive** (Rams 5) | Video frame expands by +30.5% and stays optically centered in `#121212`/`#EDEDEA` darkroom silence; chrome recedes completely on open. |
| **5. Honest** (Rams 6) | `Not uploaded` truth stays visible; Blur always carries a high-contrast amber warning + `Switch to Redact`; delivery limits, silent preview, and 64 MB split-encryption rules are stated plainly. |
| **6. Aesthetic & thorough** (Rams 3 & 8) | Exact `Theme.cpp` dark/light tokens, WCAG AA contrast across every surface, consistent `m:ss.s` mono numerals, 1:1 `IconArt` optics, full `1100×700` & `150%` text-scale math. |
| **7. Long-lasting** (Rams 7) | Timeless Braun/Leica horizontal instrument ergonomics — zero gradients, zero glassmorphism, zero trendy cards. |
| **8. Stewardship over choice** (Pragmatic 3) | Sensible defaults stay quiet in one compact Delivery Capsule; privacy/upload/encryption decisions remain explicit, 1-click, and never hidden behind defaults. |
| **9. Purpose over art** (Pragmatic 4) | Optical top/bottom mats serve BOTH visual framing AND zero-jump contextual editing. |
| **10. Realism & communication** (Pragmatic 1 & 2) | 100% buildable in Qt 6.4.2 Widgets with `Ui::paintRoundedBox`, `Ui::wheelSafe`, `IconArt`, and full `recording.review` parity. |
| **11. Feedback & recovery** (Nielsen 1/5/9; Raskin) | Zero-jump Top Mat callouts, GPU-fast `< 50 ms` open, live cover compositing, WYSIWYG skimming (fixing stale skim & expiry bugs), `Play across`, `Restore`, `Try again`, `Esc` always exits any mode. |
| **12. Calm & posture** (Calm Tech; Cooper) | Sovereign workbench density during editing, near-transient calm on quick review-and-ship, closes immediately once Upload is accepted. |
