# Copy links as Markdown and Link format help wording at the final head, m74 (#2180, PR #2187)

Second real-desktop retake of PR #2187 "feat(clipboard): copy upload links as Markdown or HTML" (issue #2180) on **m74 only**: Linux Mint 22.3, Cinnamon, **X11** session (1920x1080), input by `xdotool`, clipboard read by `xclip`. Tested 2026-12-01 from about 06:25 to 06:29 UTC under the m74 desktop lease (acquired 06:24:46Z, released verified-clean 06:29:38Z). It follows the record `2026-12-01-issue-2180-markdown-links-final-m74` and reuses its tools.

What changed since that record: a multi-file batch row's right-click menu now reads **Copy links as Markdown** (it read "Copy as Markdown"), and the Link format ⓘ help now ends "...only for images a browser shows directly." (it said "opens").

Package: PR CI run 46588131099 (head `c9ef58278e0f41aa68d04a8fd98fafea64685e3f`), artifact `release-native-ubuntu24.04`: `putgd_26.1201.7566~dev+g693549839c7a_amd64.deb`, sha256 `801732b3…`. `putgd-cli --version-json` reported version `26.1201.7566-dev+g693549839c7a`, git commit `693549839c7a653cdae67bcc190cb82767c39470`. That commit is the CI merge of head `c9ef58278` into nightly `84ec3512` (GitHub's commit message: "Merge c9ef58278e0f41aa68d04a8fd98fafea64685e3f into 84ec3512cb928beb7d9a8fd7fdc688a97d3b371f"). The run's AppImage job failed on a GitHub token error; the native packages are fine. The Settings footer shows the version in the pictures, and each caption strip names it too. `apt-get -s` showed only `putgd` changing (26.1126.7275~nightly to this build).

**Result: every check passed. Nothing in put.gd was wrong.**

Method as in the earlier record: a PRIVATE resident of the installed package (own `XDG_*` folders, short private runtime folder, session environment from the `cinnamon` process), live S3 (`us-east-2`, bucket `put.gd`), `linkMode` presigned, `linkValidityDays` 1, unique prefix `acceptance/f2180-20261201T062631Z-cinnamon/`, key set 2 stored as session credentials in-process. Links are `https://s3.us-east-2.amazonaws.com/put.gd/acceptance/…/name.png?…`; queries are shortened everywhere. `preferences.linkFormat` was `markdown`. Payloads are synthetic PNGs made with PIL and a one-line `.txt`. Expected text is computed independently of put.gd from `history.detail`.

## Checks

| # | What | Expected | Actual |
| --- | --- | --- | --- |
| U1 | markdown, one `upload.files` request with a PNG and a `.txt` | `![f2180-two.png](LINK)` then `[f2180-note.txt](LINK)` | PASS, exactly two lines |
| U2 | markdown, one single PNG | `![f2180-one.png](LINK)` | PASS |
| 1a | REAL right-click on the batch row (2 files) | menu reads **Copy links as Markdown** (and Copy links, Copy details, Delete from destination...) | PASS, see `pictures/m74-batch-row-menu.png` |
| 1b | REAL click on **Copy links as Markdown** (clipboard first set to a sentinel) | two Markdown lines, one per file | PASS: `![f2180-two.png](LINK)` and `[f2180-note.txt](LINK)` (`m74/batch-clip.txt`). History's status line read "2 links copied as Markdown, one per line." |
| 1c | REAL right-click on the single PNG row | menu still reads **Copy as Markdown** | PASS, see `pictures/m74-single-row-menu.png` |
| 1d | REAL click on that **Copy as Markdown** | `![f2180-one.png](LINK)` | PASS (`m74/single-clip.txt`) |
| 2 | Settings → Save & share, Link format ⓘ clicked | help text ends "...only for images a browser shows directly." | PASS, see `pictures/m74-settings-link-format-help.png`. Full text: "How put.gd writes the links it copies after an upload (default: Plain link). Markdown and HTML use image markup only for images a browser shows directly. Other files get a named link, and encrypted links are named Encrypted file." |

`LINK` is the file's own presigned link, shown cut at its query.

## Pictures

Annotated with put.gd's own editor (a headless resident of the same package: `editor.open` / `editor.apply` / `editor.saveCopy`), red `#D7263D`, captioned with the build version. The History details pane's link field is covered in the History pictures.

| Picture | Shows |
| --- | --- |
| `pictures/m74-batch-row-menu.png` | the batch row's right-click menu with **Copy links as Markdown** |
| `pictures/m74-single-row-menu.png` | the single PNG row's menu, still **Copy as Markdown** |
| `pictures/m74-settings-link-format-help.png` | Link format ⓘ help text with the new wording |

## Cleanup

The three uploaded objects were deleted through put.gd (`delete.prepare`, `delete.confirm`; all three `removed`), and a read-only listing with key set 2 found 0 objects and 0 incomplete multipart uploads under `acceptance/f2180-`. The resident was stopped with `ui.quit` (PID 708208, gone afterwards; the headless annotation resident quit the same way). Scratch files on m74 were deleted by exact path (`find -not -type d -delete`, then `rmdir` of the emptied directories), the private runtime folder removed, the test package replaced by the host's previous nightly `26.1126.7275~nightly` (from the host's apt cache), and the lease released with `--verified-clean`. A grep of every text file in this record found no key and no presigned query; the only `AKIA` strings are the key-format regular expressions in `tools/desk2180.py` and `tools/listprefix.py`.

## Tools

`tools/desk2180.py` (adds stage `r2uploads` to the earlier driver), `x11.py` (window sizing, crops, real clicks), `selcheck.py` (clipboard against History), `listprefix.py` (read-only listing, needs `s3_servers.py` from `tools/lab`), `prep_r2.py`, `annotate2180.py`, `annotate-run.sh` (pictures). Raw run output: `m74/driver.log`, `m74/results-uploads.json`, `m74/state.json`.
