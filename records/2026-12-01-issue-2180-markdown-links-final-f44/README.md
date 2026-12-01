# Link format and Copy as Markdown on f44, final head of PR #2187 (#2180)

Final real-desktop check of PR #2187 "feat(clipboard): copy upload links as Markdown or HTML" (issue #2180) at head `c9ef58278e0f41aa68d04a8fd98fafea64685e3f`, on f44 only. Tested 2026-12-01 06:40 to 06:50 UTC with the PR's CI package, run 46588131099 (all checks passed; its AppImage job failed on a GitHub token error, which does not touch the native packages): `putgd 26.1201.7566-dev+g693549839c7a`, git commit `693549839c7a653cdae67bcc190cb82767c39470`, the CI merge of the PR head `c9ef58278` into nightly `84ec3512c` (its two parents, read from `refs/pull/2187/merge`; `putgd-cli --version-json` on the host reported it, and every picture's Settings footer or caption shows it). Package: fedora44 RPM `putgd-26.1201.7566~dev+g693549839c7a-1.fc44.x86_64`, sha256 `5b2cbaad…`. Follows the records `2026-12-01-issue-2180-markdown-links` (head `4bc9d1ca7`) and `2026-12-01-issue-2180-markdown-links-final` (k72, head `7e47ddb6e`).

**Result: every check passed. Nothing in put.gd was wrong.**

| Host | Desktop | Session | Input | Clipboard reader |
| --- | --- | --- | --- | --- |
| f44 | Fedora 44, GNOME Shell, light theme (AppIndicator tray host and `putgd@put.gd` enabled, tray host ACTIVE) | Wayland | kernel uinput (`tools/lab/host_input.py`) | `wl-paste` |

Private resident of the installed package: own `XDG_*` folders, short private runtime folder, session environment from a session process, started detached. Destination: live S3 (`us-east-2`, bucket `put.gd`), `linkMode` presigned, `linkValidityDays` 1, prefix `acceptance/f2180-20261201T064038Z-gnome/`, key set 2 stored as session credentials in-process. Addressing `path`, so links look like `https://s3.us-east-2.amazonaws.com/put.gd/acceptance/…/name.png?…` (queries shortened here and covered or off-screen in every picture). Payloads: synthetic PNGs from PIL and a one-line `.txt`.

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
| 5b | same row, **Copy link** in the same menu (setting was Markdown) | bare URL | PASS |
| 5b extra | REAL right-click on the PNG+txt batch row | menu reads "Copy links as Markdown"; choosing it copies two lines | PASS: `[f2180-note.txt](LINK)` then `![f2180-two.png](LINK)`, read with `wl-paste` |
| 3 (new) | `linkFormat` markdown, notifications on; one PNG, notification read from the session bus (`dbus-monitor` on `org.freedesktop.Notifications.Notify`) and photographed from the VNC frames | text "Link copied as Markdown." | PASS: summary `Upload complete`, body `Uploaded. Link copied as Markdown. Click to open in browser.`; clipboard `![f2180-notice.png](LINK)` |
| 4 (new) | Batch row selected, file chosen in the details pane's chooser (`f2180-two.png`), its ⋯ "More file actions" menu, **Copy as Markdown**, real input | that one file's Markdown | PASS: `![f2180-two.png](LINK)` (one line, not the whole batch) |
| (d) | Two single-file rows selected, selection bar ⋯ menu, **Copy 2 links as Markdown**, real input | two Markdown lines | PASS: `![f2180-four.png](LINK)` then `![f2180-three.png](LINK)`, read back with `wl-paste` (not in `results-ui.json`; read by hand) |

Raw records: `f44/` (`driver.log`, `results-*.json`, `state.json`, `notify-monitor.log`). The bus monitor saw two Notify calls with the same text: put.gd's own and GNOME Shell's forwarded copy (`x-shell-sender`).

## Pictures

Annotated with put.gd's own editor (headless resident of the installed package, `editor.open`/`apply`/`saveCopy`), red `#D7263D`; each caption names the build. The History inspector's link field is covered in every History picture; the pasted-text picture shows no query string (clipped off-screen).

| Picture | Shows |
| --- | --- |
| `pictures/f44-settings-link-format-open.png` | Settings → Save & share, Link format dropdown open: Plain link / Markdown / HTML |
| `pictures/f44-settings-link-format-help.png` | the ⓘ help text (a tooltip, so a second picture; it cannot be open together with the dropdown) |
| `pictures/f44-history-row-menu.png` | History row menu: Copy as Markdown, no icon |
| `pictures/f44-history-batch-row-menu.png` | PNG+txt batch row menu: "Copy links as Markdown" |
| `pictures/f44-history-details-more-menu.png` | details pane ⋯ menu with Copy as Markdown, for `f2180-two.png` chosen in the pane |
| `pictures/f44-history-selection-menu.png` | two-row selection's ⋯ menu: "Copy 2 links as Markdown" |
| `pictures/f44-notification-copied-as-markdown.png` | the GNOME notification "Link copied as Markdown." |
| `pictures/f44-pasted-markdown.png` | Markdown pasted into GNOME Text Editor (query strings off-screen) |

## Notes

- Writing a clipboard sentinel with `wl-copy` while a put.gd popup menu is open closes the menu (see the k72 record), so the sentinel was set before every menu opened; every real click copied correctly.
- GNOME starts in the Activities overview, where `wl-paste` gets no focus: the first `uploads` run timed out on its first `wl-paste` and uploaded nothing. One Esc through uinput fixed it; the rerun is the one in `driver.log`.
- After the package install GNOME showed a "Desktop setup: Log out and back in once to finish setting up put.gd" notice (the package's GNOME integration). The extension was already enabled; the notice was dismissed with a real click before the checks.
- GNOME Text Editor reopened leftover drafts from an earlier session (an old `a.txt` from `~/work/qr1618` and two drafts). My first paste landed in that `a.txt` buffer by accident; I undid it (the file on disk was never saved), opened a fresh window and pasted there. Both leftover draft files (one mine, one the earlier f44 run's) were deleted by exact path, and the editor settings (`wrap-text`, `restore-session`) are back at their original `true`.
- The notification banner picture shows the Settings window of the private resident behind it; nothing else of the desktop.
- The f44 desktop lease was held by another session (PR #2190) when I started; I waited for its release (acquired 06:39:59Z).
- The host's earlier package `26.1126.7275~nightly` is no longer in the nightly repo, so the final restore installed that exact RPM from its GitHub release (sha256 matches `SHA256SUMS`). The first step back (to `26.1130.7495~nightly`) made the lock's release refuse, because the package differed from the one at acquire.

## Cleanup

All 6 uploaded objects were deleted through put.gd (`delete.prepare`, `delete.confirm`, remote status `removed` on every row); a read-only listing with key set 2 afterwards found 0 objects and 0 incomplete multipart uploads under `acceptance/f2180-` (`tools/listprefix.py`). The resident was stopped with `ui.quit` (its PID was gone), the uinput service stopped, the private runtime folder, sockets and scratch files removed file by file, the test package replaced by the host's previous `26.1126.7275~nightly` (the only package changed), and the lease released with `--verified-clean`. No credential or full presigned link is in this record (grep on every file).

## Tools

`tools/desk2180.py` (checks; `notify` stage, `--row KEY:INDEX`; VNC port 5901 on f44), `inp.py` (uinput input), `prep.py` and `annot-spec.json` (crops, covers, captions, annotation shapes), `annotate2180.py` (put.gd's editor), `listprefix.py`. The raw desktop frames are not published; the pictures are crops of put.gd's windows, the banner and the paste target.
