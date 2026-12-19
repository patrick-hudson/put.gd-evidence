# #2708 masked depth curve: parked, findings and pictures

Branch `fix/2708-masked-depth` (PR #2759, closed unmerged) tried to stop put.gd's own capture bar from biasing the sub-row matcher at fractional scales. It was parked under the campaign's kill rule: neither fix round passed the zero-wrong-row gate. The findings are in the consolidated comment on issue #2708.

Pictures, annotated with put.gd's own editor (fc44 package of 8b643a290, headless, `editor.apply` and `editor.saveCopy`):

- `pictures/plasma-125-repeat-654d4a762-torn-frame-wrong.png`: aurora, Plasma 6 Wayland at 125%, Firefox repeat.html, bar inside the region, build 654d4a762 (fc45 candidate package). After ROW 0023 comes ROW 0004: a torn KWin frame (its last 104 rows repeat the previous frame's top) was placed 973 rows off. Nightly 33c505c3f places the same frame at the same offset when the captured frames are replayed. The capture also shows put.gd's own "Scrolling capture stopped" and "Scrolling capture incomplete" notifications standing inside the region, left over from earlier captures (fixed separately in #2767).
- `pictures/plasma-125-repeat-8b643a290-in-order.png`: the same page and desktop, build 8b643a290 (fc45 candidate package, ci.yml run 50466065887), notifications cleared before the run. The rows stay in order. This build is **not the shipping head**: the review found a wrong-placement path in its rival-vote fallback, and the round that removed the fallback made wrong rows on frame replays.

Frame dumps and the replay harness are kept on aurora; their README there lists each dump and how to replay it.
