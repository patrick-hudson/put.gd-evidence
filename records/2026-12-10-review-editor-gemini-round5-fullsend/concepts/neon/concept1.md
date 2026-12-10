# Concept 1: VERNIER — Full-Bleed Optical Stage & 360° Radial Chronograph

## Core Paradigm
**VERNIER** turns `ReviewWindow` into a 100% edge-to-edge GPU cinema stage with zero chrome bars, zero sidebars, and no horizontal timeline. The entire 15–60 second recording wraps around a single floating **360° Swiss Radial Chronograph bezel**—combining physical watchmaker ergonomics, radial vernier scrub gearing, centrifugal dead-air ejection, and material-honest shader redactions directly on the live video pixels.

![VERNIER Dark Mode](/home/patrick/work/review-gemini-council/round5/neon/concept1-dark.png)
![VERNIER Light Mode](/home/patrick/work/review-gemini-council/round5/neon/concept1-light.png)

---

## What This Lets a User Do That Today's Video Editor Can't

1. **Variable-Gear Vernier Scrubbing Without Zooming In/Out:**
   On a 1D horizontal bar, hunting for the exact 1/60s frame where a terminal scrolled a token into view forces awkward pinch-zooming and horizontal panning. On VERNIER's 360° dial, **radial distance IS the gear ratio**: drag the playhead along the inner track (`1×`) for rapid sweeping, or pull your pointer outward onto the dashed **`0.1× VERNIER`** outer ring to gear down smoothly to single-frame (`16.7ms`) precision in one continuous gesture.
2. **Centrifugal Dead-Air Ejection:**
   Instead of splitting a clip twice, selecting the middle slice, hitting Delete, and rippling tracks together, auto-detected stillness spans appear as distinct amber pie-wedges on the ring. **Flick a dead-air wedge radially outward off the dial** to eject it; the gap instantly bridges with an auto-stitched jump-cut (`-6.2s`), while the ejected wedge stays hovering just outside the rim so a single inward flick restores it.
3. **Instant 360° Visual Radar of Activity & Leaked Secrets:**
   Because a 15–60 second clip naturally maps to a single stopwatch revolution (`1 rev = 30.4s`), two concentric inner signal rings give instant peripheral sight across the whole clip without playing a second: an **Activity Radar Ring** (keystroke/scroll bursts vs flatline idle gaps) and a glowing vermilion **Secret Hazard Arc** (`14.6–21.2s`) pinning every frame where OCR spotted a credential-like value.
4. **Material-Honest GPU Redaction Masks That Follow Scrolling Text:**
   Redaction masks aren't dumb static rectangles bolted to screen coordinates—they lock onto text tokens via optical-flow + OCR (`⚓ OCR-LOCKED 14.6–21.2s · ↑142px`) so they ride upward automatically as terminal output scrolls. Better yet, the **material physics of the shader itself enforces reversible-blur honesty**: a true redaction turns into an opaque, zero-bit matte carbon block, whereas a Gaussian blur visibly displays smeared glyph silhouettes wrapped in an amber optical-diffraction warning (`~78% RECOVERABLE`) with an inline one-tap upgrade to Zero-Fill.

---

## How Core Workflows Operate

- **Trim (Machined Brass Caliper Jaws):**
  Two physical brass caliper jaws (`IN 01.8s` and `OUT 28.1s`) grip the outer chronograph bezel. Sliding them radially around the rim shutters the excluded leader and trailer arcs behind diagonal metallic hatching—visually removing the desktop-focus fumble and stop-button drift without resizing the stage.
- **Cut Dead Air (Radial Wedge Ejection):**
  VERNIER analyzes pixel delta and input cadence immediately on capture stop, carving multi-second freezes (like a 6.2s `cargo test` compile spinner) into separable arc wedges. A single outward radial flick ejects the wedge into an outer holding orbit; playback and export skip straight across the dashed bridge curve, updating the center hub live (`NET 20.1s · -10.3s`).
- **Redact / Blur with Reversible-Blur Honesty (Direct-on-Stage Shaders):**
  Press `X` (**X-Ray Secrets**) or `B` (**Lasso Burn**) directly over the full-bleed video—no tool drawer needed.
  - **Zero-Fill (`■ ZERO-FILL · 0 BITS`):** Destroys source pixels prior to encode with an opaque carbon-hatch pattern (`0` recoverable bits) and locks onto the token across scrolled frames (`↑142px`).
  - **Frost Blur (`▲ COSMETIC BLUR · NOT REDACTED`):** Explicitly separates aesthetics from security. Leaving a detected secret like `SESSION_SALT=dev-local-salt-9921-test` on Gaussian blur attaches an unmistakable **Reversible-Blur Honesty Check** directly beneath the region—quantifying deconvolution/font-matching leak risk (`~78%`), displaying a live entropy meter, flagging `▲ 1 blur risk` in both the top viewfinder pill and bottom Vault Capsule, and offering a single-click **`Upgrade → Zero-Fill ⏎`** action.
- **Export / Upload / Encrypt (Floating Vault-Shutter Capsule):**
  A compact machined hardware capsule floats in the lower-left safe zone with a tactile 3-stop detent switch: **`Save Copy`** (local MP4/WebM), **`Private Link`** (unlisted put.gd URL), or **`E2E Vault`** (client-side `AES-256-GCM` encryption with `#key local-only` kept exclusively in the URL fragment, configurable `TTL 24h`, live size estimate `3.9 MB`). Pressing **`Seal & Copy Link ⌘↵`** burns all redactions into pixels locally, encrypts before upload, and puts the shareable zero-knowledge URL on the clipboard.

---

## Why It Feels Unforgettable on a Real 30-Second Debugging Clip

Picture a developer who just hit Stop after a `30.4s` recording reproducing an `auth-sync` clock-skew panic (`src/auth/token_refresh.rs:84`) and flashing `.env.local` in their terminal:

1. **Second 0:** The window opens directly onto their crisp, full-size code and terminal—not shrunk to a postage stamp inside five toolbars. In one glance at the lower-right Chronograph, they see the 6.2s `cargo` compile pause already segmented as an amber wedge, and a vermilion **Secret Hazard Arc** glowing between `14.6s` and `21.2s`.
2. **Second 3:** One flick outward ejects the `6.2s` dead-air wedge; two quick nudges of the brass calipers shave `1.8s` off the start and `2.3s` off the stop-button tail (`30.4s → 20.1s`).
3. **Second 6:** Tapping the vermilion hazard pin snaps the playhead straight to `16.42s`. `DEMO_TOKEN=demo-staging-ref-0000-redacted` is already OCR-locked and pixel-burned across all `142px` of terminal scroll. Right beneath it, they had casually applied a frosted blur to `SESSION_SALT=dev-local-salt-9921-test`—and VERNIER immediately calls them out with `REVERSIBLE-BLUR HONESTY CHECK · ~78% RECOVERABLE`, saving them from a real credential leak with a single tap of **`Upgrade → Zero-Fill`**.
4. **Second 10:** Toggle to **`E2E Vault`**, press **`⌘↵`**, paste the zero-knowledge link into the GitHub issue, and get right back to fixing the bug.
