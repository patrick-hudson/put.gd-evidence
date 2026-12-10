# Concept 2: The Contact-Sheet Darkroom — Spatial 2D Moment Matrix & Temporal X-Ray Lightbox

## Core Paradigm
**The Contact-Sheet Darkroom** replaces linear playback scrubbing with a **2D Spatial Light Table** paired with a **Temporal X-Ray Lightbox**. Instead of watching a 30-second screen recording linearly through a single frame, computer-vision scene segmentation lays out the entire recording at once as **8 visual Scene Plates** in a 2×4 contact sheet—allowing you to cull dead air with a single stroke, slice In/Out margins with brass loupe brackets, and eradicate scrolling secrets across multiple plates simultaneously using one composite X-Ray projection.

---

## What This Unlocks That Today's Video Editor Can't Do

1. **Zero-Scrub Spatial Comprehension of an Entire Recording**
   In any conventional NLE, you cannot see the shape of a 30-second clip without dragging a playhead back and forth across a tiny strip. Here, the whole recording unfolds simultaneously as 8 state-change plates—idle compile stalls, editing bursts, and secret exposures are instantly recognizable in parallel.
2. **Multi-Frame Temporal X-Ray Corridor Masking**
   Secrets in terminal recordings rarely stay still: they scroll vertically up the screen over several seconds. Instead of hunting frame-by-frame to adjust keyframed boxes, selecting any flagged secret plate opens the **Temporal X-Ray Composite Stack** on the right—overlaying Plates 04, 05, and 06 in registration to reveal the entire vertical scroll corridor (`Y: 412px → 294px`, spanning `10.4s / 312 frames @ 30fps`) so you stamp **one Corridor Blackout Stencil** across all three plates in a single gesture.
3. **Side-by-Side Frame Verification Strip Before Export**
   Rather than trusting a single paused frame, the Lightbox displays three live zoomed verification crops (`Frame 414 @ 13.8s`, `Frame 552 @ 18.4s`, `Frame 720 @ 24.0s`) proving the masked corridor zeroed every character of `DEMO_TOKEN=demo-staging-ref-0000-redacted` across every scroll jump before rendering begins.

---

## How Core Editing Workflows Work

### Trim (Physical Brass In/Out Loupe Brackets on Edge Plates)
- **Plate 01 (`00:00.0 – 00:03.2`)** and **Plate 08 (`00:27.5 – 00:30.0`)** carry tactile brass **In-Point** and **Out-Point Loupe Brackets** anchored directly across their miniature preview thumbnails.
- Dragging the brass bracket inward slices away the dimmed head (`-1.4s`) and tail (`-1.1s`) slivers right inside the contact sheet, updating the final master math instantaneously.

### Cut (Grease-Pencil Culling on Idle Plates)
- Plates detected as stagnant frame-delta intervals (`Plate 03: Compile Wait • 6.3s` and `Plate 07: Reading Trace • 3.3s`) surface with subtle idle badges.
- Click a plate to strike it out with diagonal darkroom grease-pencil hatch lines (`Culled -6.3s`), or click **`Strike All Idle Plates (-9.6s)`** in the Darkroom Bar to cull every dead pause across the contact sheet in one action. Clicking a struck plate restores it nondestructively.

### Redact & Blur (Temporal X-Ray Corridor + Reversible-Blur Honesty)
- Flagged plates (`04`, `05`, `06`) glow with corner hazard tabs (`SECRET #1 • Y:412px`, `Y:348px`, `Y:294px`) and connect via luminous registration threads directly into the right-hand **Temporal X-Ray Lightbox**.
- Inside the Lightbox, an explicit **Reversible-Blur Honesty Selector** separates destructive privacy from cosmetic blur:
  - **Destructive Pixel Zero (`#000` Solid) `[Selected]`:** `✓ Cryptographically irreversible — pixels zeroed before encode.`
  - **Gaussian / Mosaic Blur:** `⚠ WARNING: Computationally reversible — unsafe for tokens/keys.`

### Export / Upload / Encrypt (Darkroom Print & Dispatch Console)
- Anchored cleanly at the bottom of the right console, the **Print & Dispatch Console** displays live cut accounting (`30.0s Raw − 9.6s Culled − 2.5s Trimmed = 17.9s Master`) and three output actions:
  - **Mint E2EE Encrypted Link:** Client-side encrypted upload with fragment key (`#k=...`).
  - **Publish Shared Link:** Expiring private/team share URL.
  - **Export Local `.mp4`:** Direct disk output with zeroed pixels baked into the master stream.

---

## Why It Feels Unforgettable on a Real 30-Second Bug Recording

After stopping a 30-second bug capture where you edited `config.toml`, stared at Cargo compiling for 6.3s, printed `env | grep DEMO` (leaking `DEMO_TOKEN=demo-staging-ref-0000-redacted`), scrolled past the backtrace twice, and paused for 3.3s reading the panic:

1. **The Contact-Sheet Darkroom** lays out all 8 scenes at once. You immediately spot Plates 03 and 07 as idle stalls and tap **`Strike All Idle Plates (-9.6s)`**—instantly crossing them out with grease-pencil hatches.
2. You slide the brass brackets on Plate 01 (`-1.4s`) and Plate 08 (`-1.1s`) to clip off cursor startup and stop-button fumble.
3. Three amber-linked plates (`04`, `05`, `06`) light up together, feeding the **Temporal X-Ray Composite Stack**. You see the token's full scroll path (`Y:412px → 294px`), lock **Destructive Pixel Zero (`#000`)** over the corridor, verify all three zoomed frame crops (`414`, `552`, `720`) show pure `#000`, and hit **`Mint E2EE Encrypted Link`**—shipping a clean **17.9-second** master in seconds without touching a playhead.
