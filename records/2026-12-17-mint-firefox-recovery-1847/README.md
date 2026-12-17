# Finding the right copy of a picture after a gap

December 17, 2026. [Issue #1847](https://github.com/patrick-hudson/put.gd-desktop/issues/1847),
[code #2696](https://github.com/patrick-hudson/put.gd-desktop/pull/2696)
and [design #2697](https://github.com/patrick-hudson/put.gd-desktop/pull/2697).
The [earlier #1558 record](https://github.com/patrick-hudson/put.gd-evidence/tree/5a2a1d695aec755eff388dd1557433cd52689fed/records/2026-12-17-firefox-image-only-1558)
covers the first observation, failed trials and matching controls.

## Reproduction

Physical m74, Linux Mint 22.3, Cinnamon 6.6.9 X11, Firefox 162.0.1 on
the lab wall. Local synthetic page with two copies of a picture 1366
rows apart and different surrounding text. A fresh kiosk profile for
each trial. The driver selected a 704 by 840 region. A page counter
outside it supplied an independent offset. XTest wheel events went to
the verified, focused test browser only. The manual tracker received
no counter, DOM or wheel hint. Each session used private directories
and checked socket lengths before launch.

In burst1, ten bursts of five wheel notches 190 ms apart were followed
by three backward bursts of five, four and three, then fifteen forward
single steps at 490 ms intervals. The original run logged geometry and
a short checksum, so its 283 independent browser samples are a secondary
replay. A second run with that schedule finished correctly. Timing and
scroll rendering varied.

In ex1 and ex2 the recording helper requested 30 fps and a lab-only
probe copied the selected pixels passed to the tracker. Every input,
including duplicates, was replayed in order. For ex1, 355 of 359
inputs matched a single position by full RGB SHA-256 against the X11
samples. For ex2, 245 of 253 did. For each of the other 12 frames,
unique RGB rows shared with the preceding and following independently
identified frames gave exactly one displacement on either side. Both
sides gave the same position, with at least 219 matching rows on each
side. Those 12 positions are inferred. The first wrong ex2 frame was a
direct full-image match.

The exact ex2 run returned to Following at input 228 (zero based),
placing 7240 at 5874. The last frame was at 7314, reported at 5948.
The already captured canvas extended to 7055. Manual Done saved that
prefix, 1099 rows short of 8154. The saved prefix was intact. No
automatic end-of-content event occurred.

Both 204c00197f498de2e1e62abfb03aff54eb8ce74e and the tracker in
d854177a7e600b2f37910d78f83a9ae2d5e4441f reproduced every original
state, position, status and saved RGB pixel on both exact sequences.
The latter tracker matches the merged source at dada82654. The #2692
change is unnecessary to trigger the error.

## What changed

A full-frame average allowed differences in a small label to disappear
among the agreeing rows. The previously saved picture could then accept
the wrong in-image match directly. Relative motion between two frames
of the same wrong copy also cannot prove its absolute position.
The revision checks for rows of broad disagreement before immediate
recovery, including a return to the last position that looks still.
A moving frame with conflicting rows stays provisional. On the next
independently matched movement, the tracker checks whether the differences
in the overlap moved with the page. A stationary solid strip can be
identified when its edge rules out the proposed movement. By default,
eight rows veto the position when each has less than 80% agreement
and differences across an eighth of the voting width by cell count.
A row also conflicts if plain cells replace vertical detail across
that much of the width. Known dynamic and excluded areas remain outside
the vote. There are no composition changes.

Two deterministic tests use an otherwise identical copy with a different
36-row label. One fits inside the saved image, the other would extend
it on the next movement. Both failed before the fix. Both now refuse
the look-alike and then recover at a familiar frame. Additional controls
cover zero movement, two-row steps, added and missing labels, a stationary
bar, a changing panel and an excluded strip. The latter three still allow
recovery. The tests run the strips in both directions and include a
solid bar, a missing label matching the page background, and ten
changed cells among 72 on otherwise matching textured rows. A final control
found that an edge hidden by an excluded bar could be mistaken for
a stationary strip. It failed on 491ad9fd4. The fix checks visibility
at both displaced rows and drops pending confirmation if the excluded
rectangle changes. The moving conflict now keeps the tracker lost and
the fixed strip still permits recovery. The Mint dev scroll_tracker_contract
passed in 29.06 s on c86244ab14c2c3c049679a717196f4f529d47974.

## Replays

Revised means c86244ab1. Label is a reduction to 29 ex2 inputs. Return adds three frames from
familiar positions. Wrong counts every non-skipped wrong position
including stationary duplicates. Unmatched counts saved RGB pixels
that never occurred at the same document coordinate in any input.
A correct prefix still counts as incomplete.

| Input | Tracker | Frames | Skips | Lost frames | Wrong | Last position | Saved rows | Unmatched |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ex2 exact | Before | 253 | 84 | 82 | 25 | 5948 | 7055 | 0 |
| ex2 exact | Revised | 253 | 109 | 107 | 0 | 5796 (lost) | 7055 | 0 |
| ex1 exact | Before | 359 | 36 | 35 | 0 | 7314 | 8154 | 0 |
| ex1 exact | Revised | 359 | 37 | 36 | 0 | 7314 | 8154 | 0 |
| burst1 secondary | Before | 283 | 54 | 53 | 29 | 5948 | 7740 | 137 |
| burst1 secondary | Revised | 283 | 66 | 65 | 0 | 7314 | 8154 | 0 |
| Label | Before | 29 | 7 | 6 | 2 | 5948 | 7055 | 25 |
| Label | Revised | 29 | 9 | 8 | 0 | 5796 (lost) | 7055 | 0 |
| Return | Before | 32 | 7 | 6 | 2 | 5244 | 7055 | 0 |
| Return | Revised | 32 | 9 | 8 | 0 | 5244 | 7055 | 0 |

## Live Firefox checks

The controlled page paints each retained frame and its separate counter
on one canvas after decoding every image. Real wheel events advance
through the sequence at 320 ms intervals. Label ends at the look-alike,
Return continues back to the previously seen position 5244. The page
does not replay the whole missing tail after returning. The correct
result for Return is a recovered position and the same 7055-row prefix.
The tracker has no access to the counter.

The first comparison paired an older helper with the wrong driver and
failed its build check before capture. The first HTML fixture showed
blank frames while switching images. Those attempts stopped at 840
rows. A subsequent incremental downgrade kept newer objects because
the restored sources carried old timestamps. All three attempts are
retained and excluded from comparisons. The valid baseline used the
original native helper with a matching driver. The final builds refreshed
all changed sources, rebuilt them and checked the tracker source hash
against the replay. Native means the normal X11 source request. The
30 fps comparison changes only the source request in the lab helper.

For live position checks the helper's sampled checksum had to map to
one independently observed offset. These are partial checks. The
exact-input replay above has stronger coverage. For each controlled
run the entire sequence of distinct displayed images and counter
positions was also compared by full RGB SHA-256 to the original
inputs. Burst is ordinary Firefox scrolling with the same wheel
schedule as burst1. Short checks the separate +20 fix in #2692.
Source and read are delivered and processed frames per second.
All dimensions in the saved column are rows.

| Trial | Source | Read | Frames | Checked | Wrong | Skips | Lost frames | Recoveries | Last position | Saved | Unmatched |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before native Label | 55.6 | 46 | 489 | 452 | 39 | 36 | 35 | 1 | 5948 | 7055 | 25 |
| Before native Return | 53.4 | 44.2 | 510 | 476 | 17 | 34 | 33 | 1 | 5244 | 7055 | 0 |
| Trial 491ad9fd4 native Label | 54.4 | 41.2 | 446 | 402 | 0 | 44 | 43 | 0 | 5796 | 7055 | 0 |
| Trial 491ad9fd4 native Return | 53.3 | 43.1 | 501 | 459 | 0 | 41 | 40 | 1 | 5244 | 7055 | 0 |
| Trial 491ad9fd4 native Burst | 60.1 | 50.3 | 682 | 643 | 0 | 3 | 2 | 1 | 7314 | 8154 | 0 |
| Trial 491ad9fd4 native Short | 60.1 | 58.8 | 277 | 277 | 0 | 0 | 0 | 0 | 680 | 1022 | 0 |
| Trial 491ad9fd4 30 Label | 30 | 23.2 | 251 | 207 | 0 | 43 | 42 | 0 | 5796 | 7055 | 0 |
| Trial 491ad9fd4 30 Return | 30 | 25.6 | 297 | 256 | 0 | 40 | 39 | 1 | 5244 | 7055 | 0 |
| Trial 491ad9fd4 30 Burst | 30 | 28.7 | 392 | 369 | 0 | 0 | 0 | 0 | 7314 | 8154 | 0 |
| Trial 491ad9fd4 30 Short | 30.1 | 29.5 | 138 | 137 | 0 | 0 | 0 | 0 | 680 | 1022 | 0 |
| Revised native Label | 54.5 | 41.2 | 444 | 400 | 0 | 43 | 42 | 0 | 5796 | 7055 | 0 |
| Revised native Return | 53.4 | 42.5 | 494 | 454 | 0 | 40 | 39 | 1 | 5244 | 7055 | 0 |
| Revised native Burst | 54.6 | 36.6 | 498 | 443 | 5 | 39 | 37 | 1 | 6379 | 8416 | 344549 |
| Revised native Short | 60.1 | 58.7 | 271 | 270 | 0 | 0 | 0 | 0 | 680 | 1022 | 0 |
| Revised 30 Label | 30.1 | 23.2 | 252 | 208 | 0 | 44 | 43 | 0 | 5796 | 7055 | 0 |
| Revised 30 Return | 30.1 | 25.9 | 303 | 262 | 0 | 41 | 40 | 1 | 5244 | 7055 | 0 |
| Revised 30 Burst | 30 | 26.7 | 363 | 312 | 0 | 42 | 41 | 1 | 7314 | 8154 | 0 |
| Revised 30 Short | 30 | 29.3 | 138 | 137 | 0 | 0 | 0 | 0 | 680 | 1022 | 0 |

### Separate failure while still following

On the revised native Burst run the tracker stepped from 6900 to 6893.
At helper time 517589 it placed the next picture at 7576. The independent
samples matching its checksum showed 6210. The tracker chose +683 on a
reversal of -683. Four stationary reads kept the wrong position. This
happened before any loss. The helper then recovered at 5658 but the extra
rows remained. It ended lost at 6379 with an 8416-row canvas, 262 rows
longer than the whole page. Of its saved pixels, 344549 had no match at
that coordinate in the live samples. The 30 fps trial reached 7314 and
saved all 8154 rows correctly.

A 38-frame reduction that omitted duplicates and unsampled frames missed
the failure. A second reconstruction retained duplicates and used
independently sampled, overlapping rows to fill six missing views at
the reported offsets after checking each short checksum. Two more reads
without a match were left out. This is a secondary replay, unlike ex2.
All three trackers (204c00197, d854177a7 and c86244ab1) made the same
first error at input 199 of 204, with no skips or losses, and saved 8416
rows. The replay stops after the five wrong reads, so 476745 output
pixels have no matching input in that shorter sequence. This pre-existing
reversal remains outside the lost-state fix in #2696.

The before runs reported a false recovery at 5874 when the counter
showed 7240. Even a correct final position on Return conceals that
intermediate error. On the revised Label trial the helper instead
reported lost_track. On Return it regained Following at a known
position and finished at 5244. Neither trial can prove the 1099 rows
beyond the saved prefix. The full Burst trials check that separately.

One 491ad9fd4 Burst frame is excluded from the 30 fps position count.
It logged a checksum of 11760 at 5894, between frames 5863 and 5920.
The sampler had seen that checksum at 6607 elsewhere. Reconstructing
5894 from the 5879 and 5908 samples, whose 811 overlapping rows were
identical, also gave 11760. The live checksum alone cannot disambiguate
them. This affects neither full RGB replay nor saved-pixel verification.

Toolbar crops from the revised native Return trial

![Lost the page, scroll back a little](lost.png)

![Following after returning to familiar content](recovered.png)

## Scope and reproducibility

The controlled retries test a specific repeated picture with a visible
difference. A truly identical copy, a narrower difference or missing
evidence outside the overlap can still defeat disambiguation. Genuine
redraws can still cause safe refusals. The original d-4 and q-4 archives
were unavailable. This record does not establish acceptance on other
desktops or every page.

Private SHA-256 identities for the synthetic raw input streams

- ex1 b1a9fc435bf0e0ebb89d8b1ecc6fdd27109e914f7058d93b19415ebc5f0f1bee
- ex2 40a7c14dafc6b91caa33d7e7eca11caac5638861e85c3cf6b53f67fd7f2796cb

Recording helper SHA-256 identities

- Before native 1426aa3fb41aca000a3c6a2d517c5649f7565053a32e216630f084b4ec1cc440
- Before instrumented 30 fps a1a5c1c2275b3ea90254d3dc237e693d1a0c5b2353eea04a63a5beb879224957
- Revised native c50049fc462dfa99c8697c15fc2e932af25b1637795b875e3f79252f9b21eb9b
- Revised 30 fps 27f51e538cdb93d7e485bee0a94517ff51f868f0c09c745d00043c2fabbd9402

Mint dev scroll_tracker_contract also passed with #2688 f9cf4ea68
combined with 491ad9fd4 (28.89 seconds) and c86244ab1 (29.56 seconds).
The final combined tree was 32623c18666bf71f3e58138b3871a4149a94c6d6.
Only the tracker contract ran on the combined trees.
