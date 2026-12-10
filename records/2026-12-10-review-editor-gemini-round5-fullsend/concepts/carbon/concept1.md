# Concept 1: FOLDLINE — The Zero-Playhead Spatial Contact Sheet

**Core Paradigm:** **FOLDLINE** abolishes the single-frame video player and linear timeline bar, unfolding a 15–60 second screen recording onto an architectural **2D Bento Lighttable** where every meaningful action beat lives simultaneously on screen, dead air collapses into physical **accordion paper pleats**, and leaked secrets are linked across panels by a continuous **optical exposure thread**. You review, cut, verify zero-frame secret leakage, and ship an encrypted clip in under four seconds—without ever pressing Play.

---

## What FOLDLINE Lets You Do That Today's Video Editor Can't

1. **See all 32 seconds at once—weighted by action density, not wasted clock time.**
   A traditional video editor hides 99.9% of a recording behind a 1-millisecond playhead while giving a 7.3-second network stall the exact same linear width as 7.3 seconds of furious debugging. FOLDLINE slices the recording by optical-flow + input-cadence boundaries into **5–7 high-resolution Bento Action Panels** (each looping its short micro-beat silently on hover) arranged like an architectural contact sheet, so your eyes take in the entire narrative arc in one glance.
2. **Prove zero-frame secret leakage across terminal scrolling without scrubbing.**
   In a conventional NLE, covering a secret at `14.1s` tells you nothing about whether that line scrolled up 140 pixels at `18.4s` or flashed back during an Alt-Tab at `23.5s`—you have to scrub frame-by-frame in fear. FOLDLINE runs local, ephemeral `putgd-ocr` keyframe matching across every panel and draws a glowing **Cross-Panel Exposure Thread** linking every tile where `DEMO_TOKEN` exists, automatically tracking its scrolled coordinates and proving visually across the entire board that **0 frames remain exposed**.
3. **Collapse every stall in the recording with a single origami fold.**
   Idle pauses (hunting for a window, waiting on a spinner, waiting on `cargo test` compilation) never take up panel real estate; they pre-crease into vertical **3D Accordion Pleats** between action panels. One tap tears or folds every stall over `1.2s` across the entire clip simultaneously.

---

## How Every Core Workflow Operates

### 1. Trim (Perforated Head & Tail Ticket Stubs)
* Screen recordings almost always begin with 1–2 seconds of window setup and end with cursor drift toward the Stop button.
* FOLDLINE detects pre-first-input and post-last-event tails and renders them as **perforated, pre-folded ticket stubs** (`00.0–02.1s Head Stub` and `30.6–32.4s Tail Stub`) tucked outside the first and last panels.
* Dragging a panel's outer brass deckle edge adjusts the exact entry/exit frame with a live two-up boundary loupe; clicking a folded stub unfolds it back into the cut if you want the lead-in back.

### 2. Cut Dead Air (Accordion Origami Pleats)
* Any span where pixel delta and input cadence drop below threshold (e.g., a `7.3s` HTTP timeout spinner between `curl` and the `502` dump, or a `1.9s` compiler pause) stands as a **pleated vertical crease** between adjacent Bento panels.
* **Three tactile states per pleat:**
  * **Folded Shut (`✂ −7.3s excised`):** Compressed to a narrow 44px origami ridge with a crisp jump-cut stitch.
  * **20× Micro-Bridge (`⏩ 0.35s`):** Compresses the wait into a brisk time-lapse flash so viewers still perceive that a wait occurred without sitting through 7 seconds of dead air.
  * **Unfolded:** Restores real time.
* To split or excise an arbitrary mistake inside an active panel (like a typo), swipe vertically across the panel's sub-beat ticks like scoring paper with a bone folder—the mistake folds inward into a new pleat.

### 3. Redact & Blur — With Reversible-Blur Honesty
* Selecting any text token or region inside *any* panel (or clicking a `putgd-ocr` detected candidate chip) spawns an **Exposure Thread** that snakes across every panel where those glyphs or pixels appear, locking a motion-tracked bounding box over the target's exact coordinates in each beat (including `±3 frames` of safety pre/post padding).
* Panel inspection includes an **Author Peel-Back Loupe** so you can verify what lies underneath locally before burning.
* **Explicit Cryptographic vs. Cosmetic Honesty:** The floating **Exposure Thread Verifier** refuses to pretend blur equals redaction:
  * **`SOLID PIXEL BURN` (Default for text/tokens · Emerald Shield):** Destroys underlying YUV macroblocks to solid `#000000` prior to encoding (`0 bits recoverable`). Required whenever `putgd-ocr` detects monospace/credential-shaped text under the mask.
  * **`GAUSSIAN BLUR` (24px · Explicit Amber Honesty Warning):** Clearly labeled *"Cosmetic only — high-contrast monospace glyphs can be reconstructed via deconvolution. Never use for tokens or keys."* Intended strictly for softening non-secret background clutter or avatars.

### 4. Export, Upload & Client-Side Encrypted Sharing
* Resting in the bottom-right margin of the lighttable (never a full-width footer band) is the **Seal & Dispatch Capsule**, displaying live folded telemetry (`32.4s raw → 19.3s cut · −40% · 3.4 MB · 1 Thread Verified`).
* Three one-click targets:
  1. **Save Local Copy** (`.mp4` / `.webm` directly to disk, zero network).
  2. **Shared Link** (standard `put.gd` URL copied to clipboard on upload).
  3. **Zero-Knowledge Encrypted Link** (`AES-256-GCM` encrypted locally before a single byte leaves the machine; the decryption key lives strictly in the URL `#fragment` and is never transmitted to the server). If an unredacted exposure candidate remains open, a non-blocking **Pre-Flight Amber Interlock** highlights the panel thread before upload starts.

---

## Why It Feels Unforgettable on a Real 30-Second Bug Recording

Imagine you just recorded 32.4 seconds reproducing a `502 Bad Gateway` bug: you ran `curl`, waited 7.3 seconds on a stalled upstream worker, dumped headers that accidentally printed `DEMO_TOKEN=demo-staging-ref-0000-redacted`, split-screened VS Code `sync_worker.rs` while the terminal scrolled that token toward the top corner, and ran `cargo test` to capture the panic trace.

The instant you hit **Stop**, FOLDLINE opens—and **the edit is already 80% visible in front of you**:
* The 2.1s startup fumble and 1.8s stop-button reach are already tucked back as perforated stubs.
* The agonizing 7.3s spinner wait is already creased into a crisp vertical paper fold between Panel 1 and Panel 2.
* Most magically, a glowing crimson-amber **Exposure Thread** arcs gracefully from `Panel 02` (Row 1) down into `Panel 03` and `Panel 04` (Row 2), showing you *immediately* that even after you opened VS Code and scrolled the terminal, `DEMO_TOKEN` lingered in the upper-left split for another 6.3 seconds!
* One click on **`Solid Pixel Burn`** snaps an irreversible obsidian censor bar across all three panels simultaneously; one click on **`Burn & Copy Encrypted Link`** ships a tight, leak-free 19.3-second proof clip before a traditional video editor's timeline would have finished generating waveform thumbnails.
