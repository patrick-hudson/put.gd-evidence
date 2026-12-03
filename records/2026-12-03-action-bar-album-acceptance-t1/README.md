# PR #2300 action bar, tray and album acceptance — T1

Tested 2026-12-03 UTC. Native packages from CI run [47022052509](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/47022052509), commit `fd4f2bd11001c5b4ce16cd9f62745d7e3dffa6e7`, tree `16cf43991b9877c8cdf76b838f35577196aac686`. Build `26.1203.7977-dev+gfd4f2bd11001`. The package jobs succeeded; the overall run was red on the Linux 26.04 surface-map/catalog check, not a native package build failure. Lead authorized continuing with those exact packages. Not release acceptance for other builds.

| Desktop | Session | Package and SHA-256 | Identity |
| --- | --- | --- | --- |
| k72 Kubuntu 26.04 Plasma Wayland, physical | 1920 × 1080 | putgd_26.1203.7977~dev+gfd4f2bd11001_amd64.deb; `388ec2b04123a3affa0c90ab5807e1136d763ffc880af9d8d83e95bf3aa037e8` | [diagnostics](kde-build.json) |
| f44 Fedora 44 GNOME Wayland, physical | 1920 × 1080, AppIndicator active, watcher host registered | putgd-26.1203.7977~dev+gfd4f2bd11001-1.fc44.x86_64.rpm; `ab90943d2df38de2846deee5f4a672ac3f9f98426b3b151346840d084c4e8a26` | [diagnostics](f44-build.json) |
| d69 Fedora 45 Budgie 10.10.3/labwc Wayland guest | KVM, 1280 × 800, unlocked disposable golden | putgd-26.1203.7977~dev+gfd4f2bd11001-1.fc45.x86_64.rpm; `27ced642faebd4a9b73b2f82c493142142f85b0e7229710c17cf8235d2dea7a7` | [diagnostics](budgie-build.json), [run](budgie-state.json) |

Before comparison: published nightly `v26.1202.7925-nightly`, commit `2efd391a3b251a65568d849220ebad1782b45356`, tree `ef1ac7d5249474eab454095f6bcaf094d98c8e77`, native Ubuntu 26.04 DEB, verified installed build on k72. Candidate was upgraded after nightly before shots. All evidence below is native VNC/real GUI input except agent calls for supported app operations and headless annotations on actual cropped GUI frames. No mock desktop acceptance.

## Row scores

| Row | KDE Wayland | GNOME Wayland | Budgie Wayland |
| --- | --- | --- | --- |
| T1 | PASS | PASS | PASS |
| T2 | PASS | PASS | PASS |
| T3 | PASS | PASS | PASS |
| T4 | PASS | PASS | PASS |
| T5 | PASS | — | — |
| P1 | PASS | PASS | PASS |
| A1 | FAIL (foreground only; data/feedback/badge PASS) | — | — |
| A2 | PASS (both added; foreground caveat below) | — | — |
| A3 | PASS | — | — |
| A4 | PASS | — | — |
| A5 | PASS (S3 Edit as new album) | — | — |
| A6 | PASS | — | — |
| W1 | PASS | — | — |
| W2 | PASS (native 1.5× test override) | — | — |
| W3 | PASS | — | — |
| W4 | PASS | — | — |
| W5 | PASS | — | — |

### Tray and portal on all three

- T1: real native menu displays 21 unconditional rows in order, six separators/7 groups; [KDE](kde-tray1.png), [GNOME](f44-t1.png), [Budgie](budgie-t1.png). [CLI comparison](tray-layout-comparison.jsonl) exactly matches the repository's `TRAY_LAYOUT` on all three; [tray pixel OCR](tray-pixel-ocr.jsonl) aligns all 21 on GNOME/Budgie and 20/21 on KDE (the remaining row was visually read and CLI-matched). Each panel's natural menu style is preserved.
- T2: tray Upload files… with no destination refuses with a notice and does not open a picker: [KDE](kde-t2-nodest.png), [GNOME](f44-t2-nodest2.png), [Budgie](budgie-no-dest.png). After adding an isolated S3 destination, choose two synthetic PNGs with Ctrl-click in the desktop's chooser. [KDE result](kde-t2-result.png), [both links copied notice](kde-t2-upload-notice.png), [CLI](kde-t2-cli.jsonl); [GNOME result](f44-t2-result2.png), [CLI](f44-t2-cli.jsonl); [Budgie result](budgie-t2-history.png), [notice](budgie-t2-result.png), [CLI](budgie-t2-cli.jsonl). Each uploads two items. The existing default `each_link` copies both links one at a time, leaving the final link on the clipboard; no requirement for a two-link clipboard list in this mode. The no-destination redirect change is outside this head.
- T3/P1: title reported by `ui.fileDialog albumImages inspect` is “Make an album from images — put.gd”; Pictures initial folder; select 3 images with Shift/Ctrl-click; all 3 paths arrive, 3 rows; reopening and cancelling returns `last.status = cancelled`, preserves the revision/items. The actual chooser was portal on each host: KDE Plasma Qt/KDE backend [picker](kde-t3-picker.png), [selection](kde-p1-selected.png), [composer](kde-t3-composer.png), [CLI](kde-t3-cli.jsonl); GNOME GTK4/Files chooser [picker](f44-t3-picker2.png), [selection](f44-p1.png), [composer](f44-t3-result2.png), [CLI](f44-t3-cli.jsonl); Budgie GTK3 chooser [picker](budgie-t3-picker.png), [selection](budgie-p1.png), [composer](budgie-t3-result.png), [CLI](budgie-t3-cli.jsonl). GNOME composer has a scrollable item list; CLI verifies all three.
- T4: close the composer, select Continue unfinished album (3 items) on the tray; three rows reopen. Discard album restores Make an album. [KDE menu](kde-t4-tray.png), [reopened](kde-t4-reopen.png), [reset](kde-t4-reset.png), [CLI](kde-t4-cli.jsonl); [GNOME menu](f44-t4-2.png), [reopened](f44-t4-reopened2.png), [reset](f44-t4-reset2.png), [CLI](f44-t4-cli.jsonl); [Budgie menu](budgie-t4-menu.png), [reopened](budgie-t4-reopen.png), [reset](budgie-t4-reset.png), [CLI](budgie-t4-cli.jsonl).
- T5: KDE idle unconfigured tray has no encrypted file action. It appears after the S3 Test upload and link returns encrypted check `passed` ([tray](kde-t5-passed.png), [CLI](kde-t5-passed.jsonl)). Set encryption On and change destination prefix inside the isolated test prefix: check becomes `changed/untested`. Select encrypted files via tray. [Untested tray](kde-t5-untested2.png), [Encrypted links card](kde-t5-card.png), [CLI](kde-t5-untested.jsonl); no picker opened and History count stayed unchanged. No secret value was revealed.

### Album end-to-end, KDE

- A1: cleared only two owned local History rows from the baseline test. Open album images picker, choose All files, Shift-click notes.txt and three PNGs. `ui.fileDialog inspect` returned all four paths, `ui.page inspect` three image rows, notes exactly “Added 3 items (3 total).” and “1 left out: notes.txt (not an image).” History total zero. [Composer](kde-a1-present.png), [badge/tooltip](kde-a1-badge.png), [CLI](kde-a1-cli.jsonl).
- **A1 focus defect:** on this second picker opening (after first T3/Discard), the KDE portal closed but composer was not in front, even on a subsequent frame. [Observed frame](kde-a1-focus-failure.png) shows the badge 3 and empty History, no visible composer while CLI returned `ui.page inspect` open with three items. Click Make an album to raise it, then exact feedback appears. This is scored FAIL for the requested immediate composer presentation, not for local adding, filtering or badge. New route absent on published nightly; same-path comparison not applicable. Repro: T3 select 3, close and discard; set S3 destination, select All files and 3 PNGs plus notes.txt. Final UI after explicit bar click is correct. The initial tray-open T3 showed composer normally.
- A2: drag yellow image from Dolphin onto composer list; four rows ([frame](kde-a2-four.png)); drag purple image onto bar Make an album; badge 5, CLI five rows ([CLI](kde-a2-cli.jsonl)) and original file remained on disk. Both images were added. After bar drop, main window stayed in front with badge 5 ([frame](kde-a2-focus-after-drop.png)); opening composer showed the five rows. Same new action absent from published nightly.
- A3: deleted the exact selected source `/home/patrick/work/ab2300t1/pics/t1-1.png`, verified absent; composer still had all five rows/previews ([frame](kde-a3-before.png), [pre-share CLI](kde-a3-pre.json)). S3 destination connection + encrypted check passed. Clicked Share album. One History row Album · 5 items uploaded, badge cleared, link matched wl-paste, [frame](kde-a3-share.png), [notice](kde-a3-share-notice.png), [CLI](kde-a3-post.jsonl).
- A4: History Open in real Firefox default browser, temporarily selected as system default and restored afterward. [Shared URL and all five synthetic images](kde-a4-all.png). Legacy recipient title “put.gd page” is intentionally outside this PR.
- A5: S3 offers **Edit as new album** (new link), not in-place Edit album. Click, verify unfinished line “Unfinished album · not shared yet · from Album · 5 items”, five rows and badge count 5 in CLI, change first caption to “Edited”, click Share album. [Composer](kde-a5-edit.png), [CLI](kde-a5-edit.jsonl), [History new link](kde-a5-published.png), [Firefox new URL and all five images with Edited caption](kde-a5-browser-all.png), [manifest](kde-a5-manifest.json). This exercises the new-link variant explicitly requested by A5. Exact in-place edit is not offered by this S3 destination and was not claimed.
- A6: immediately after second publication, `find /home/patrick/work/ab2300t1/data/putgd/album-copies -maxdepth 1 -type f -print` returned no files; draft empty, zero rows and badge 0, [CLI](kde-a5-a6-post.jsonl).

### Window, KDE

- W1 [default 1440 px](kde-after-bar.png) 12 visible buttons, two rows: Capture, then other three groups. No clipping/eliding.
- W2 [1060 px at 1×](kde-w2-1060.png); [1060 px at 1.5×](kde-w2-large1060.png) three intact groups/wrap rows, no clipping/eliding. App's Settings → General → Appearance has theme only ([frame](kde-w2-appearance.png)), so relaunched this exact native candidate with documented `PUTGD_TEXT_SCALE=1.5` test hook; physical display and window resizing, not catalog/offscreen.
- W3 mouse and Alt+Down all five; opening mouse submenu, Esc to return focus, Alt+Down opened same menu with highlighted first available entry. [Region mouse](kde-w3-region.png) / [key](kde-w3-key-region.png), [edit mouse](kde-w3-edit.png) / [key](kde-w3-key-edit.png), [copy mouse](kde-w3-copy.png) / [key](kde-w3-key-copy.png), [upload mouse](kde-w3-upload.png) / [key](kde-w3-key-upload.png), [album mouse](kde-w3-album.png) / [key](kde-w3-key-album.png).
- W4 Copy image from region selected a 112×68 synthetic thumbnail visible in our own Dolphin window. `wl-paste --type image/png` produced [clipboard PNG](kde-w4-clipboard.png), History total remained 4 [CLI](kde-w4-cli.jsonl).
- W5 History no separate Page draft button; select two owned local History images: [Add to unfinished album](kde-w5-unfinished.png) when draft has one, [Make an album](kde-w5-empty.png) after discard, both enabled. No Page draft toolbar button.

## PR picture captions

All annotations from put.gd's own editor, headless isolated resident (`editor.open`, `editor.apply` rectangle/arrow/text in #D7263D width 4, `editor.saveCopy`, `editor.cancel`). Only actual lab GUI frames are annotated.

1. Command band 1440 px: [nightly 26.1202.7925](kde-before-full.png) vs [candidate fd4f2bd11](kde-after-bar.png), red boxes around four whole groups.
2. Native tray: [nightly 26.1202.7925](kde-before-menu.png) vs [candidate fd4f2bd11](kde-after-tray.png), red box around new Upload/Make group.
3. [Candidate fd4f2bd11 — count badge and tooltip](kde-album-badge.png).
4. [Candidate fd4f2bd11 — composer with local images, Add images… and left-out notice](kde-composer.png).
5. History toolbar with an unfinished single-item album: [nightly 26.1202.7925 Page draft (1)](kde-before-history.png) vs [candidate fd4f2bd11 without Page draft toolbar button](kde-after-history.png), arrow where it was.

## Lab recovery and cleanup

All remote SSH connections pinned and batch-mode. Session sockets 50 UTF-8 bytes on physical hosts; native guest 33 bytes, QMP and VNC sockets 54 bytes. First d69 launch stopped before allocating a disk because the exported runner lacked its diagnostics socket checker (the runner reported empty socket-length error). Added exact committed diagnostics tools, measured both paths 54 bytes, launched with same parameters (see [first attempt](budgie-launch-first-attempt.json), [corrected launch](budgie-launch-retry.json)). No golden mutated. VM visible on wall during launch/testing. Fedora 44 wall stream initially stale from earlier campaign, recovered by restarting only its VNC unit; AppIndicator had become inactive after installing the package, re-enabled and verified active/watch host registered before T1. No stale frame used as acceptance.

Independent UUID-scoped prefixes under the shared authorized S3 test bucket were used on each desktop; all generated objects removed and prefix listings empty; exact temporary keychain references removed. No policy/versioning changes. k72 restored browser MIME configuration byte-for-byte. App quit on each. Physical package restore: k72 baseline nightly; f44 newest repo nightly 26.1202.7925. d69 VM stopped, 22 cropped/CLI evidence files verified by SHA-256 against export, guarded cleanup completed ([retirement receipt](budgie-retirement.json)), owned VNC tunnel stopped and only its wall tile removed.

Desktop leases released: k72 baseline 02:47:56Z, k72 candidate 03:12:10Z; f44 03:18:18Z; d69 03:26:48Z (all 2026-12-03 UTC). All release checks successful. No product code or GitHub PR/issue edits.
