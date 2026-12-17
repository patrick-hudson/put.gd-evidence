# Firefox picture redraws and scrolling back on Mint

December 17, 2026. [Issue #1558](https://github.com/patrick-hudson/put.gd-desktop/issues/1558),
[code #2692](https://github.com/patrick-hudson/put.gd-desktop/pull/2692),
[design #2693](https://github.com/patrick-hudson/put.gd-desktop/pull/2693).

The 20-row redraw now reaches all 1,022 rows. Two offset controls show
why guessing can put the picture one row out. Other Firefox redraws can
still end a capture early. A separate wrong recovery on repeated content is tracked in
[#1847](https://github.com/patrick-hudson/put.gd-desktop/issues/1847). The measurements below distinguish a correct prefix from
complete coverage.

## Method

Physical m74, Linux Mint 22.3, Cinnamon 6.6.9 X11, Firefox 162.0.1.
The desktop stayed visible on the lab wall. Fresh profiles, owned local
pages and XTest wheel input with window, PID and focus checks. The
production recording helper ran in manual mode through the capture
driver. Runtime socket lengths were checked before launch. No uploads.

- a runs used nightly 204c00197f498de2e1e62abfb03aff54eb8ce74e.
  The first archive build lacked revision metadata. The corrected dev
  build supplied the git identity before any live run.
- n runs used d854177a7e600b2f37910d78f83a9ae2d5e4441f at native rate.
  The dev scroll_tracker_contract passed on Mint in 22.91 s.
- b, u, r, deep and burst runs used the same tracker with a lab-only 30 fps request
  on the live X11 source. The contract passed in 23.17 s. This change
  to the recording helper is outside the PR. Source fps is delivered
  rate. Read fps is processed frames per second. Replays below use
  sampled frames and have no implied live frame rate.

The 704-pixel-wide selection was 342 rows tall for short and 840 for
the rest. An independent X11 sampler read a row counter outside the
selection. The tracker had no access to that counter, DOM, scroll
position, wheel schedule or hint. Checked counts non-skipped frames
whose debug checksum sampled every 16th row mapped to one observed
position. Checksums can collide and the samplers run independently.
Unmatched counts saved RGB pixels that were never seen at that same
document coordinate in any sampled rendering. This allows different
renderings of an overlap. Expected height is the furthest observed
offset plus selection height. These are manual stops and do not certify
automatic detection of the page end.

## Live controlled steps

These pages replayed synthetic Firefox renderings in response to wheel
events. Short used the picture alone. Anchor included unchanged detail.
Fast moved 595 rows over a diagram below a paragraph. Gap and alt used
267 and 268 rows respectively. Turn and altturn repeated those moves,
then went back two steps before crossing again on a stable picture.

| Run | Source fps | Read fps | Frames | Checked | Skips | Lost frames | Recoveries | Saved / expected | Unmatched pixels |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ashort | 55.7 | 40.1 | 188 | 143 | 44 | 43 | 0 | 702 / 1022 | 0 |
| agap | 57.9 | 40.8 | 175 | 140 | 34 | 33 | 0 | 1200 / 1751 | 0 |
| aturn | 60.2 | 55.6 | 382 | 373 | 9 | 7 | 1 | 1751 / 1751 | 0 |
| aanchor | 60.1 | 56.5 | 264 | 263 | 0 | 0 | 0 | 1520 / 1520 | 0 |
| afast | 60.1 | 57.2 | 267 | 266 | 0 | 0 | 0 | 2095 / 2095 | 0 |
| nshort | 60.1 | 58.9 | 276 | 275 | 0 | 0 | 0 | 1022 / 1022 | 0 |
| ngap | 57.6 | 39.5 | 172 | 136 | 35 | 34 | 0 | 1200 / 1751 | 0 |
| nalt | 57.7 | 40 | 175 | 140 | 34 | 32 | 0 | 1200 / 1752 | 0 |
| nturn | 60 | 56.4 | 389 | 379 | 9 | 8 | 1 | 1751 / 1751 | 0 |
| nanchor | 60.1 | 57.2 | 269 | 267 | 0 | 0 | 0 | 1520 / 1520 | 0 |
| nfast | 60.1 | 57.4 | 270 | 269 | 0 | 0 | 0 | 2095 / 2095 | 0 |
| bshort | 30.1 | 29.7 | 142 | 142 | 0 | 0 | 0 | 1022 / 1022 | 0 |
| bgap | 30 | 24.6 | 106 | 73 | 33 | 32 | 0 | 1200 / 1751 | 0 |
| balt | 30.1 | 24.5 | 106 | 72 | 33 | 32 | 0 | 1200 / 1752 | 0 |
| bturn | 30 | 29 | 304 | 286 | 17 | 16 | 1 | 1751 / 1751 | 0 |
| baltturn | 30 | 29 | 301 | 283 | 17 | 16 | 1 | 1752 / 1752 | 0 |
| banchor | 30.1 | 29.5 | 139 | 138 | 0 | 0 | 0 | 1520 / 1520 | 0 |
| bfast | 30.1 | 28.6 | 137 | 136 | 0 | 0 | 0 | 2095 / 2095 | 0 |

### Why the tracker must decline some steps

The gap page showed positions 0, 90, 180, 270, 360, 627, 805, 911.
The alt page showed 0, 90, 180, 270, 360, 628, 806, 912. Moving the
redrawn picture's origin by one row on alt made all eight selected RGB
images byte-identical by SHA-256 at both rates. A manual tracker seeing
only that rectangle cannot always choose the right position. This is
a constructed counterexample. It does not establish that every Firefox
redraw moves the picture's origin.

Both trials without backtracking ended lost at 1,200 rows. At 30 fps,
both displayed the existing cue and returned to Following after reversal.
Each saved the full picture once the old rendering stayed stable.
These are actual toolbar crops from the two separate trials.

| Step | At loss | After backing up |
| --- | --- | --- |
| +267 | ![Scroll back a little](bturn-lost.png) | ![Following](bturn-recovered.png) |
| +268 | ![Scroll back a little](baltturn-lost.png) | ![Following](baltturn-recovered.png) |

## Retained inputs and independent checks

The tracker replay used the selected frames without offsets or hints.
Every placed position was checked against the filename counter. Each
row below had zero incorrect placements and zero unmatched saved pixels.

| Input | Samples | Skips | Lost samples | Saved / expected rows |
| --- | ---: | ---: | ---: | ---: |
| +20 old tracker | 21 | 10 | 9 | 702 / 1022 |
| +20 candidate | 21 | 0 | 0 | 1022 / 1022 |
| +267 with intervening frame omitted | 139 | 7 | 6 | 7051 / 7602 |
| Full sequence including frame 6224 | 140 | 7 | 6 | 7064 / 7602 |
| +65 | 62 | 7 | 6 | 7059 / 7740 |
| +147 | 132 | 7 | 6 | 7086 / 7602 |
| +267 stable retry | 47 | 4 | 3 | 1751 / 1751 |
| +268 stable retry | 47 | 4 | 3 | 1752 / 1752 |

The saved-image check still requires 40% agreement where enough tiles
are visible. These diagnostic counts used the known step to query that
check. They do not give the tracker an offset.

- +20 from 360 to 380 had 212 of 248 matching tiles. Matching both
  ends independently recovered the step that ordinary search missed.
- +267 from 6211 to 6478 had 90 of 527 matching tiles. The incorrect
  +268 had 216 of 527. A stronger tile score alone can give a wrong row.
- +65 from 6219 to 6284 had 125 of 713 matching tiles. The leading
  strip favoured +65, the trailing strip +64.
- +147 from 6246 to 6393 had 105 of 620 matching tiles. Both ends
  favoured +147. The ordinary search proposed +148 instead. Even with
  the correct offset supplied for diagnosis, the stored picture vetoed it.

### What happens inside the overlap

As a separate diagnostic, I averaged eight-pixel groups horizontally
and seven rows vertically, then compared mean absolute brightness error
in consecutive full 32-row blocks, excluding four cells at each side.
I compared the observed step to its two immediate neighbours. At +20,
all nine blocks favoured +20. At +267, six favoured +267 and eleven
+268. At +65, eleven favoured +65 and twelve +64. At +147, ten favoured
+147 and eleven +148. Agreement at the ends of +147 masks a conflict
inside the picture. It is a real missed step with a known fixture
position, but the independent evidence does not safely override the
saved picture.

I checked the controlled +147 and +65 transitions against both original
frames of each pair. Every selected RGB pixel matched. In rymix (+147)
and refast (+65), backing up restored the original rendering and it
stayed stable across the retry. In rymixagain the same redraw recurred.
The tracker found its place on the way back, then lost it again.

| Run | Source fps | Read fps | Frames | Checked | Skips | Lost frames | Recoveries | Saved / expected | Unmatched pixels |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| rymix | 30 | 28.5 | 271 | 257 | 13 | 12 | 1 | 1716 / 1716 | 0 |
| rymixagain | 30 | 24.3 | 231 | 181 | 49 | 47 | 1 | 1200 / 1716 | 0 |
| refast | 30 | 28.2 | 265 | 254 | 10 | 9 | 1 | 1881 / 1881 | 0 |

Replaying the independent samples gave 3 skips and 2 lost samples in
37 frames for the stable +147 retry, 13 skips and 11 lost in 36 for
the repeat and 3 skips and 2 lost in 39 for +65. All three ended at
the same height as live, with zero wrong placements or unmatched pixels.

## Ordinary Firefox wheel scrolling

These trials used Firefox scrolling on local pages without scripted
steps or rendering changes. umix varied between one and five wheel
notches per burst. ufast used five at a time 190 ms apart. uimage
traversed a long picture. ureverse included three backward bursts.
rnatural repeated the mixed schedule, then went back seven notches
and forward one notch at a time. deep and deep2 went back twelve
notches before a slow retry. burst1 and burst2 repeated the fast
schedule followed by a twelve-notch reversal and fifteen single notches
490 ms apart.

| Run | Source fps | Read fps | Frames | Checked | Skips | Lost frames | Recoveries | Saved / expected | Unmatched pixels |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| umix | 30.1 | 26.2 | 200 | 182 | 12 | 11 | 0 | 7080 / 7602 | 0 |
| ufast | 30.1 | 25.7 | 94 | 73 | 17 | 16 | 0 | 7050 / 7740 | 0 |
| uimage | 30 | 29.7 | 274 | 270 | 0 | 0 | 0 | 7464 / 7464 | 0 |
| ureverse | 30 | 29.7 | 264 | 260 | 0 | 0 | 0 | 5808 / 5808 | 0 |
| rnatural | 29.9 | 18 | 301 | 179 | 117 | 116 | 0 | 6641 / 8016 | 0 |
| deep | 30 | 29.9 | 614 | 607 | 0 | 0 | 0 | 8016 / 8016 | 0 |
| deep2 | 29.9 | 29.4 | 605 | 589 | 0 | 0 | 0 | 8016 / 8016 | 0 |
| burst2 | 30 | 29.4 | 397 | 389 | 0 | 0 | 0 | 8154 / 8154 | 0 |
| burst1 | 30 | 26.1 | 356 | 331 | 20 | 19 | 1 | 7740 / 8154 | 82 |

umix and ufast stopped at correct prefixes. rnatural backed up to 5796
after loss at 5801 but did not recover live. Its separate 281-sample
replay did recover, reaching 8016 with zero wrong placements or
unmatched pixels. Neither deeper trial lost the page, so they cannot
prove that backing up further restored tracking.

All checked positions in the tables were correct except burst1. At
timestamp 969080 the helper reported recovery at 5672 while the sampled
page was at 7038. There were 48 wrong checked frames including stationary
duplicates. Manual Done ended with the tracker at 5948 and the counter
at 7314. The canvas had already reached 7740 rows earlier. It fell 414
rows short, and 82 of its pixels could not be accounted for by the
independent samples. The original helper did not retain its inputs.
The secondary replay of 283 samples on both baseline and candidate
first went wrong at sample 254, placing 7008 at 5642. Neither the live
result nor that replay is evidence of automatic end detection.

### Separate exact-input check for #1847

Two additional trials recorded the 704 by 840 tracker input before
each addFrame call on the 30 fps lab build. The sampler still ran
independently. A frame's position was checked only when its entire RGB
image matched one independently observed position by SHA-256. On both
204c00197 and the candidate, replay of every consumed frame reproduced
every live status, state and position and every saved RGB pixel. The
candidate tracker source also matches merged nightly e681b249b.

- ex1 had 359 inputs, four without an independent position match. The
  helper recovered once and saved all 8154 rows.
- ex2 had 253 inputs, eight without independent matches. At index 228,
  the tracker recovered at 5874 instead of 7240 and ended at 5948
  instead of 7314. All 25 final frames were wrong. The earlier 7055
  rows saved by manual Done were intact. All their pixels were accounted
  for at the correct coordinates. The final 1099 rows were missing.
  This failure reproduces without #2692.

## Build and review record

SHA-256 for the recording helpers before the extra instrumentation

- nightly 57bdd099a68b768318fa16fd06dd7dfb12e3a9285dd2bd7af9db2669706a1d17
- native 1426aa3fb41aca000a3c6a2d517c5649f7565053a32e216630f084b4ec1cc440
- 30 fps 1b17c0bd7ae6e3276ed530305e214cb2df3bc8c6bfff359e5a3fdc5dd8f91ba1

Gemini 4 Neon high approved #2692 in round one and #2693 in round two
after clarifying cross-references and exclusion scope. Both required
CI checks passed. Raw synthetic evidence and cleanup receipts remain
private on m74. The desktop and quiet leases were released after each
batch. This is scoped Mint evidence. Other desktops and the historical
d-4 and q-4 samples are unverified here.
