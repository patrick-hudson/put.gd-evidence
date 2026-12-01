# PR #2190 — Cinnamon X11 recheck of ebccc9a16

Date 2026-12-01 UTC. Host m74, Linux Mint 22.3, Cinnamon 6.6.9/Muffin 6.6.3 native X11. Lease owner `pr2190-accept`, session `t3-a69d4003-c913de9054904e7a` acquired 06:00:08Z after previous owner's clean release. CI run [46581736661](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46581736661), head `ebccc9a16f50b99ae11989f7dee29e544aeee407`. Actual native resident gitCommit `61a3dc3cf40fbf7d97888cf68cf307a2982958fe`, gitTree `86f96c53bb74beb4ea6e0415934de8e5e5fa1a9e` (only docs/changelog differ from the PR head). CI artifact release-native-ubuntu24.04, `putgd_26.1201.7574~dev+g61a3dc3cf40f_amd64.deb`, SHA-256 `818a14e2e5c04e0ef8faa53007f50b19de7b1ac8fe538441c0139267d91d06a0`. Original installed nightly `26.1126.7275~nightly`.

Used synthetic local numbered rows in separate browser profile, loopback synthetic S3 with manually entered session fixture keys, and private XDG config/data/state. Screenshots are cropped from native desktop visible wall and annotated using candidate's own editor, isolated headless resident on m74, #D7263D rectangle and arrow width 4, caption build and tree. Previous records remain unchanged.

| Check | Result | Observation |
| --- | --- | --- |
| 1 Tray + menus | PASS | Edit scrolling region directly below Capture region & edit and above Edit image; Copy image from region below Copy text from region. Capture region dropdown contains Copy image from region; edit dropdown starts Edit scrolling region. |
| 2 Initial focus | PASS | 1,240 × 39,981 px (49.6 MP), reached end_of_content, zero skipped frames. All three upload-route buttons neutral. Physical Enter opens Save a copy chooser; no History or PUT. Native portal did not reply, then product opened its Qt fallback chooser (editor.inspect confirmed fallback). |
| 3 Successful save | PASS | Saved long-copy.png (7,399,235 bytes), hint replaced with green Saved name, panel remains 500 × 254 pixels (709,393 to 1209,647) without clipping. Discard→Close; physical Enter closes; zero History/S3/PUT. |
| 4 Failed save | PASS | Real read-only private directory mode 0500; editor.saveCopy replies save_failed Permission denied. One red error line, card retains 500 × 235 px and unchanged warning. Enter opens full error popup. |
| 5 Conditional warning / upload | PASS | Enabled warning visible; turned off via Settings → Text & redaction, next complete capture omits sentence. Single click Upload without editing immediately sends, History 1/S3 1/PUT 1; exact note ‘Too large to edit (1,240 × 39,981 px), so it was sent without editing.’ Independent S3 GET byte-identical to saved copy, SHA-256 5d56483ba2516addcecb7e3f8fcf092f821617f1b80aacf00d476987fbfdff8c. |
| 6 Hotkey | PASS | Ctrl+Shift+F9 assigned in Settings, first press selects, second during active scrolling opens the 1,240 × 1,886 editor. |

Additional local-only route: PASS. Keep in archive button produced a second History row while S3 object and PUT counts stayed at one each. Exact note ‘Too large to edit (1,240 × 39,981 px), so it was kept without editing.’ Archive PNGs and S3 GET have the same SHA-256 as the saved copy.

## Pictures

- [Tray](m74-recheck-tray.png)
- [Capture region menu](m74-recheck-capture-menu.png)
- [Capture region & edit menu](m74-recheck-edit-menu.png)
- [Initial panel, sensitive check on](m74-recheck-panel-before.png)
- [Saved copy, size unchanged](m74-recheck-panel-saved.png)
- [Sensitive check off](m74-recheck-panel-off.png)
- [Failed save](m74-recheck-panel-failed.png)
- [Full error revealed with Enter](m74-recheck-failure-revealed.png)
- [Hotkey assigned](m74-recheck-hotkey-assigned.png)
- [Hotkey editor](m74-recheck-hotkey-editor.png)
- [Keep in archive](m74-recheck-local-panel.png)

Cleanup: Original nightly 26.1126.7275~nightly restored (gitCommit 2763822436b89f53c47de6d303f8968e33c98e51; tree 1ceab554f2694c8eed2a4184fd73c9baf6550f98); only putgd changed. All owned processes stopped, cleanup check passed and lease released at 06:11:16Z. Private evidence archive gzip verified, SHA-256 64fa97213ea54209f9daa2f2a962c88f203014bdd51c9fd601ea866d663dcd54.
