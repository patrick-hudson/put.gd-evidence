# #2708 / PR #2745: live gate at 100% on Fedora 44 GNOME, nightly vs head

PR #2745 stops the scroll tracker from placing look-alike rows on a repeating page at 100% scale (issue #2708). This record is its live gate. The same Fedora 44 GNOME Wayland guest ran both builds, one after the other, with the same cases.

## Where and what

- **Guest:** fedora-gnome-wayland overlay `g2` on d69, over golden `transfer-ed01f06f6523` (Fedora 44, GNOME Shell 50.0). It was brought up by the #2708 fractional thread and shared. f44, the planned host, was off the network on 2026-12-18.
- **Scale:** 1920x1080 at scale 1.0. The driver set it with `gdctl` after each install; the readback is in `drive.log`. A ruler capture 3,204 px tall for 80 rows of 40 px confirms it.
- **Lock:** the d69 desktop lock was held for the whole pass, 22:15:37Z to 22:43:23Z. Receipt in `release.json`.
- **Base:** published nightly `26.1218.8782`, commit `898d96cbd`, the PR's base. Its RPM matches the release's `SHA256SUMS`.
- **Head:** `putgd-26.1218.8787~dev+g722fbf229f3e-1.fc44`, the exact PR head `722fbf229`. It was built by CI run 50390947159 on branch `candidate/2708-722fbf2`. `head-722f/build-info.json` records it as not dirty. CI publishes no checksum file for this artifact, so `head-722f/SHA256SUMS` was computed locally from the downloaded RPM.
- **Cases per build:** a GTK 4 barcode ruler (80 rows), Text Editor with the caret inside the scrolled text, and `repeat.html` in Firefox kiosk ×10. Auto-scroll runs on each case. Ruler and Text Editor run to the end of the page. A repeat.html run is stopped with Done at 120 s, unless it ends sooner.

## Results

The scorer counts **wrong joins**: places where the next row read is out of order or at the wrong distance. One misplaced block shows as one or two joins. It does not give a number of rows.

| Case | Nightly 898d96cbd | Head 722fbf229 |
|---|---|---|
| Ruler, 80 rows | 80/80, 0 wrong, end of page | 80/80, 0 wrong, end of page |
| Text Editor caret | 233 rows, 0 wrong, end of page | 233 rows, 0 wrong, end of page |
| repeat.html: runs with wrong joins | **9 of 10** | **2 of 10** |
| repeat.html: wrong joins flagged | **26** | **2** |
| repeat.html: lost track or short | 1 (run 10 lost track at 7,561 px) | 3 (run 7 lost track at 1,112 px; runs 8 and 10 stopped at 120 s at 6,604 and 9,275 px) |

Per run (wrong joins / rows read): nightly 3/291, 1/284, 0/294, 2/284, 2/283, 3/280, 5/265, 2/294, 7/283, 1/183. Head 1/293, 0/294, 0/294, 0/294, 0/294, 0/294, 0/28, 0/163, 1/284, 0/230.

Both head wrong joins were checked by eye, and both are real:
- **Run 1:** rows 169 and 170 are missing; row 168 is followed directly by row 171. See `scorecheck/head-repeat_1-y6600.png`.
- **Run 9:** a 400 px look-alike; row 253 is followed by row 264. See `scorecheck/visual-checks.png`, first tile.

Some nightly flags are OCR misreads of smudged digits, not wrong joins: run 1's "row 999", and run 9's rows 392–395 (the page has 300 rows). Two of these were checked by eye (`visual-checks.png`). The same scorer ran on both builds unchanged. The nightly runs still show 400 px aliases ("40 px after row 26, expected 440") in runs 2, 4, 6, 7 and 10.

Head refuses look-alike frames rather than placing them, so it skips more frames and sometimes loses track. When it does, the capture ends where the last frame matched, with no wrong rows below. That is the expected trade on this page. On the ruler and in Text Editor, coverage is identical to nightly.

## Scorer check

Before any result counted, the scorer ran on a nightly capture with damage added on purpose. The results are in `scorecheck/`:
- 10 rows pasted 4,000 px lower: exactly two new wrong joins, at the pasted block's top and bottom.
- 5 rows cut out: exactly one new wrong join, at the cut.

The capture's own two flags were unchanged in both copies.

## Harness: rebuilt, not the f44 original

The guest-side scripts in `harness/` (`gtk4_ruler.py`, `guest_scroll_runner.py`, `gnome_display.py`, `apps.py`) are a **rebuild** made on 2026-12-18. The originals lived only on f44.
- `gtk4_ruler.py` keeps the original drawing code, recovered from a session transcript, with a new `main()`.
- The other three are new.

The scripts in `accept/` are the originals: `pages.py` (repeat.html), `form_page.py`, `score_rows.py` and `score_ruler.py`. The same folder has the driver `drive_live.py`, adapted from the f44 `drive_gate.py`. `rungate.sh` and `lockop.py` ran the pass under the lock. OCR scoring ran afterwards on k72 with `score_all.sh`, using `OMP_THREAD_LIMIT=1`.

Three earlier starts were thrown away, each for a harness fault:
- A fresh put.gd configuration opens Settings over the page.
- The runner's `putgd --version` call reopened that window.
- A runner left behind in the guest by a killed driver.

All three are fixed in these files. A fourth start was stopped after nightly repeat run 5, because inline OCR left the guest idle between captures; it had no harness fault. This pass's driver writes `score_cmd.json` and scores afterwards.
