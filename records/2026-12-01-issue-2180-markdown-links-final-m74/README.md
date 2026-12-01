# Link format and Copy as Markdown at the final head, m74 (#2180, PR #2187)

Real-desktop re-check of PR #2187 "feat(clipboard): copy upload links as Markdown or HTML" (issue #2180) at its final head `7e47ddb6e43e55fd27b7884a593bed98e0f03919`, on **m74 only**: Linux Mint 22.3, Cinnamon, **X11** session (1920x1080), input by `xdotool`, clipboard read by `xclip`. Tested 2026-12-01 from about 05:46 to 05:57 UTC under the m74 desktop lease (acquired 05:45:54Z, released verified-clean 05:57:05Z).

Package: the PR CI run 46572483416 (all checks passed), artifact `release-native-ubuntu24.04`: `putgd_26.1201.7545~dev+g2b953893b2d6_amd64.deb`, sha256 `e7eeef7d…1604`. `putgd-cli --version-json` reported version `26.1201.7545-dev+g2b953893b2d6`, git commit `2b953893b2d613cd57da660d5fee7d7240c070eb`. That commit is the CI merge of head `7e47ddb6e` into nightly `6e5673db` (GitHub's commit message: "Merge 7e47ddb6e43e55fd27b7884a593bed98e0f03919 into 6e5673db…"; the run's `headSha` is `7e47ddb6e`). The Settings footer shows the version in every Settings and History picture; each caption strip names it too.

**Result: every check passed. Nothing in put.gd was wrong.**

Method as in the earlier record `2026-12-01-issue-2180-markdown-links` (its `tools/` are reused: `desk2180.py`, `x11.py`, annotation scripts). A PRIVATE resident of the installed package (own `XDG_*` folders, a short private runtime folder, session environment from the `cinnamon` process, detached with `setsid`-style `start_new_session`). Destination: live S3 (`us-east-2`, bucket `put.gd`), `linkMode` presigned, `linkValidityDays` 1, unique prefix `acceptance/f2180-20261201T054702Z-cinnamon/`, key set 2 stored as session credentials in-process over the session socket. Addressing is `path` (the bucket name has a dot), so links look like `https://s3.us-east-2.amazonaws.com/put.gd/acceptance/…/name.png?…`; queries are shortened everywhere. Payloads are synthetic PNGs made with PIL and a one-line `.txt`. Expected text is computed by the driver independently of put.gd from `history.detail` and compared byte for byte with what the desktop clipboard held.

## Checks

| # | What | Expected | Actual |
| --- | --- | --- | --- |
| 2 | `linkFormat` markdown, `upload.files` one PNG | `![f2180-one.png](LINK)` | PASS, exactly that |
| 3 | markdown, one request with a PNG and a `.txt` | `![f2180-two.png](LINK)` and `[f2180-note.txt](LINK)`, one per line | PASS, two lines |
| 4a | html, one PNG | `<img src="LINK" alt="f2180-three.png">` | PASS |
| 4b | back to **Plain link** (`link`), one PNG | the bare URL | PASS |
| 5a | History: batch row selected, `ui.history copySelectedMarkdown` | two Markdown lines | PASS (History's row order: the `.txt` line first) |
| 5e | two rows (single PNG + batch) selected, `copySelectedMarkdown` | three Markdown lines in `copySelectedLinks` order | PASS |
| 5c | `history.copyLink {format}` markdown, html, link on the single PNG row | `![…](LINK)`, `<img …>`, bare URL | PASS (all three) |
| 5d | `history.copyLinks` markdown on the batch | two lines | PASS |
| 5b | REAL right-click on the single PNG row, **Copy as Markdown** (xdotool) | `![f2180-one.png](LINK)` | PASS |
| 5b | same row, **Copy link** from the same menu | bare URL | PASS |
| 6c | Copy as Markdown again just before the paste picture | `![f2180-one.png](LINK)` | PASS |
| N1 | `linkFormat` markdown with notifications on, upload one PNG, read the Cinnamon banner (put.gd minimised first) | text says "Link copied as Markdown." | PASS. Banner: title `Upload complete`, body **`Uploaded. Link copied as Markdown. Click to open in browser.`** Read two ways: a screen frame of the banner (top right), and `dbus-monitor` on `org.freedesktop.Notifications.Notify` (`notify-strings.txt`, links dropped) |
| N2 | Open the batch row's details, choose `f2180-two.png` in the details pane's file list (the pane opens on the `.txt`), its ⋯ "More file actions" menu, REAL click **Copy as Markdown** | clipboard is that one file's Markdown, not the `.txt`'s | PASS: `![f2180-two.png](LINK)` |
| N3 | Two single-file rows selected with real Ctrl-click, selection pane ⋯ menu, REAL click on its first item | menu item reads "Copy 2 links as Markdown"; clipboard is two Markdown lines in row order | PASS: `![f2180-four.png](LINK)` then `![f2180-three.png](LINK)` |
| N3 | Single PNG row plus the batch row (2 rows, 3 files), ⋯ menu, REAL click | item reads "Copy 3 links as Markdown" (the number counts links, not rows); three lines | PASS: `[f2180-note.txt](LINK)`, `![f2180-two.png](LINK)`, `![f2180-one.png](LINK)` |
| S | Settings → Save & share, Link format | default option named **Plain link**, then Markdown, HTML; ⓘ expands the help text inline on click | PASS, see pictures a1 and a2 |

The first column's `LINK` is the row's own presigned link, shown cut at its query. History's status line also read "Link copied as Markdown." after a single copy and "N links copied as Markdown, one per line." after a list (visible at the bottom of the History pictures). Raw records: `m74/driver.log`, `results-uploads.json`, `results-history.json`, `results-ui.json`, `state.json`.

## Pictures

Annotated with put.gd's own editor (headless resident of the same package: `editor.open` / `editor.apply` / `editor.saveCopy`), red `#D7263D`. The History details pane's link field is covered in the History pictures; the paste picture never shows a query (clipped off screen by the editor window); the notification picture is a crop strictly inside the banner's own background, enlarged 2x.

| Picture | Shows |
| --- | --- |
| `pictures/m74-settings-link-format-open.png` | (a) Settings, Link format dropdown open: Plain link / Markdown / HTML |
| `pictures/m74-settings-link-format-help.png` | (a) the same row with the ⓘ help text expanded (the dropdown popup would cover the text, so it is a second picture) |
| `pictures/m74-history-row-menu.png` | (b) History row right-click menu; Copy as Markdown has no icon |
| `pictures/m74-details-more-menu.png` | (c) details pane after choosing `f2180-two.png`, its ⋯ menu with Copy as Markdown |
| `pictures/m74-selection-more-menu-2w.png` | (d) two rows selected, selection pane ⋯ menu: "Copy 2 links as Markdown" |
| `pictures/m74-selection-more-menu-3w.png` | (d) two rows (3 files) selected: "Copy 3 links as Markdown" |
| `pictures/m74-notification-markdown.png` | (e) the Cinnamon banner "Uploaded. Link copied as Markdown." |
| `pictures/m74-pasted-markdown.png` | (f) the Markdown pasted into xed |

## Notes

- The popup of the selection pane's ⋯ menu is a separate window that reaches past the main window's right edge, so these two pictures are cropped 120 px wider than put.gd's own window (desktop wallpaper shows at the right).
- The desk driver turns notifications off for its bulk uploads; `preferences.notifications` was set to true only for the notification check (`tools/pref.py`).
- The desktop was clean at the start (only Cinnamon's own `nemo-desktop`; no put.gd, no Nemo or History window, nothing on 127.0.0.1:18399, no private runtime folder). The test package replaced the host's installed nightly `26.1126.7275`; that nightly was reinstalled from the host's apt cache before release.
- A read-only listing with key set 2 after cleanup found 0 objects and 0 incomplete multipart uploads under this run's prefix. Six objects under `acceptance/f2180-20261201T055009Z-kde/` belong to another worker (k72) and were not touched.

## Cleanup

All six uploaded objects (five checks' files plus the notification PNG) were deleted through put.gd (`delete.prepare`, `delete.confirm`; all six `removed`), the prefix listing verified empty, the resident stopped with `ui.quit`, xed stopped by its exact PID and its wrap mode restored, scratch files deleted file by file by exact path, the private runtime folder removed, the test package replaced by the host's previous nightly, and the lease released with `--verified-clean`. No credential or full presigned URL is in this record (grep of every text file; the only `AKIA` strings are the key-format regular expressions in `tools/desk2180.py` and `tools/listprefix.py`).

## Tools

`tools/desk2180.py` (checks 2 to 5), `x11.py` (X11 window helper and crops), `selcheck.py` (clipboard against History for the selection menus), `pref.py` (settings patch), `notif.sh` (minimise, D-Bus monitor, banner frames, upload), `prep_final.py`, `annotate2180.py`, `annotate-run.sh` (pictures), `listprefix.py` (read-only listing).
