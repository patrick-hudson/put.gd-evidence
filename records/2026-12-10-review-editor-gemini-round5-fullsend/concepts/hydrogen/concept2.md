# Concept 2: CYCLOTRON — Full-Bleed Darkroom Stage & Polar Radial Chronometer

## Core Paradigm
**CYCLOTRON eliminates every horizontal timeline, sidebar, and multi-band chrome to give the recorded screen 96% of the viewport as a full-bleed optical darkroom, controlled by a translucent 360° Polar Chronometer and laser-tethered on-frame redaction lenses.** Time runs clockwise around a precision three-ring instrument whose outer seismograph exposes dead air as flat silent arcs, whose middle track excises cuts as literal pie wedges, and whose inner arcs fire optical sightlines straight to the active redaction or blur box on screen.

---

## What This Lets a User Do That Today's Video Editor Can't

1. **Inspect your 15–60s screen recording at near-1:1 native pixel fidelity without hiding UI.** Because three concentric tracks (motion seismograph, trim/cut wedges, and cover arcs) fold into a single `338 px` circular corner instrument, there is no bottom filmstrip or side inspector stealing screen real estate—every tiny terminal glyph and compiler line remains razor-sharp.
2. **Analog Dual-Radius Gear Scrubbing ("Vernier Dial Physics").** On a flat horizontal timeline, scrubbing one single frame of a 60-second clip requires impossible sub-pixel mouse accuracy. On CYCLOTRON's radial dial, distance from the hub continuously scales the gear ratio: dragging near the inner hub sweeps 5 seconds per twitch; pulling the cursor outward past the outer vernier ring shifts smoothly into **1-frame-per-3° micro-scrubbing** in one continuous motion.
3. **Verify loop closure at 12 o'clock.** Short screen captures exported as GIF/WebP/video loops live or die by their end-to-start jump—which horizontal timelines separate by 1,300 pixels. On CYCLOTRON, `OUT (27.6s)` and `IN (00.0s)` meet face-to-face at 12 o'clock across a clickable `⟲ Seam` bridge, letting you check loop continuity in one glance.
4. **Zero-eye-darting optical tethering.** Hovering or selecting a Redact or Blur box on the video lights up its matching inner-ring arc on the Polar Cyclotron and draws an optical sightline directly between time-on-dial and pixels-on-screen.

---

## Core Workflows in This Paradigm

### Trim
- **12-O'Clock Calipers:** Two opposing metallic calipers (`IN` and `OUT`) sit directly on the Polar Cyclotron's main ring. Dragging `OUT` counter-clockwise to `27.6s` dims the excluded `27.6–31.4s` tail sector right before 12 o'clock and displays `-3.8s` directly on the dimmed arc.
- Keyboard `I` / `O` snaps the nearest caliper to the current playhead angle immediately.

### Cut (Dead Air & Pie-Wedge Excision)
- **Seismograph Dead-Air Detection:** The outer telemetry ring draws 120 radial activity needles for mouse clicks, typing bursts, and pixel velocity. Quiet static intervals (`10.6–16.2s`) show immediately as completely flat, spike-free gaps.
- **One-Click Quiet-Arc Excision or Drag Slice:** Clicking `⚡ Snip Quiet` or dragging across any quiet arc on the dial carves out a darkened, hatched **pie-wedge cut (`-5.6s CUT`)** bounded by sharp cut calipers. Playback and export skip every excised wedge smoothly; clicking any wedge restores it non-destructively.

### Redact & Blur (with Reversible-Blur Honesty)
- **Direct-On-Frame Optical Lenses:** Armed from the floating top-right tool capsule (`[■ Redact]` or `[◐ Blur]`), you drag directly over the full-bleed desktop pixels.
- **Laser-Tethered Timing:** Every cover registers as a solid (`■`) or hatched (`◐`) arc on the Cyclotron's inner ring, tethered by a live sightline ray to its 8-handle bounding box on screen. Boundary nudge pills (`⏮ 05.0s` / `⏭ 10.6s`) jump right to the cover's first and last frames.
- **Reversible-Blur Honesty:** Whenever a Blur lens (`2–64 px`) is armed or selected, its floating on-frame capsule renders the live blurred pixels inside the reticle and permanently displays an un-collapsible warning bar: *"⚠ Blur may be reversible on text — Redact recommended"* beside a one-click **`[Switch to Redact]`** conversion button.

### Export, Upload & Client-Side Encryption
- **Tactile Hardware Shutter Pod (Bottom-Right):** A compact anodized control pod houses format/audio (`MP4 · H.265 · Audio Off · 11.8 MB`), destination & client-side E2E encryption (`E2E Encrypted · Shared`), `[ Save Copy ]` (keeps the darkroom open), and the tactile **`[ ● Upload ]`** (`Ctrl+Enter`) shutter. Nothing ever leaves local storage until Upload is triggered.

---

## Why It Feels Unforgettable on a Real 30-Second Bug Recording

Imagine stopping a **31.4-second** recording of a staging auth crash:
1. The darkroom opens instantly with **your own terminal and Rust editor filling the entire screen**—no cramped preview box, no wall of forms.
2. Glancing at the Polar Cyclotron's outer ring, two completely smooth, needle-free arcs jump out immediately (`10.6–16.2s` cargo build wait and `27.6–31.4s` trailing pause). One tap on `⚡ Snip Quiet` carves the quiet arc out—your net loop drops to `22.0s`.
3. You drag a **Redact** bar over `DEMO_TOKEN` (`03.2–10.6s`), then sweep outward on the dial past the vernier halo for silky 1-frame stepping to verify the exact millisecond the `.env` line scrolled into view. You test a `24 px` **Blur** lens over the staging hostname (`05.0–10.6s`), immediately see the honest reversibility warning fused directly below the blurred text, and verify via the glowing optical sightline that its inner arc ties directly to `05.0–10.6s` on the dial.
4. Toggle `E2E Encrypted` on the shutter pod and hit `Ctrl+Enter`. It feels less like operating software and more like working a precision Leica rangefinder in a darkroom.
