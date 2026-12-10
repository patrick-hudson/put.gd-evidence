# Concept 2: TRACECUT — Zero-Timeline Semantic Event-Script & Command-Palette Editor

## Core Paradigm
**TRACECUT** abolishes the video timeline altogether—no horizontal filmstrip, no scrubber ruler, no circular dial. On capture stop, it compiles a 15–60 second screen recording into a **foldable, searchable Execution Trace (an editable semantic event script)** paired with a **`⌘K` Action Pipeline Omnibar** and **live optical Bézier tethers** linking OCR-recognized script tokens directly to their moving pixel masks in the synced video mirror.

![TRACECUT Dark Mode](/home/patrick/work/review-gemini-council/round5/neon/concept2-dark.png)
![TRACECUT Light Mode](/home/patrick/work/review-gemini-council/round5/neon/concept2-light.png)

---

## What This Lets a User Do That Today's Video Editor Can't

1. **Edit a Screen Recording Like Folding & Diffing Code (Zero Scrubbing):**
   Developers don't think of a bug repro as "frames 504 through 876"—they think of it as *"when I ran `cargo test`, waited 6 seconds for it to compile, hit the panic, and clicked into the browser trace."* TRACECUT parses keystrokes, window switches, pixel-delta pauses, and screen OCR into structured blocks. **Folding a block (`z`) cuts that exact span from the rendered video**, just like collapsing a function in an IDE.
2. **Grep-and-Burn Secrets Across Scrolling Frames Without Drawing a Single Box:**
   Press `/` to grep OCR-indexed screen text (or click the **`Secrets (2)`** filter). Every token that ever crossed the screen appears as an interactive line inside its event block (`DEMO_TOKEN`, `SESSION_SALT`), physically tethered by a glowing cubic Bézier curve to its live tracked row in the video mirror. Pressing **`b`** on the script line burns that exact token's moving pixel bounding box across every single frame it existed (`⚓ 396f tracked · ↑142px scroll`)—zero keyframing, zero manual lassoing.
3. **Compiler-Style Security Linting for Reversible Blur:**
   Rather than silently allowing a user to "blur out" a monospace secret and ship a reconstructable video, TRACECUT emits an inline Rust/TypeScript-style compiler diagnostic right under the blurred token (`warn[reversible-blur] · entropy leak ~78%`), complete with a one-keystroke quick-fix (`B · Burn Solid (0 bits)`) and a pre-flight **`Auto-burn 1 reversible blur on ship`** safety gate.
4. **Composable `⌘K` Keyboard Pipelines:**
   Instead of clicking through four modes and two export modals, power users can chain the entire post-recording workflow in the floating **`⌘K` Command Palette**: `✂ cut idle > 2s → ■ burn secrets → ◈ ship --e2e --ttl 24h`, then execute the whole pipeline with **`⌘↵`** without touching a mouse.

---

## How Core Workflows Operate

- **Trim (Folded Leader & Trailer Event Blocks):**
  Opening desktop-focus drift (`00.0–01.8s`) and closing stop-button movement (`28.1–30.4s`) are automatically isolated as top and bottom event blocks. Striking them with **`[`** / **`]`** (or clicking **`Restore [`** / **`Restore ]`**) collapses them into dimmed struck-through fold headers, immediately updating the GitHub-style editorial diffstat (`30.4s → 20.1s · -33.9% cut`).
- **Cut Dead Air (IDE Code-Folding Creases):**
  Any span with zero keystrokes and near-zero pixel delta (e.g., `08.4–14.6s · 0 keys · 0.02% Δpx · cargo spinner`) is grouped into an explicit idle block. Folding it (`z`, clicking the fold chevron, or running `cut idle > 2s` in `⌘K`) collapses it into a tactile diagonal-hatched crease (`✂ FOLDED DEAD AIR · 6.2s CUT`). Playback (`Play Script (Skip Folds)`) and final render seamlessly stitch across every folded crease.
- **Redact / Blur with Reversible-Blur Honesty (Tethered OCR Rows + Compiler Lint):**
  In Block 4 (`14.6–21.2s · STDERR + .ENV DUMP`), TRACECUT surfaces both detected environment lines directly in the trace:
  - `DEMO_TOKEN=demo-staging-ref-0000-redacted` is upgraded to **`■ ZERO-FILL · 0 BITS`**, connected via a solid emerald optical tether to its opaque carbon-hatch burn box in the live mirror (`⚓ 396f tracked · ↑142px`).
  - `SESSION_SALT=dev-local-salt-9921-test` currently uses a `5px` cosmetic Gaussian blur, connected via a dashed amber tether and flagged by an inline **`warn[reversible-blur]`** compiler diagnostic explaining that monospace glyph widths remain ~78% recoverable via font-matching. One tap of **`B · Burn Solid`** (or leaving **`✓ Auto-burn 1 reversible blur on ship`** checked in the manifest) destroys the pixels cleanly before encode.
- **Export / Upload / Encrypt (Editorial Diffstat & 4-Step Zero-Knowledge Pipeline):**
  Beneath the Live Tethered Mirror sits a calm **Output Diffstat & Vault Manifest** showing the exact kept/folded/trimmed ratio (`20.1s kept · 6.2s dead-air fold · 4.1s leader/trailer trim · ~3.8 MB`), a 3-way destination selector (**`Save Local Copy`**, **`Private Link`**, **`Encrypted Link`**), TTL chips (`1h` / **`24h`** / `7d` / `1-view`), and an explicit 4-step cryptographic proof strip:
  **`1. Burn pixels → 2. AES-256-GCM → 3. Ciphertext upload → 4. #key local-only`**, making the zero-knowledge security boundary visible before a single byte leaves the machine.

---

## Why It Feels Unforgettable on a Real 30-Second Debugging Clip

Take the exact same `30.4s` recording of a developer debugging `auth::token_refresh::handles_clock_skew` when `.env.local` prints in the terminal:

1. **Instant Orientation Without Watching Playback:** The moment recording stops, TRACECUT hands the developer a 6-block structured trace they can *read in two seconds flat*—skipping straight past the compile wait and directly spotting `2 OCR SECRETS` in Block 4.
2. **Tactile Spatial Proof Without Leaving the Keyboard:** Moving the cursor with `j/k` onto Block 4 syncs the right-hand Live Mirror to `16.42s`, illuminating two sweeping Bézier optical tethers from the script's token lines straight to the live pixels on screen—proving at a glance that both scrolling secrets are tightly tracked.
3. **Honest Security Like a Trusted Compiler:** Seeing `warn[reversible-blur]` formatted with the same rigor as `rustc` instantly snaps a developer out of the "blur is good enough" illusion; pressing `b` (or trusting the checked pre-flight auto-burn gate) turns the dashed amber tether into a locked emerald pixel-burn.
4. **Two-Second Ship:** Hitting `⌘K` → `Run Pipeline ⌘↵` executes `cut idle > 2s → burn secrets → ship --e2e --ttl 24h` in one atomic burst, putting a zero-knowledge encrypted link onto the clipboard before their hands even leave the home row.
