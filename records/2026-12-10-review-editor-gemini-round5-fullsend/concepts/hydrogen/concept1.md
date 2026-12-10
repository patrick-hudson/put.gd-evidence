# Concept 1: BEATMAP — Spatial Moment-Constellation & Command Canvas

## Core Paradigm
**BEATMAP replaces the linear NLE timeline entirely with a 2D zoomable spatial light-table of semantic screen moments.** A GPU change-detector segments a 15–60 second recording into distinct visual Beats connected by Bezier time-ribbons, automatically folding dead air into one-click accordion bridges while floating your active Beat as a zoomed, direct-manipulation redaction artboard driven by a `⌘K` command palette.

---

## What This Lets a User Do That Today's Video Editor Can't

1. **Read a 30-second video like a storyboard in 0.5 seconds—zero scrubbing required.** Instead of hiding 95% of frames behind a single viewport and forcing frame-by-frame guessing along a tiny filmstrip, every visual state transition (`01 auth.rs edit` → `02 cargo test fail` → `03 .env + curl 500` → `04 DevTools fix`) sits visible simultaneously on a spatial canvas.
2. **Collapse dead air structurally instead of hunting silence manually.** Static pauses (waiting on builds, cursor hesitation, trailing silence before hitting Stop) don't waste equal pixels on a uniform time ruler—they physically pinch down into compact accordion fold-bridges (`✂ -5.6s idle · cargo build`) that can be snipped in one click (`⚡ Snip 2 idle gaps (-9.4s)`) or unfolded to inspect.
3. **Beat-scoped secret redaction that never leaks a stray boundary frame.** A secret detector scans local frames in-memory and flags which Moment contains a secret pattern (`DEMO_TOKEN`). Applying **Redact** binds the cover to the *entire Beat* (`13.5s–21.8s`) where that terminal block is visible—eliminating the #1 video-redaction failure mode where a cover starts two frames too late or ends early.
4. **Edit at typing speed via a Command-Palette-First (`⌘K`) workflow.** Developers can ship an edit without touching a timeline: press `⌘K` and type `snip idle > 1.5s`, `redact token`, `trim tail`, `strip audio`, or `encrypt`, seeing the Bezier graph and net duration (`31.4s → 22.0s`) reflow live.

---

## Core Workflows in This Paradigm

### Trim
- **Head/Tail Flow Caps:** The start of Beat 01 and the end of the final Beat carry draggable trim latches directly on the spatial wire (`⇥ -3.8s tail trimmed · 27.6–31.4s`).
- Dragging a Beat's entry/exit port or hitting `I` / `O` inside the zoomed Hero Artboard slides the port along the Beat's micro-rail and immediately dims the excluded tail node into a ghost cap.

### Cut (Dead Air & Unwanted Spans)
- **Auto-Folded Idle Bridges:** Any span with minimal pixel delta and zero input events automatically renders as an accordion-pleated bridge on the Bezier wire (`✂ -5.6s idle · 04.2–09.8s`). Clicking the scissor pill toggles that bridge cut vs restored non-destructively.
- **Manual Wire Slicing:** Clicking any point on a Bezier ribbon or pressing `C` inside the zoomed Artboard splits a Beat into two connected nodes with an excised gap bridge between them; clicking the `▶ Seam` anchor on a wire plays a seamless 2-second cross-cut check.

### Redact & Blur (with Reversible-Blur Honesty)
- **Scene-Aware Cover Placement:** Clicking a Beat zooms it into the Hero Artboard (`~900×610px`). Draw directly on the crisp recorded pixels with `[■ Redact]` or `[◐ Blur]`.
- **Two-Mode Integrity:**
  - **Redact** paints an irreversible solid mask and defaults to spanning the entire Beat where the window/terminal region persists.
  - **Blur** renders an adjustable Gaussian lens (`2–64 px`) with 8 corner/edge handles and boundary jump buttons (`⏮ 15.1s`, `⏭ 21.8s`). **Whenever Blur is armed or selected, an un-dismissible inline warning banner attaches directly to the cover capsule:** *"⚠ Blur is reversible on text & tokens — use Redact for secrets"* alongside a one-click **`[Convert to Redact]`** button.

### Export, Upload & Client-Side Encryption
- **Floating Privacy & Ship Dock (Bottom-Right):** Keeps every output decision visible without competing with editing:
  - Shows **Format & Audio** (`MP4 · H.265`, `🔇 Audio Stripped`), **Live Size Transformation** (`12.4 MB / 100 MB limit`), and **Destination + Privacy Mode** (`Project archive · Shared link`).
  - **Client-Side E2E Encryption Toggle (`🔒`):** Encrypts the rendered artifact locally (`AES-256-GCM`) before bytes ever leave the machine, refusing cleanly with size/destination guidance if an unencrypted-only destination or split limit applies.
  - **Private-Until-Upload Guarantee:** Nothing uploads automatically; `[ Save a copy… ]` keeps the canvas open, while `[ ↑ Upload Encrypted ]` (`Ctrl+Enter`) ships only on explicit trigger.

---

## Why It Feels Unforgettable on a Real 30-Second Bug Recording

Imagine a developer finishing a **31.4-second** recording reproducing a staging `500` error:
1. They hit Stop. Within **150 ms**, BEATMAP lays out their 31 seconds as **4 crisp visual scenes + 2 collapsed idle bridges**. Instantly they see: *"Oh—5.6 seconds was just `cargo build` spinning, and 3.8 seconds at the end was me finding the Stop button."*
2. One click on `⚡ Snip 2 idle gaps (-9.4s)` snaps the recording to a punchy **22.0 seconds**—zero tedious scrubbing.
3. A subtle badge on **Beat 03** reads `⚠ 1 secret auto-flagged`. They click Beat 03; it expands into the Hero Artboard. `DEMO_TOKEN` is already highlighted for whole-beat redaction (1 click locks it solid black for the entire `13.5–21.8s` Beat), and they add a `24 px` blur lens over `staging.internal:8443`, immediately seeing the honest reversible-blur warning anchored to that box.
4. They toggle `🔒 Client-Side E2E Encrypted`, verify `12.4 MB` fits the shared archive, and hit `Ctrl+Enter`. Total review-to-encrypted-share time: **under 12 seconds**.
