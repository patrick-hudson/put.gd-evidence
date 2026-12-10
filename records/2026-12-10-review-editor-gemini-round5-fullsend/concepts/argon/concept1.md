# Concept 1: ChronoLens — The Elastic Event-Beat Spine & Orbital Redaction Loupe

## Core Paradigm
**ChronoLens** eliminates the five-band NLE and horizontal timeline completely. The recorded screen fills the entire `1440×900` stage edge-to-edge while an **Elastic Vertical Event-Beat Spine** on the left folds time by *semantic activity* rather than uniform seconds, and an **Orbital Redaction Loupe** mounts directly onto tracked on-screen secrets so you scrub, verify scroll-lock, and obliterate tokens without ever taking your eyes off the pixels.

---

## What This Unlocks That Today's Video Editor Can't Do

1. **Semantic Elastic Time instead of Dead-Pixel Scrubbing**
   Today's NLE treats 9.4 seconds of staring at a `Compiling...` spinner identically to 9.4 seconds of frantic debugging—forcing you to hunt through a flat ruler for silent gaps. ChronoLens compresses zero-delta intervals into perforated **Dead-Air Capsules** on the vertical spine and expands active bursts, letting you read the entire 30-second narrative in one vertical glance.
2. **Scroll-Locked OCR Secret Tracking with Orbital Exposure Arcs**
   In a horizontal NLE, placing a static blur box over a terminal line fails the instant you scroll up—exposing the raw token three frames later. ChronoLens locks the redaction stencil to the recognized text line (`DEMO_TOKEN=demo-staging-ref-0000-redacted`), automatically interpolates every scroll jump (`342 frames • 3 Y-offset shifts`), and renders the token's exact on-screen lifespan (`00:17.4 – 00:23.1`) as an amber **Temporal Exposure Arc** around the circular lens.
3. **Eyes-Locked 360° Micro-Scrubbing Right Over the Target**
   Dragging a bottom playhead forces your eyes back and forth between the timeline and the video frame. Rotating around the **Orbital Loupe** scrubs `±2.0s` frame-by-frame (`Frame 1165 @ 19.42s`) directly around the redacted text, so verifying that zero unmasked edge pixels leak takes one wrist motion.

---

## How Core Editing Workflows Work

### Trim (Spring-Loaded Head & Tail Accordion Pleats)
- The start (`00:00.0 – 00:02.4`) and end (`00:28.8 – 00:30.0`) of the recording appear as compressed **accordion pleats** capping the top and bottom of the vertical Event-Beat Spine.
- Drag the pleat latch down or up—or click to snap to the first/last detected input beat—to fold away "hitting record" and "reaching for stop" fluff without cluttering the stage.

### Cut (Perforated Dead-Air Capsules & One-Click Collapse)
- Computer-vision frame-delta + input telemetry groups idle stretches into perforated capsules (e.g., **Beat 2: Dead-Air Compile Pause • 9.4s idle**).
- Click **`✂ Cut 9.4s Pause`** directly inside the capsule to collapse it into a thin stitched seam (`-9.4s`), or hit **`⚡ Collapse All Dead Air (-11.2s)`** at the top of the spine to strip every silent pause across the clip simultaneously. Clicking any seam unfolds it immediately.

### Redact & Blur (Content-Locked Stencil + Reversible-Blur Honesty)
- Automatic on-device OCR flags sensitive patterns in the spine (**Beat 3: Terminal Panic & Env Dump • `⚠ 1 Token Tracked`**) or lets you lasso any element directly on the stage.
- Mounting the **Orbital Redaction Loupe** displays an attached **Honesty Satellite** that forces an informed security choice before encoding:
  - **Solid Zero-Fill `[Default Selected]`:** `IRREVERSIBLE • 0% Recoverable — Pixel values overwritten with #000 prior to encode.`
  - **Gaussian Blur:** `⚠ REVERSIBLE • Deconvolution & multi-frame super-resolution risk — cosmetic use only.`
- A live scroll-shift tracker chip inside the loupe confirms coverage across every vertical scroll event before export.

### Export / Upload / Encrypt (Floating Glass Dispatch Pod)
- Anchored cleanly in the bottom-right corner over an empty region of the stage, the **Dispatch Pod** displays live final cut telemetry (`30.0s → 18.2s Final • -11.8s Cut • 1 Secret Zeroed`) and three tactile actions:
  - **Encrypt & Upload (`E2EE #key`):** Client-side authenticated encryption before upload; key stays in URL fragment (`#k=...`).
  - **Upload Shared Link:** Standard private/shareable link upload.
  - **Save Local `.mp4`:** Direct local render with zeroed pixels baked in.

---

## Why It Feels Unforgettable on a Real 30-Second Bug Recording

Imagine recording a 30-second Rust debugging clip: you tweak `auth_client.rs`, wait **9.4 seconds** while Cargo compiles, run `cargo test` with `env | grep DEMO` printed in stdout—accidentally exposing `export DEMO_TOKEN=demo-staging-ref-0000-redacted`—then scroll past the stack trace three times before stopping the recording.

1. The instant recording stops, **ChronoLens** opens directly onto your crisp full-screen desktop capture—no miniature preview boxed inside grey panels.
2. You glance down the left **Event-Beat Spine**, tap **`⚡ Collapse All Dead Air`** to snip out the 9.4s compile stall and head/tail fumbling in one click, cutting 30.0s down to a tight 18.2s.
3. Beat 3 pulses amber (`⚠ 1 Token Tracked`). You click it: the **Orbital Loupe** snaps onto `DEMO_TOKEN=...` in the terminal, shows the amber exposure arc spanning `17.4s → 23.1s`, confirms **`Scroll-Locked • 342 frames • 3 Y-shifts`**, and zeroes the pixels irreversibly.
4. One subtle turn of the orbital dial confirms not a single scrolled frame peeks outside the mask; one click on **`Encrypt & Upload`** ships a tight, secret-free 18.2-second repro link in under five seconds.
