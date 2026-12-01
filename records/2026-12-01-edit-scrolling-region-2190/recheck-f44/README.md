# PR #2190 — GNOME Wayland recheck of ebccc9a16

2026-12-01 UTC. Host f44 Fedora 44 Workstation, GNOME Shell/Mutter 50.6 native Wayland. Lease acquired 06:22:26Z, owner `pr2190-accept`, session `t3-a69d4003-c913de9054904e7a`. AppIndicator tray host active at acquire. CI [46581736661](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46581736661), head `ebccc9a16f50b99ae11989f7dee29e544aeee407`; resident diagnostics gitCommit `61a3dc3cf40fbf7d97888cf68cf307a2982958fe`, gitTree `86f96c53bb74beb4ea6e0415934de8e5e5fa1a9e`. Native artifact `release-native-fedora44`, `putgd-26.1201.7574~dev+g61a3dc3cf40f-1.fc44.x86_64.rpm`; SHA-256 `be955dfd459e46f600ecc5af8ef74d4d5fe8806a5e6ec59bfc2d598cce9ad720`. Before: `putgd-26.1126.7275~nightly-1.fc44.x86_64` and extension v25 ACTIVE. After installing candidate, user-style logout left GDM greeter; documented lab restart of GDM produced automatic login in session 31167. Confirmed putgd extension version 27 ACTIVE plus AppIndicator ACTIVE. No compositor package touched.

Test used separate synthetic browser profile, local numbered HTML rows, isolated XDG data/config/state and synthetic loopback S3 fixture keys entered via GUI. Pictures from live display wall and annotated by candidate's own headless editor on f44, #D7263D width 4 rectangle/arrow and text caption naming build/tree.

| Check | Result | Observation |
| --- | --- | --- |
| 1 Menus | PASS | Edit scrolling region between Capture region & edit and Edit image; Copy image from region below Copy text from region; Capture region ▾ has Repeat last region then Copy image from region; edit ▾ begins Edit scrolling region. |
| 2 Initial focus | PASS | Full 1,160 × 39,992 px (46.4 MP), end_of_content; 0 frames skipped. Neutral upload-route buttons. Enter opened native GNOME Save a copy chooser; no upload or History. |
| 3 Save and Close | PASS | Native chooser saved long-copy.png (6,797,507 bytes). Panel remains 500 × 254 px (710,430–1210,684); saved line replaces hint, no clipping, Discard→Close. Enter without clicking closed panel; 0 History/S3/PUT. |
| 4 Failed save | PASS | Read-only mode 0500 path refused actual write, editor.saveCopy reports save_failed Permission denied. Red one-line error, same 500 × 236 px panel, entire warning visible. Physical Enter reveals full error popup. | |
| 5 Warning and upload | PASS | Conditional sentence visible when enabled, omitted on next complete capture after disabling via Settings. One click immediately uploaded, no second question; History 1 S3 1 PUT 1, exact note ‘Too large to edit (1,160 × 39,992 px), so it was sent without editing.’ S3 GET byte-identical to saved copy (SHA-256 47963524580c60fea36dbe31f64954bc6abebac7f593762b6dfc677905b81425). | |
| 6 Hotkey | PASS | Packaged GNOME extension v27 active, assigned Ctrl+Shift+F9 in Settings. First press selects, second press during scrolling opens 1,160 × 2,199 editor. | |

Additional local-only route: PASS. Keep in archive creates a second History row, S3 object and PUT count remain one each. Exact note ‘Too large to edit (1,160 × 39,992 px), so it was kept without editing.’ Local archive and uploaded copy identical to saved file.

## Pictures

- [Tray](f44-recheck-tray.png)
- [Capture region menu](f44-recheck-capture-menu.png)
- [Capture region & edit menu](f44-recheck-edit-menu.png)
- [Initial panel, sensitive check on](f44-recheck-panel-before.png)
- [Saved copy, size unchanged](f44-recheck-panel-saved.png)
- [Sensitive check off](f44-recheck-panel-off.png)
- [Failed save](f44-recheck-panel-failed.png)
- [Full error revealed with Enter](f44-recheck-failure-revealed.png)
- [Hotkey assigned](f44-recheck-hotkey-assigned.png)
- [Hotkey editor](f44-recheck-hotkey-editor.png)
- [Keep in archive](f44-recheck-local-panel.png)

Cleanup: Original nightly RPM 26.1126.7275~nightly-1.fc44 restored, commit 2763822436b89f53c47de6d303f8968e33c98e51, tree 1ceab554f2694c8eed2a4184fd73c9baf6550f98. Verified release RPM checksum, only putgd changed in previewed dnf transactions. GDM restart gave session 31229; putgd extension version 25 ACTIVE and AppIndicator ACTIVE. All owned processes ended; private evidence archive gzip verified SHA-256 19429199d526f2ba6dc3bd95d50831401bf0fb1b361e0bc9ebe444fdb2418678. Cleanup passed and lease released 06:39:45Z.
