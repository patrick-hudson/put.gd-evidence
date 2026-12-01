# Link format and Copy as Markdown on three real desktops (#2180, PR #2187)

Real-desktop acceptance of PR #2187 "feat(clipboard): copy upload links as Markdown or HTML" (issue #2180), head `4bc9d1ca715bda1e48428c1df115356dbb9178b8`. Tested 2026-11-30 21:00 to 22:30 local (2026-12-01 03:00 to 04:30 UTC) with the PR's CI packages, run 46561268939, built from the merge of the PR head into nightly `d9a09a070`: `putgd 26.1201.7513-dev+g49fbadb61109`, git commit `49fbadb61109a22d3fa518f91f89dc9cda72b3e5` (each resident reported it through `putgd-cli --version-json`; the Settings footer shows it in every picture). Packages: ubuntu26.04 DEB sha256 `ededa03e…fff` (k72), fedora44 RPM `c66fac94…6e316` (f44), ubuntu24.04 DEB `2ab939cc…ec8` (m74). Before build (m74 only): latest published nightly `26.1130.7495-nightly`, commit `85d02d936d08…`, sha256 `0cbb4c87…3c3`.

**Result: every check passed on all three desktops.** Nothing in put.gd was wrong. Two things that looked like failures were mine (listed under "Notes").

| Host | Desktop | Session | Input | Clipboard reader |
| --- | --- | --- | --- | --- |
| k72 | Kubuntu 26.04, Plasma | Wayland | kernel uinput (`tools/lab/host_input.py`) | `wl-paste` |
| f44 | Fedora 44, GNOME Shell (AppIndicator tray host and `putgd@put.gd` ACTIVE) | Wayland | kernel uinput | `wl-paste` |
| m74 | Linux Mint 22.3, Cinnamon | X11 | `xdotool` | `xclip` |

Each resident was private: own `XDG_*` folders, a short private runtime folder, session environment from a session process, started detached. Destination: live S3 (`us-east-2`, bucket `put.gd`), `linkMode` presigned, `linkValidityDays` 1, unique prefix `acceptance/f2180-<utc stamp>-<desktop>/`, key set 2 stored as session credentials in-process over the session socket (putgd-cli refuses credential methods). Addressing is `path`: the bucket name has a dot, which put.gd refuses with virtual-host addressing, so links look like `https://s3.us-east-2.amazonaws.com/put.gd/acceptance/…/name.png?…` (queries shortened here and in every picture). Payloads were synthetic PNGs made with PIL and a one-line `.txt`.

## Checks (identical on k72, f44, m74)

Expected text is computed by the driver independently of put.gd, from `history.detail` (`link`, `name`, `mime`), and compared byte for byte with what the desktop clipboard held.

| Step | What | Expected | Actual on k72, f44 and m74 |
| --- | --- | --- | --- |
| 2 | `preferences.linkFormat` markdown; `upload.files` one PNG | `![f2180-one.png](LINK)` | PASS, exactly that |
| 3 | markdown; one request with a PNG and a `.txt` | two lines: `![f2180-two.png](LINK)` then `[f2180-note.txt](LINK)` | PASS, exactly those two lines in that order |
| 4a | html; one PNG | `<img src="LINK" alt="f2180-three.png">` | PASS |
| 4b | back to `link`; one PNG | the bare URL | PASS |
| 5a | History: select the PNG+txt batch row, `ui.history copySelectedMarkdown` | two Markdown lines | PASS, two lines, one per file, in History's row order (`.txt` line first; the same order Copy links uses, see 5e) |
| 5e | two rows selected (single PNG row + batch row), `copySelectedMarkdown` | three lines in the order `copySelectedLinks` gives | PASS |
| 5b | REAL right-click on the single PNG row, **Copy as Markdown** | `![f2180-one.png](LINK)` | PASS |
| 5b | same row, **Copy link** from the same menu | bare URL (setting is Link at this point; the CLI check below proves it does not follow the setting) | PASS |
| 5c | `history.copyLink {format}` markdown, html, link | `![…](LINK)`, `<img …>`, bare URL | PASS |
| 5d | `history.copyLinks` markdown on the batch | two lines | PASS |

The first line `LINK` is the row's own presigned link; the driver prints it cut at the query. Raw per-check records: `k72/`, `f44/`, `m74/` (`driver.log`, `results-*.json`, `state.json`). `results-ui.json` in `k72/` also holds three entries that are not app results, see Notes.

## Pictures

Annotated with put.gd's own editor (headless resident, `editor.open`/`apply`/`saveCopy`), red `#D7263D`. Each caption strip names the build. The History inspector's link field is covered in every History picture; the pasted-text pictures never show a query string (clipped off-screen on f44 and m74; covered on k72 where Kate wrapped the line).

| Picture | Shows |
| --- | --- |
| `pictures/f44-settings-link-format-open.png` | f44 Settings → Save & share, Link format opened: Link / Markdown / HTML |
| `pictures/f44-history-row-menu.png` | f44 History row right-click menu with Copy as Markdown |
| `pictures/f44-pasted-markdown.png` | f44 text editor after pasting the copied Markdown |
| `pictures/k72-settings-link-format-open.png`, `k72-history-row-menu.png`, `k72-pasted-markdown.png` | the same three on k72 (Kate) |
| `pictures/m74-settings-link-format-open.png`, `m74-history-row-menu.png`, `m74-pasted-markdown.png` | the same three on m74 (xed) |
| `pictures/m74-before-settings-output.png`, `m74-before-history-row-menu.png` | m74 on the published nightly 26.1130.7495: no Link format row, no Copy as Markdown item |
| `pictures/m74-before-after-settings.png`, `m74-before-after-history-menu.png` | before and after side by side |

## Notes and what was rerun

- **m74 was rerun in full.** Another session (#2182, History drag-out) ran desktop work on m74 between about 03:11 and 03:15 UTC while this lease held it. Everything done on m74 before that was clean (confirmed: only this run's resident, no stray put.gd, no Nemo or History window of theirs, nothing on port 18399, no `/run/user/1000/f82`) was discarded: its uploads were deleted through put.gd, and the before pictures (nightly reinstalled), all checks 2 to 5 and all three after pictures were redone from 03:17:00Z to 03:19:00Z (`m74/m74_redo.log` has the timestamps). The published m74 results and pictures are from that rerun only.
- k72, first Copy as Markdown click: one real click on the menu item (menu opened in an earlier command) left the clipboard at my sentinel. Not reproduced: the same sequence passed straight away, and again after leaving the menu open for 40 s. Cause unknown; recorded here rather than hidden.
- k72, two entries in `results-ui.json` named `…-menu-open-40s` (FAIL) are invalid: Kate was still running (SIGTERM did not close it, it needed SIGKILL on its own PID) and sat over the History row, so my clicks went into Kate. The re-run after Kate was gone passed (`5b-markdown-menu-left-open-40s-kate-closed`).
- f44 `driver.log` first shows a 5a FAIL: my expected order (PNG first) was wrong; History lists the batch's files in its own row order. The check was changed to compare the exact two lines and the order `copySelectedLinks` uses (5e), and passed.
- GNOME: the session starts in the Activities overview, where `wl-copy`/`wl-paste` get no focus; one Esc through uinput fixed it. `wl-copy` sentinels are best effort there.
- The annotation step for three pasted pictures was rerun to shorten captions with the headless resident of the nightly build installed on m74 at that moment (26.1126.7275); it only draws on the pictures.

## Cleanup

Every uploaded object (5 per desktop in the final runs, plus the discarded m74 passes) was deleted through put.gd (`delete.prepare`, `delete.confirm`) and a read-only listing with key set 2 afterwards found 0 objects and 0 incomplete multipart uploads under `acceptance/f2180-` (`tools/listprefix.py`). Residents were stopped with `ui.quit`, private runtime folders, uinput units and sockets removed, the test packages replaced by the hosts' previous nightly (`26.1126.7275`, dnf/apt downgrade; the only package changed each time), editor settings restored (GNOME Text Editor wrap and session restore, xed wrap mode), scratch folders deleted file by file, and the desktop leases released with a clean check. No credential or full presigned link is in this record (checked with grep on every text file).

## Tools

`tools/desk2180.py` (checks), `inp.py` (uinput input), `x11.py` (X11 window helper), `kwinplace.sh` (KWin placement), `m74_redo.sh` (the m74 rerun), `prep.py`, `annotate2180.py`, `annotate-run.sh`, `annot-spec.json` (pictures), `listprefix.py` (the final read-only listing).
