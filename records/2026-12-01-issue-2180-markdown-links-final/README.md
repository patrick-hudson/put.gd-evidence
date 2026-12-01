# Link format and Copy as Markdown on k72, final head of PR #2187 (#2180)

Final real-desktop check of PR #2187 "feat(clipboard): copy upload links as Markdown or HTML" (issue #2180) at head `7e47ddb6e43e55fd27b7884a593bed98e0f03919`, on k72 only. Tested 2026-12-01 05:49 to 05:58 UTC with the PR's CI package, run 46572483416 (all checks passed): `putgd 26.1201.7545-dev+g2b953893b2d6`, git commit `2b953893b2d613cd57da660d5fee7d7240c070eb`, the CI merge of the PR head `7e47ddb6e` into nightly `6e5673db` (its two parents; `putgd-cli --version-json` on the host reported it, and every picture's Settings footer or caption shows it). Package: ubuntu26.04 DEB, sha256 `0d63b250…`. Follows the earlier record `2026-12-01-issue-2180-markdown-links` (head `4bc9d1ca7`).

**Result: every check passed. Nothing in put.gd was wrong.**

| Host | Desktop | Session | Input | Clipboard reader |
| --- | --- | --- | --- | --- |
| k72 | Kubuntu 26.04, Plasma | Wayland | kernel uinput (`tools/lab/host_input.py`) | `wl-paste` |

Private resident of the installed package: own `XDG_*` folders, short private runtime folder, session environment from a session process, started detached. Destination: live S3 (`us-east-2`, bucket `put.gd`), `linkMode` presigned, `linkValidityDays` 1, prefix `acceptance/f2180-20261201T055009Z-kde/`, key set 2 stored as session credentials in-process. Addressing `path`, so links look like `https://s3.us-east-2.amazonaws.com/put.gd/acceptance/…/name.png?…` (queries shortened here and covered in every picture). Payloads: synthetic PNGs from PIL and a one-line `.txt`.

## What changed since the earlier record, and how it showed up

- Settings → Save & share → **Link format**: the first option is now **Plain link**, then Markdown, HTML. The ⓘ help text is a tooltip ("How put.gd writes the links it copies after an upload (default: Plain link). Markdown and HTML use image markup only for images a browser opens directly. Other files get a named link, and encrypted links are named Encrypted file.").
- After an upload with Link format Markdown, the Plasma notification reads "Uploaded. Link copied as Markdown. Click to open in browser."
- History: **Copy as Markdown** in the row menu has no icon; it is also in the details pane's ⋯ "More file actions" menu (for the file chosen in the pane's file chooser); a selection menu reads "Copy N links as Markdown".

## Checks

Expected text is computed by the driver independently of put.gd, from `history.detail` (`link`, `name`, `mime`), and compared byte for byte with what the desktop clipboard held.

| Step | What | Expected | Actual |
| --- | --- | --- | --- |
| 2 | `linkFormat` markdown; `upload.files` one PNG | `![f2180-one.png](LINK)` | PASS, exactly that |
| 3 | markdown; one request, PNG and `.txt` | `![f2180-two.png](LINK)` then `[f2180-note.txt](LINK)` | PASS, exactly those two lines |
| 4a | html; one PNG | `<img src="LINK" alt="f2180-three.png">` | PASS |
| 4b | back to Plain link (`link`); one PNG | the bare URL | PASS |
| 5a | History: batch row selected, `ui.history copySelectedMarkdown` | two Markdown lines | PASS (`.txt` line first, History's row order) |
| 5e | two rows (single PNG row and batch row), `copySelectedMarkdown` | three lines, order of `copySelectedLinks` | PASS |
| 5c | `history.copyLink {format}` markdown, html, link | `![…](LINK)`, `<img …>`, bare URL | PASS |
| 5d | `history.copyLinks` markdown on the batch | two lines | PASS |
| 5b | REAL right-click on the single PNG row, **Copy as Markdown** | `![f2180-one.png](LINK)` | PASS |
| 5b | same row, **Copy link** in the same menu | bare URL | PASS (setting was Markdown at that moment: Copy link stays bare) |
| 3 (new) | `linkFormat` markdown, notifications on; one PNG, notification read from the session bus (`dbus-monitor` on `org.freedesktop.Notifications.Notify`) and photographed from the VNC frame | text "Link copied as Markdown." | PASS: summary `Upload complete`, body `Uploaded. Link copied as Markdown. Click to open in browser.`; clipboard `![f2180-notice.png](LINK)` |
| 4 (new) | Batch row selected, file chosen in the details pane's chooser (`f2180-two.png`), its ⋯ "More file actions" menu, **Copy as Markdown**, real input | that one file's Markdown | PASS: `![f2180-two.png](LINK)` (one line, not the whole batch) |
| (d) | Two single-file rows selected, selection bar ⋯ menu, **Copy 2 links as Markdown**, real input | two Markdown lines | PASS: `![f2180-four.png](LINK)` and `![f2180-three.png](LINK)`, read back with `wl-paste` and shortened (not in `results-ui.json`; read by hand) |

Raw records: `k72/` (`driver.log`, `results-*.json`, `state.json`, `notify-monitor.log`). The notification strings are in `k72/driver.log` and `k72/results-ui.json`.

## Pictures

Annotated with put.gd's own editor (headless resident, `editor.open`/`apply`/`saveCopy`), red `#D7263D`; each caption names the build. The History inspector's link field is covered; the pasted-text picture covers the presigned query strings.

| Picture | Shows |
| --- | --- |
| `pictures/k72-settings-link-format-open.png` | Settings → Save & share, Link format dropdown open: Plain link / Markdown / HTML |
| `pictures/k72-settings-link-format-help.png` | the ⓘ help text (a tooltip, so a second picture; the dropdown cannot be open at the same time) |
| `pictures/k72-history-row-menu.png` | History row menu: Copy as Markdown, no icon |
| `pictures/k72-history-details-more-menu.png` | details pane ⋯ menu with Copy as Markdown, for `f2180-two.png` chosen in the pane |
| `pictures/k72-history-selection-menu.png` | two-row selection's ⋯ menu: "Copy 2 links as Markdown" |
| `pictures/k72-notification-copied-as-markdown.png` | the Plasma notification "Link copied as Markdown." |
| `pictures/k72-pasted-markdown.png` | Markdown pasted into Kate (query strings covered) |

## Notes

- Writing a clipboard sentinel with `wl-copy` while a put.gd popup menu is open closes the menu (the focus change dismisses it), so the next real click lands on the window below and copies nothing. My first attempt at the selection menu did exactly that; with the sentinel set before the menu opens, the same click copied correctly. This is probably the "one real click failed to copy" of the earlier record. Not a put.gd problem.
- The Settings window behind the notification picture is the private resident's Settings page (opened before the picture); nothing else of the desktop is shown.
- The k72 desktop lease was held by another session (PR #2190) when I started; I waited for its release (acquired 05:49:04Z).

## Cleanup

All 6 uploaded objects were deleted through put.gd (`delete.prepare`, `delete.confirm`, remote status `removed` on every row); a read-only listing with key set 2 afterwards found 0 objects and 0 incomplete multipart uploads under `acceptance/f2180-` (`tools/listprefix.py`). The resident was stopped with `ui.quit`, the uinput agent by its exact PIDs, Kate by its exact PID (SIGKILL; it ignores SIGTERM), private runtime folder and socket removed, scratch files deleted file by file, the test package replaced by the host's previous `26.1126.7275~nightly` (the only package changed), lease released with `--verified-clean`. No credential or full presigned link is in this record (grep on every file).

## Tools

`tools/desk2180.py` (checks; the `notify` stage and the `--row KEY:INDEX` option are new), `inp.py` (uinput input), `kwinplace.sh`, `prep2180final.py`, `annotate2180.py`, `annotate-run.sh`, `annot-spec.json` (pictures), `listprefix.py`. The raw desktop frames are not published; the pictures are crops of put.gd's windows and the paste target.
