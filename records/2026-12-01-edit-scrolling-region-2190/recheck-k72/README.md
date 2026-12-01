# PR #2190 — Plasma Wayland recheck of ebccc9a16

Date: 2026-12-01 UTC. Host k72, Kubuntu 26.04.1, Plasma/KWin 6.6.6 native Wayland. Lease owner `pr2190-accept`, session `t3-a69d4003-c913de9054904e7a`, acquired 05:30:25Z. No other desktops accessed. CI [46581736661](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46581736661), PR head `ebccc9a16f50b99ae11989f7dee29e544aeee407`. CI merge parent includes that exact head: actual resident diagnostics gitCommit `61a3dc3cf40fbf7d97888cf68cf307a2982958fe`, gitTree `86f96c53bb74beb4ea6e0415934de8e5e5fa1a9e`; the merge adds only documentation and changelog files compared with the PR head. Native artifact `release-native-ubuntu26.04`, `putgd_26.1201.7574~dev+g61a3dc3cf40f_amd64.deb`, SHA-256 `b75800d93d3814a714abc55ba31b0dd7f6619f904c242503bfb21e9f0ae93dcd`. Nightly package before test: `26.1126.7275~nightly` (commit 2763822436b89f53c47de6d303f8968e33c98e51).

Using private synthetic 40,000 px and 3,000 px test pages in the new Firefox profile, isolated XDG configuration/state, loopback synthetic S3 only. The before/after card and error witness are cropped from the visible native desktop, and captioned with the candidate's own editor via a separate headless resident on k72, red #D7263D 4 px rectangle/arrow and text. Parent record's original failed-build evidence is unchanged.

| Check | Result | Observation |
| --- | --- | --- |
| 1 Tray and menus | PASS | Edit scrolling region is between Capture region & edit and Edit image; Copy image from region is directly below Copy text from region; Capture region dropdown has Copy image from region after Repeat last region; edit dropdown starts Edit scrolling region. |
| 2 Default and Enter | PASS | Full 1,160 × 39,995 px (46.4 MP), end_of_content, zero skips. All buttons neutral. Enter without any focus changes opens Save a copy chooser; zero History/S3/PUT. |
| 3 Save and Close | PASS | Native chooser saves long-copy.png (7,369,462 bytes); panel retains 500 × 254 px bounds (710,387–1210,641), entire summary intact. Saved long-copy.png replaces hint; Discard becomes Close. Enter closes and counts remain zero. |
| 4 Failed save | PASS | CLI editor.saveCopy to owned dir mode 0500 returns save_failed Permission denied, panel displays single red line without clipping and stays same size (500 × 235 px); pressing Enter with no intervening click reveals full error. |
| 5 Sensitive conditional / upload | PASS | Sensitive-check enabled shows sentence, toggled off using Settings → Text & redaction and second full capture omits it. First click started correct pipeline but fixture credentials had not actually been stored (unsupported CLI credentials entry), so operation was partial with credential_setup_required. Entered synthetic credentials in Destinations, retried successfully, then performed separate fresh full capture to prove direct upload. One click, no further question: History 2, S3 2, PUT 2; completed note exactly ‘Too large to edit (1,160 × 39,995 px), so it was sent without editing.’ Both GETs byte-identical to saved copy (SHA-256 b50414d47a917e19c216013275941a2a2af8b0a75caa94345dcf4c92b8d86fae). |
| 6 Hotkey | PASS | Ctrl+Shift+F9 recorded in Settings, first press selects, second during scrolling opens the 1,160 × 2,124 editor. | |

Additional local-only route: PASS. At the full long page, Keep in archive appeared as the primary local action. Clicking it made History 3, S3 2, PUT 2. The operation note was ‘Too large to edit (1,160 × 39,995 px), so it was kept without editing.’ Local archive bytes matched the saved copy.

## Pictures

- [Tray](k72-recheck-tray.png)
- [Capture region menu](k72-recheck-capture-menu.png)
- [Capture region & edit menu](k72-recheck-edit-menu.png)
- [Initial panel, sensitive check on](k72-recheck-panel-before.png)
- [Saved copy, size unchanged](k72-recheck-panel-saved.png)
- [Sensitive check off](k72-recheck-panel-off.png)
- [Failed save](k72-recheck-panel-failed.png)
- [Full error revealed with Enter](k72-recheck-failure-revealed.png)
- [Hotkey assigned](k72-recheck-hotkey-assigned.png)
- [Hotkey editor](k72-recheck-hotkey-editor.png)
- [Keep in archive](k72-recheck-local-panel.png)

Cleanup: Nightly 26.1126.7275~nightly restored, commit 2763822436b89f53c47de6d303f8968e33c98e51; transaction preview showed only putgd. All owned resident, browser and fixture processes stopped. Cleanup check passed, lock released at 05:46:11Z. Private evidence archive gzip verified (SHA-256 c89c4664db6f358cc91399505ff0dfad842a7571b8717cfbd57edcb52194ecd2).
