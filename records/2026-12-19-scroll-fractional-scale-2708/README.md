# Scrolling capture at 125%: nightly against PR #2747 (v8)

Live acceptance for #2708 on a Fedora 44 GNOME 50 lab guest at 125% scale, driven by the lab scroll runner. Base: nightly 82e31cd3d. Head: PR #2747 at 3e75249ce (fc44 RPM from CI run 50423472505). Every capture was scored by OCR of its row labels (`score_rows.py` for the browser pages, `score_ruler.py` for the GTK 4 ruler).

| case | nightly | v8 |
| --- | --- | --- |
| GTK 4 ruler, automatic scroll | lost track after row 19 (20 of 120 rows) | reaches the end; rows 0 to 119 in order by eye, 55 read by the barcode scorer, 0 wrong |
| GTK 4 ruler, you scroll (2 runs) | lost track at row 20 | lost track at row 21 |
| Firefox and Chromium row pages (4 runs) | 0 wrong | 0 wrong |
| Papers PDF, automatic scroll | reaches the end, 38 rows read, 0 wrong | stops lost at 975 px (5 rows) |
| repeat.html in Firefox, 10 runs | wrong rows in 6 runs (1 to 5 rows each); 1 lost | wrong rows in 3 runs (1 or 2 rows each); 4 lost |
| repeat.html finish time | 26 to 52 s (9 runs that reached the end) | 82 to 102 s (5 runs that reached the end); the rest stop at the 120 s cap |

Pictures:
- `ruler-125-nightly-vs-v8.png`: both ruler captures, scaled to 30%.
- `ruler-125-v8-last-rows.png`: v8's last rows at full size.
