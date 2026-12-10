# Comparative UI/UX Review: Recording Review Window — Design P vs Design Q

Reviewed against [design-manifesto.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/design-manifesto.md), [visual-language.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md), [voice.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/voice.md), and checked against the recording and UI contracts ([recording.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording.md), [session-contract.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording/session-contract.md), [overlay-and-review.md](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording/overlay-and-review.md), [ActivityStrip.h](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/src/ui/ActivityStrip.h)).

Inspected artifacts:
- **Design P:** [P/spec.md](/home/patrick/work/review-gemini-council/opt-r1/blind/P/spec.md) and all 10 PNGs (`open-dark`, `open-light`, `edit-dark`, `edit-light`, `placing-dark`, `blur-light`, `export-dark`, `limit-compact-dark`, `exporting-dark`, `compact-dark`).
- **Design Q:** [Q/spec.md](/home/patrick/work/review-gemini-council/opt-r1/blind/Q/spec.md) and all 10 PNGs (`open-dark`, `open-light`, `edit-dark`, `edit-light`, `placing-dark`, `blur-light`, `export-dark`, `limit-compact-dark`, `exporting-dark`, `compact-dark`).

---

## 1. Side-by-Side 12-Item + Overall Score Table

Rating scale per `design-manifesto.md`: `10` = nothing worth changing, `8` = good with minor problems, `6` = works with noticeable problems, `4 or lower` = gets in the user's way. `Overall` is holistic, not an average.

| # | Manifesto Criterion | Design P | Design Q | 1-Line Rationale (P vs Q) |
| --- | --- | :---: | :---: | --- |
| 1 | **Useful** (Rams 2) | **9/10** | **8/10** | Both reclaim +41% full-width video area with zero stage shift; P's proportional `16:9` filmstrip tiles and `1080p60` popover header aid real editing decisions, whereas Q squashes thumbnails into `0.76–0.88:1` vertical slices (though Q keeps real `64%` export progress). |
| 2 | **Understandable** (Rams 4) | **8/10** | **7/10** | P labels `Select` on wide screens, uses `Here` (avoiding `Set`'s submit-field trap), separates `Encrypt` from `Save a copy…`, and keeps `Over limit` borderless; Q suffers from icon-only `Select`, ambiguous `Set`, faux-button `[Over limit]`, and `Format` placed after `Save a copy…`. |
| 3 | **As little design as possible** (Rams 10) | **9/10** | **8/10** | Both remove the 280 px sidebar, empty cover trough, double top chrome, and popover drop shadows; P stays visually quieter while Q adds decorative amber borders on routine `System audio` and around `Over limit`. |
| 4 | **Unobtrusive** (Rams 5) | **9/10** | **7/10** | P's neutral chrome and neutral `[System audio]` keep attention on the 604 px video stage; Q's bright amber outline on active `[System audio]` pulls eye focus in 9 of 10 states and competes with real warnings. |
| 5 | **Honest** (Rams 6) | **8/10** | **6/10** | P truthfully omits `"kept"` on unedited clips, isolates Upload-only `Encrypt`, exposes Catbox's 64 MB Encrypt limit, and preserves the blur warning during `armBlur` (docked for calling real `exportFraction` "fabricated", `Silent` vs `System audio`, and wrong `(I/O)` tooltip); Q contradicts itself (`3:14.0 kept` on an unedited clip), blurs `Encrypt`/`Format` scope around `Save a copy…`, and lets `armBlur` suppress the blur warning. |
| 6 | **Aesthetic and thorough** (Rams 3 & 8) | **8/10** | **6/10** | P has crisp `16:9` tiles, `#ECEBE6` light-mode cover bars, raised clickable `Encrypt (i)`, and verified AA+ contrast (docked for a 2 px Band 3 divider collision in `blur-light.png` and unrendered 150%/focus states); Q ships squished portrait thumbnails across all 10 PNGs, hollow white-on-white light cover bars, flat `Encrypt (i)`, and clashing boxed `[Over limit]`. |
| 7 | **Long-lasting** (Rams 7) | **9/10** | **8/10** | P's flat hairlines, disciplined amber, and proportional filmstrips will age cleanly; Q shares the strong structural base but dates slightly via noisy amber chrome on default controls. |
| 8 | **Stewardship over choice** (Pragmatic 3) | **9/10** | **8/10** | Both offer smart 1-click toggles and suppress useless `[Try H.265]` when H.265 still exceeds Catbox's 200 MB limit; P adds upfront `Encrypt up to 64 MB` visibility inside the Catbox row so unavailable `Encrypt (i)` is immediately explained. |
| 9 | **Purpose over art** (Pragmatic 4) | **8/10** | **7/10** | P aligns color semantics and thumbnail proportions with editing tasks (minor friction from Band 3's tight Blur fit at 1440 px and destination distance from `Upload`); Q sacrifices thumbnail legibility and warning semantics to fixed 14-tile grids and uniform amber toggle borders. |
| 10 | **Realism and communication** (Pragmatic 2 & 1) | **8/10** | **6/10** | Both are pure native Qt 6 Widgets, but P properly uses `worstCaseEditedLeftHint` and `Ui::scaled(38)` (docked for `ActivityStrip` rendering/contract mismatch and minor spec-vs-PNG typos); Q omits edited-clock width from its breakpoint (mid-edit jump risk), hardcodes `2×38 px`, mislabels a 280 px determinate bar as a "full-width `Ui::ActivityStrip`", and omits `Discard…` disabling from its spec. |
| 11 | **Feedback and recovery** (Nielsen 1, 5, 9; Raskin) | **8/10** | **7/10** | P prevents errors better (`Here` vs `Set`, `Discard…` disabled in spec, `armBlur` keeps blur warning) but wrongly drops determinate `progress.exportFraction` during multi-minute exports; Q wins on `Exporting MP4… 64%` feedback but introduces the `Set` overwrite trap and `armBlur` warning suppression. |
| 12 | **Calm and posture** (Calm Tech; Cooper) | **9/10** | **8/10** | P nails sovereign-window calm with locked zero-shift bands, neutral active audio, and borderless tags; Q's persistent amber `System audio` border and boxed `Over limit` add low-grade visual agitation. |
| — | **Overall (Holistic)** | **8/10** | **7/10** | **Design P is clearly stronger overall**, winning on filmstrip optics, semantic color discipline, honesty, error prevention, and Qt layout math; P should cherry-pick Q's real determinate export percentage (`progress.exportFraction`) and fix Band 3's Blur divider collision and footer capsule placement. |

---

## 2. Head-to-Head Verdict

**Verdict: Design P is clearly stronger overall (`8/10` vs `7/10`).**

Both designs share an excellent five-band architectural foundation (native desktop title bar, full-width `604 px` / `386 px` zero-shift video stage, contextual Band 3 workbench 40 px from both video and timeline, locked-height adaptive filmstrip with thin-box cover ergonomics, flat `Edits` ledger popover, and unified `Output & destination` popover with smart H.265 limit gating). Where they diverge, **Design P wins decisively on 8 of 10 concrete differences**, while **Design Q wins on 2 narrow points** that are trivial to port into P:

### Exact Concrete Differences Driving the Verdict

1. **Filmstrip thumbnail optics (major P win across all 10 PNGs):**
   - **P** dynamically scales tile count to filmstrip height, preserving true `16:9` aspect ratios (`7` tiles × `201×114 px` = `1.76:1` in `open-dark.png`; `10` tiles × `141×82 px` = `1.72:1` in `edit-dark.png`; `6` tiles × `178×100 px` = `1.78:1` in `limit-compact-dark.png`).
   - **Q** forces `14` tiles at every height and width, squashing 16:9 footage into `0.88:1` (`100×114 px` in `open-dark.png`) and `0.76:1` (`76×100 px` in `limit-compact-dark.png`) portrait slices that distort desktop text and layouts.

2. **Semantic amber discipline on `[System audio]` (major P win across 9 PNGs):**
   - **P** uses calm neutral active styling (`#333230` / `#ECEBE6` fill + `#737373` / `#8E8E87` border), keeping amber strictly for edit handles, `Encrypt`, and warnings (`visual-language.md:58-60`).
   - **Q** paints a bright amber border (`#E8B66D` / `#8F5B20`) around default-on `[System audio]` in every non-exporting screen, visually equating routine audio inclusion with `Encrypt` (privacy) and `Catbox Over limit` (warning).

3. **Boundary-control error prevention (`Here` vs `Set`, P win):**
   - **P** labels boundary snap controls `[⇤ | 0:08.2 | Here]` / `[⇥ | 0:12.6 | Here]`, reading naturally as "Starts/Ends here (at playhead)".
   - **Q** labels them `[⇤ | 0:08.2 | Set]`, which next to a timestamp field invites a Nielsen #5 error: typing a time and clicking `Set` to commit it instead overwrites it with the playhead time.

4. **Output popover honesty and craft (`export-dark.png`, strong P win):**
   - **P** truthfully omits `"kept"` on the unedited clip (`3:14.0 · 1080p60 · ~416 MB`), surfaces `1080p60` where codec/GIF sizing decisions happen, renders `Over limit` as borderless amber text matching borderless `Fits`, and proactively explains `Up to 200 MB · Encrypt up to 64 MB` on Catbox's row.
   - **Q** contradicts its own unedited footer (`3:14.0`) with `3:14.0 kept` in the popover header, wraps `Over limit` in an amber rectangle that looks like a clickable button right above `[Upload to Litterbox instead]`, omits Catbox's 64 MB Encrypt limit from the row, and mismatches its own spec wording (`"This clip may be..."` vs `"May be..."`).

5. **Tool-bar clarity, light-mode cover contrast, and `Encrypt (i)` affordance (clear P wins):**
   - **P** shows labeled `[Select]` at `1440 px` (parallel with `Cut`, `Redact`, `Blur`; visibly discoverable in `placing-dark.png`), fills light-mode unselected cover bars with `#ECEBE6` on `#FFFFFF` (`edit-light.png`, `blur-light.png`) instead of Q's hollow `#FFFFFF`-on-`#FFFFFF` box, and gives unavailable `Encrypt (i)` a raised clickable `#2A2A2A` fill (`8.20:1` text CR) vs Q's flat `#202020` fill (`6.99:1` CR).

6. **Privacy & layout-stability spec realism (clear P wins):**
   - **P** preserves the reversible-blur warning during `armBlur` (`P/spec.md:48`), includes worst-case edited clock width in `WorkbenchBar`'s 1-row/2-row breakpoint (`P/spec.md:69`), uses `Ui::scaled(38)` for compact Band 3 rows (`P/spec.md:19,69`), and specifies `Discard…` disabled during export (`P/spec.md:21,103`).
   - **Q** lets `armBlur` priority-1 placement suppress the priority-2 blur warning (`Q/spec.md:48-49`), measures only unedited `leftHint` (risking a mid-edit vertical stage jump on the first trim/cut), hardcodes `2×38 px`, and forgets to specify `Discard…` disabled during export despite dimming it in `Q/exporting-dark.png`.

7. **Where Design Q genuinely beats Design P (cherry-pick into P):**
   - **Determinate export progress (`exporting-dark.png`):** Q displays **`Exporting MP4… 64%`** with a determinate bar, matching `session-contract.md:148` (`progress.exportFraction`), which matters greatly for multi-minute H.265/GIF exports. P wrongly replaces real progress with an indeterminate pulse under the false claim `"never a fabricated percentage!"` (`P/spec.md:103`).
   - **Band 3 horizontal breathing room in `blur-light.png`:** Q's divider-free Band 3 leaves `14 px` left and `23 px` right of the `Blur 2` inspector at `1440 px`, whereas P's vertical dividers collide within **`2 px`** of the Blur droplet on the left (`x=518` vs `x=521`) and `0 px` of the trash button hitbox on the right (`x=1187`).
   - **Destination proximity to `Upload`:** Q places `Project archive · Shared link` directly adjacent to `[↑ Upload]`, whereas P's unified capsule before `[Save a copy…]` puts `~270 px`, `Save a copy…`, a divider, and `Encrypt` between the upload destination and `Upload` (though Q's order conversely breaks `Format` → `Save a copy…` and `Encrypt` scope).

---

## 3. Concrete Remaining Findings for Design P

### High Severity

- **[high] Item 11 / Item 5 — `P/exporting-dark.png` (Band 5 right), `P/spec.md:21,103` — Drops real determinate export progress and mischaracterizes `Ui::ActivityStrip`:**
  - `P/spec.md:103` mandates an indeterminate marquee claiming `"never a fabricated percentage!"`, contradicting [session-contract.md:148-150](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/recording/session-contract.md#L148-L150) (`progress.exportFraction` reports real progress over the export grid time for exports that can take up to 600 s). Moreover, `P/exporting-dark.png` neither renders `Ui::ActivityStrip`'s required gold orbit and 2-dash track ([visual-language.md:184-186](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/docs/design/visual-language.md#L184-L186), [ActivityStrip.h:9-22](/home/patrick/.t3/worktrees/put.gd/feat-review-editor-gemi-0467c80b663aac22/src/ui/ActivityStrip.h#L9-L22)) nor states whether the export is saving a copy or preparing an upload.
  - **Qt 6 Widgets fix:** Render a compact inline determinate progress strip (custom `QWidget` using `Ui::paintRoundedBox` + `Ui::roundedPath` accent fill, or an explicit `setFraction(std::optional<double>)` mode on `Ui::ActivityStrip`) driven by `progress.exportFraction` (`"Saving MP4… 64%"` for `saveCopy`, `"Preparing MP4… 64%"` for `upload`), falling back to `Ui::ActivityStrip`'s true indeterminate orbit + 2-dash track only while `exportFraction` is null/0 before frames begin encoding.

- **[high] Item 6 / Item 10 — `P/blur-light.png` (Band 3, `x=518` & `x=1187`), `P/spec.md:69` — 2 px divider collision in the `1440 px` 1-row `Blur` inspector:**
  - At `1440×900`, the `Blur 2` inspector (`656 px` wide with `Here` buttons) squeezes between Band 3's vertical cluster dividers at `x=518` and `x=1187`, leaving only **`2 px`** between the left divider and the Blur droplet (`x=521`) and `0 px` clearance between the `32 px` trash hitbox and the right divider. Any 2-digit cover (`Blur 12`) or `≥10 min` clock (`12:22.1`) will collide or clip at `1440 px`.
  - **Qt 6 Widgets fix:** Include worst-case `10:00.0` clock width, 2-digit cover names (`Blur 99`), and explicit `2×Ui::scaled(12)` divider padding inside `WorkbenchBar::fitsSingleRow()`; either remove the vertical cluster dividers in Band 3 (relying on `≥16 px` spacing like Q) or drop `WorkbenchBar` to its 2-row layout whenever single-row padding would fall below `Ui::scaled(12)` on either side.

### Medium Severity

- **[medium] Item 2 / Item 5 / Item 9 — `P/open-dark.png`, `P/export-dark.png`, `P/limit-compact-dark.png` (Band 5 right), `P/spec.md:104-108` — Unified Delivery Capsule strands `Destination · Sharing` far from `[Upload]` and on the Save side of the divider:**
  - Placing `[MP4 · H.264 | Project archive · Shared link ▾]` left of `[Save a copy…] │ [Encrypt] [Upload]` correctly associates format with local saving and isolates `Encrypt` as Upload-only, **but** puts `~270 px`, `Save a copy…`, and the divider between the upload destination (and `⚠ Catbox · Shared link` over-limit warning) and `[↑ Upload]`. Furthermore, `P/compact-dark.png` leaves only `41 px` between left stats (`x=347`) and right buttons (`x=388`), so long user destination names risk overflow without explicit elision.
  - **Qt 6 Widgets fix:** Split the footer triggers cleanly along the scope divider while keeping the single `DeliveryPopover`: `[System audio] [MP4 · H.264 ▾] [Save a copy…] │ [Project archive · Shared link ▾] [Encrypt] [Upload]` (both triggers open the same `Output & destination` popover, focusing Format vs Upload to; condense `MP4 · H.264` → `MP4` below `1200 px` and elide only the destination name with `Qt::ElideRight` capped at `Ui::scaled(150)` while always preserving `· Shared link` / `· Private upload`).

- **[medium] Item 5 / Item 2 — `P/edit-dark.png`, `P/blur-light.png`, `P/compact-dark.png` (Band 3 left & Band 5), `P/spec.md:74,105` — `"🔇 Silent"` beside active `"[🔊 System audio]"` and hardcoded audio label:**
  - When edited, Band 3 shortens `Silent preview` to `🔇 Silent` directly above active `[🔊 System audio]` in Band 5, which can read as "clip has no audio". In addition, `P/spec.md:105` hardcodes `System audio` without naming Microphone or combined System + Mic captures (or hiding/disabling when no audio was recorded, per `overlay-and-review.md:275`).
  - **Qt 6 Widgets fix:** Keep `"Preview silent"` (same width as `"Silent"`, unambiguous) or `"Silent preview"`, and derive the Band 5 toggle label dynamically from `audioSources` (`"System audio"`, `"Microphone"`, `"Audio"` for both; omit or show disabled `"No audio"` when none was captured). Add a subtle neutral check glyph or clearer checked/unchecked icon contrast (`audio-on` vs `audio-off` with muted text) so dark-mode ON vs OFF state reads instantly without reintroducing amber.

- **[medium] Item 2 / Item 10 — `P/edit-dark.png`, `P/blur-light.png`, `P/compact-dark.png` (Band 3 `BoundaryControl`), `P/spec.md:78-82` — Unclear timestamp editability and wrong `(I/O)` shortcut tooltip:**
  - `P/spec.md:78` does not state whether `0:08.2` inside `[⇤ | 0:08.2 | Here]` is keyboard-editable (`QLineEdit`, preserving `overlay-and-review.md:255`) or read-only, and its rendered flat box gives no text-input frame cue (`visual-language.md:125`). Worse, `P/spec.md:78` assigns `tooltip Set start/end to current playhead (I/O)` to all four inspectors, even though covers use `Shift+I`/`Shift+O` (`P/spec.md:128`) and cuts have no `I`/`O` shortcut (`overlay-and-review.md:573`).
  - **Qt 6 Widgets fix:** Make the center segment a real `QLineEdit` with `Ui::paintRoundedBox` focus ring (matching `visual-language.md:125`) and raise `BoundaryControl` height from `30 px` to `Ui::scaled(32)` (`visual-language.md:99`); bind per-kind tooltip strings in `record.toml` (`(I)`/`(O)` for Trim, `(Shift+I)`/`(Shift+O)` for Covers, no shortcut suffix for Cuts).

- **[medium] Item 10 / Item 6 — `P/limit-compact-dark.png` & `P/compact-dark.png` (Band 1), `P/spec.md:50` — `1100×700` Band 1 warning + `Edits · 4 ▾` collision risk and spec/voice mismatch:**
  - `P/limit-compact-dark.png` tests the warning pill (`428 px` wide) only when `Edits · 4 ▾` is absent. In `P/compact-dark.png` with `Edits · 4 ▾` visible, only `478 px` remains between left tools (`x=341`) and `[Fit · 50% | 100%] [Edits 4 ▾]` (`x=835`): the Blur warning pill (`457 px`) leaves just `10 px` per side, and a longer destination (`Upload to Project archive`, ~`483 px`) overflows even at `1.0×` text. Also, the rendered pill (`"May be about 416 MB (Catbox limit: 200 MB)."`) mismatches `P/spec.md:50` (`"~416 MB (Catbox limit: 200 MB)"`) and breaks `voice.md:27-29,54` (parenthetical colon and trailing period in a status line).
  - **Qt 6 Widgets fix:** Reword the compact warning to `"May be about 416 MB · Catbox max 200 MB"` (no period, no colon), trigger the Band 1 sub-bar fallback whenever `centerPill.sizeHint().width() > freeSlotWidth - Ui::scaled(16)` (not only at `150%` text), and add an edited `1100×700` over-limit + blur catalog test state.

### Low Severity & Unverified Static-Render Risks

- **[low] Item 10 — `P/spec.md:29,34,48,56,80,98` — Minor spec-vs-render inconsistencies:**
  - `P/spec.md:34` still says `Set` instead of `Here`; `P/spec.md:56` writes `Fit · 84%` while PNGs show `Fit · 83%`; `P/spec.md:98` states the light timeline surface is `#F5F5F2` when `edit-light.png` uses `#FFFFFF`; `P/spec.md:29` claims duplicate Cut `Restore` was removed while `compact-dark.png` shows both the `Cut` row's `↺` in `Edits in recording` and `[↺ Restore]` in Band 3 simultaneously; `P/spec.md:48` leaves `[Clear]` behavior in Band 3 unspecified during `armBlur`.
  - **Qt 6 Widgets fix:** Sync `P/spec.md` with rendered truth (`Here`, dynamic fit %, `#FFFFFF` timeline background), and explicitly specify `armBlur` Band 3 state (`Draw the blur · 0:08.2 – 0:12.6 · [Cancel]` replacing the time-selection row until placement finishes or cancels).

- **[low] Item 5 / Item 6 — `P/blur-light.png` (Band 2 canvas) — Mockup blur box clips top text line and looks nearly solid:**
  - In `blur-light.png`, `# Internal build notification` peeks 2–3 px above the top border of `Blur 2`, and the blurred interior renders nearly uniform dark `#14191e` rather than an identifiable Gaussian blur smudge (visually indistinguishable from solid redaction at a glance).
  - **Qt 6 Widgets fix:** Ensure real preview blur rendering uses `FFmpeg`/`QImage` box/Gaussian blur of the source pixels so blurred text remains visually recognizable as blur (reinforcing the reversible-blur warning).

- **[risk — unverified from static renders] Item 6 / Item 11 — Missing critical visual states:**
  - No PNG shows `150%` enlarged text (2-row footer reflow and Band 1 sub-bar fallback), keyboard focus rings (`QProxyStyle` amber focus outlines on buttons, `BoundaryControl`, and `Edits` rows), `armBlur` dual-bar placement, `2+` overlapping cover lanes + `+N` chip at `58 px` filmstrip height, zoomed timeline with the `8 px` overview track, GIF/WebP popover limits, or decode/export failure recovery banners. Add these states to `putgd-ui-catalog` and test dynamic skim/drag/Esc unwinding on live X11/Wayland sessions before sign-off.

---

## 4. Concrete Remaining Findings for Design Q

### High Severity

- **[high] Item 6 / Item 1 / Item 9 — All 10 `Q/*.png` (Band 4 filmstrip) — Fixed 14-tile grid squashes 16:9 frames into distorted vertical slices:**
  - At `1440×900` (`open-dark.png`, `open-light.png`, `export-dark.png`), `14` tiles across `1386 px` at `114 px` tall yield `100×114 px` (`0.88:1` portrait ratio); at `1100×700` (`limit-compact-dark.png`), tiles compress to `76×100 px` (`0.76:1`). Widescreen terminal and editor content becomes unreadable.
  - **Qt 6 Widgets fix:** Compute tile count dynamically from `stripRect.width() / std::max(1, qRound(stripRect.height() * clipAspect))` (clamped to `[4, 24]`), matching Design P's true `16:9` proportional tiling.

- **[high] Item 4 / Item 5 / Item 12 — All 9 non-exporting `Q/*.png` (Band 5 `[System audio]`), `Q/spec.md:105` — Bright amber border misused on routine active `[System audio]`:**
  - Painting active `[System audio]` with `#E8B66D` / `#8F5B20` borders (`8.80:1` border/bg CR in dark mode) violates `visual-language.md:58-60` ("Ordinary settings do not need colored cards"), pulls attention away from the video on initial open (`Q/open-dark.png`, `Q/open-light.png`), and visually conflates a default media option with `Encrypt` (privacy) and `Catbox Over limit` (warning) in `Q/export-dark.png` and `Q/limit-compact-dark.png`.
  - **Qt 6 Widgets fix:** Paint active `[System audio]` with neutral `pal.selected` fill and `pal.borderStrong` outline (plus a crisp `audio-on` vs muted `audio-off` icon distinction), reserving amber strictly for edit handles, `Encrypt`, and warnings.

- **[high] Item 2 / Item 11 — `Q/edit-dark.png`, `Q/edit-light.png`, `Q/blur-light.png`, `Q/compact-dark.png` (Band 3 `BoundaryControl`), `Q/spec.md:78-82` — `Set` button beside timestamp field creates an accidental-overwrite trap:**
  - `[⇤ | 0:08.2 | Set]` sits immediately right of a timestamp box, strongly signaling "apply the typed timestamp" rather than "replace with current playhead time". A user who types a target time and clicks `Set` will silently clobber their typed value with the playhead position.
  - **Qt 6 Widgets fix:** Rename `Set` to `Here` (matching Design P) with accurate per-kind tooltips (`(I)`/`(O)` for Trim, `(Shift+I)`/`(Shift+O)` for Covers, none for Cuts), and render a distinct editable `QLineEdit` frame for the timestamp segment.

- **[high] Item 5 / Item 2 — `Q/open-dark.png`, `Q/edit-dark.png`, `Q/export-dark.png` (Band 5 right), `Q/spec.md:104-109` — Footer order misrepresents `Format` and `Encrypt` scopes:**
  - `[System audio] [Save a copy…] [Encrypt] [MP4 · H.264 | Destination · Sharing ▾] [Upload]` places `MP4 · H.264` *after* `Save a copy…` (implying local save ignores the format/codec choice) and puts `[Encrypt]` directly beside `[Save a copy…]` with no visual divider (implying local copies might be encrypted, when Encrypt is strictly Upload-only).
  - **Qt 6 Widgets fix:** Group local-export controls before a `1 px` vertical divider and upload-only controls after it: `[System audio] [MP4 · H.264 ▾] [Save a copy…] │ [Destination · Sharing ▾] [Encrypt] [Upload]`, both dropdown triggers opening the single `DeliveryPopover`.

- **[high] Item 5 / Item 11 — `Q/spec.md:48-49` — Priority-1 placement pill suppresses reversible-blur privacy warning during `armBlur`:**
  - `Q/spec.md:48-49` puts Placement mode (#1) ahead of Reversible-blur warning (#2) inside one Band 1 slot with no secondary slot or combined prompt, hiding the privacy warning at the exact moment a user draws a blur box.
  - **Qt 6 Widgets fix:** Keep the reversible-blur warning in Band 1 during `armBlur` while placing `Draw the blur · <span/whole recording> · [Cancel]` in Band 3 (as in Design P), or combine them explicitly per `overlay-and-review.md:590`.

- **[high] Item 10 — `Q/spec.md:19,69,103` & `Q/exporting-dark.png` — Multiple Qt/layout realism defects in spec:**
  - (a) `Q/spec.md:69` computes the `WorkbenchBar` 1-row/2-row breakpoint from current `leftHint` rather than worst-case edited clock width, risking a mid-edit `44 px` → `76 px` vertical jump of `FrameView` on the user's first trim/cut when the clock expands by `+105 px` (`· source 0:10.4`).
  - (b) `Q/spec.md:19,69` hardcodes `2×38 px` (`76 px`) instead of `2×Ui::scaled(38)`, clipping controls at `150%` text.
  - (c) `Q/spec.md:103` describes `Q/exporting-dark.png`'s `280 px` determinate `64%` bar as a `"full-width inline Ui::ActivityStrip"`, even though it is `280 px` wide (not full-width) and `Ui::ActivityStrip` (`src/ui/ActivityStrip.h`) is strictly indeterminate.
  - (d) `Q/spec.md:21,103` omits disabling `Discard…` during export, contradicting `Q/exporting-dark.png` (which dims it to `#656563`).
  - **Qt 6 Widgets fix:** Measure `worstCaseEditedLeftHint + maxInspectorWidth() + rightHint` with `2×Ui::scaled(38)` rows, implement a real determinate `QWidget` progress bar (or add `setFraction()` to `ActivityStrip`) backed by `progress.exportFraction`, label Save vs Upload explicitly (`"Saving MP4… 64%"` / `"Preparing MP4… 64%"`), and document `Discard…` disabled while exporting.

### Medium Severity

- **[medium] Item 5 / Item 6 / Item 2 — `Q/export-dark.png` (Output & destination popover), `Q/spec.md:111,115,118` — Popover header contradicts unedited state, `Over limit` looks like a button, and 64 MB Encrypt limit is hidden:**
  - Header displays `3:14.0 kept · ~416 MB` on an unedited clip, contradicting Q's own footer (`3:14.0 · ~416 MB`) and `Q/spec.md:102`. `Over limit` is drawn inside an amber rectangle right above `[Upload to Litterbox instead]`, visually reading as an interactive button and clashing with borderless `Fits` badges. Catbox's subtitle hides `Encrypt up to 64 MB` even while `Encrypt (i)` is visibly disabled/info-badged in the footer, and the advisory drops `"This clip"` from `Q/spec.md:118`.
  - **Qt 6 Widgets fix:** Omit `"kept"` when unedited (and surface resolution/fps like `1080p60`), draw `Over limit` as borderless `warning` text matching `Fits`, include `Up to 200 MB · Encrypt up to 64 MB` on Catbox's subtitle, and align spec and rendered advisory text.

- **[medium] Item 2 — `Q/open-dark.png`, `Q/open-light.png`, `Q/placing-dark.png` (Band 1 left), `Q/spec.md:43` — Icon-only `[Select]` at `1440 px` despite `>550 px` of free toolbar space:**
  - Making `Select` a bare `32×32` arrow icon beside text-labeled `Cut`, `Redact`, `Blur` breaks tool-cluster parallelism; in `Q/placing-dark.png` (when unselected/borderless), the faint cursor icon in the corner is easy to miss as a way back to Select mode.
  - **Qt 6 Widgets fix:** Show icon + `"Select"` label on wide windows (`width() >= Ui::scaled(1280)`), collapsing to `32×32` icon-only only on compact widths.

- **[medium] Item 6 — `Q/edit-light.png` & `Q/blur-light.png` (Band 4 cover bars) and `Q/export-dark.png` (Band 5 `Encrypt (i)`) — Weak light-mode bar fill and flat `Encrypt (i)` affordance:**
  - Unselected light-mode cover bars (`Blur 2` in `Q/edit-light.png`, `Redaction 1` in `Q/blur-light.png`) use `#FFFFFF` fill on `#FFFFFF` timeline background (`1.00:1` fill contrast, reading as hollow wireframe rectangles). Unavailable `Encrypt (i)` in `Q/export-dark.png` uses flat `#202020` `surface` fill and muted `#AAAAA6` text, looking closer to dead-disabled than clickable.
  - **Qt 6 Widgets fix:** Fill unselected light-mode cover bars with `pal.selected` (`#ECEBE6`), and paint unavailable-clickable `Encrypt (i)` with `pal.surfaceRaised` (`#2A2A2A`) and `pal.textSecondary` (`#C4C4BF`).

- **[medium] Item 5 / Item 2 / Item 10 — Shared defects also present in Q:**
  - Shortening `Silent preview` to `🔇 Silent` above active `[🔊 System audio]` (`Q/edit-dark.png`, `Q/blur-light.png`, `Q/compact-dark.png`); hardcoded `System audio` label without microphone/no-audio variants; `Q/limit-compact-dark.png` spec-vs-render mismatch (`"May be about 416 MB (Catbox limit: 200 MB)."` with trailing period/colon vs `Q/spec.md:50`) and `1100×700` Band 1 overflow risk when `Edits · 4 ▾` and a longer destination name appear together.
  - **Qt 6 Widgets fix:** Apply the same fixes listed under Design P above (`"Preview silent"`, dynamic audio-source label, `"May be about 416 MB · Catbox max 200 MB"`, width-driven Band 1 sub-bar fallback).

### Low Severity & Unverified Static-Render Risks

- **[low] Item 10 / Item 6 — `Q/spec.md:29,56,80` & `Q/blur-light.png`:** `Fit · 84%` vs rendered `Fit · 83%`; `Cut · 6.5 s left out` missing middot in `Q/compact-dark.png`; duplicate `↺` / `Restore` visible simultaneously when `Edits` popover is open on a cut; `blur-light.png` top-line peek and overly flat blur fill.
- **[risk — unverified from static renders] Item 6 / Item 11:** Same unrendered states as Design P (`150%` text, keyboard focus rings, `armBlur`, `2+` overlapping cover lanes + `+N`, zoomed `8 px` overview track, GIF/WebP popover, error banners, and live desktop skim/drag/Esc interaction).
