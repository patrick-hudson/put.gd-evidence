# T2 fixed-head recheck, 2026-12-03 UTC

Candidate 5943772628876aac0193c92e1f58119f5d8ef5bf, Git tree 7097d2b0a990ea3f826e5e7e30b0fcff1d790619. CI run 47029613740 passed (including required CI summary). Running diagnostics on both desktops returned the exact commit and tree, dirty false, version 26.1203.7998-dev+g594377262887.

| Desktop | Exact package | SHA-256 |
|---|---|---|
| Mint 22.3 physical Cinnamon 6.6.9 X11 | putgd_26.1203.7998~dev+g594377262887_amd64.deb | 75b951f6ebe44ce57835af844c25fbae2e4ae05be144b66b06d9acba515bea44 |
| Omarchy Hyprland 0.56.2 Wayland, m74 KVM fresh guest t2r2300 (run 6c00543a-3938-46d4-a9e3-19542ca4071e) | putgd-26.1203.7998-dev+g594377262887-x86_64.AppImage | 0bbd1dec6be05f63314b5bbc0f3b22f5cf4509770acef0b87dabef904634bd23 |

| Test | Cinnamon | Omarchy |
|---|---|---|
| R6 — Continue album (3) | PASS ([tray](r6-cinnamon.png)) | PASS ([tray](r6-omarchy.png)) |
| R7 — tray glyphs | FAIL ([idle](r7-idle.png), [encrypted row visible](r7-encrypted.png)) | Not assigned |

R6: each resident received three synthetic PNGs via `page.addToDraft`, response added:3, `ui.snapshot.diagnostics.trayMenu.album` was {items:3,label:"Continue album (3)",typed:false}. The actual native tray drew the complete text including count. On Omarchy, right-click actual registered icon, then scroll the 420 px card. Click Continue album (3): composer reopened, ui.page inspect open:true rows:3. Discard returns rows:0. [Previous vs fixed-head Omarchy tray side by side](r6-omarchy-before-after.png), left prior candidate fd4f2bd11, right fixed head 594377262. Long **Make an album from images…** still elides in the host's menu, deliberately unchanged. No publication or credentials were needed.

R7: on Cinnamon actual XApp menu in the fixed head, Upload files…, Make an album, and Make an album from images… still have no glyphs. Existing Capture region, Repeat last region, Capture window, etc. have visible glyphs. Configured an isolated no-credentials S3 presentation fixture with region route to that profile and encrypt mode on, check not passed; `diagnostics.capabilities.encryptedRegion` was {checkRequired:true,profileId:"t2-tray-test",shown:true}. Actual menu displayed Capture region (encrypted) and Upload encrypted files… but neither displayed a lock. No upload or check triggered. Exact prior candidate idle menu and fixed head idle menu are visually identical; new rows are not present in published nightly. Prior nightly encrypted-row icon was not measured.

Likely source mismatch (no code changed): TrayController.cpp builds each fallback menu QAction with data `traymenu::name(child)` (e.g. trayUploadFiles, trayAlbum, trayAlbumImages, trayRegionEncrypted); retintMenu maps by action IDs (upload-files, album, album-images, region-encrypted). The newly added map keys are not the QAction data in Cinnamon's Qt fallback path. Lead notified.

[Fresh annotated after tray](after-tray-annotated.png), fixed head 594377262. Rect #D7263D width 4 added with own headless editor (editor.open, editor.apply, editor.saveCopy). Its raw frame [r7-idle](r7-idle.png) and annotation retain the actual failed glyph state, not an illustration of intended behavior.

Cleanup: the new Omarchy guest was stopped and its evidence copied and hash-verified; guarded dry run and [overlay retirement](overlay-cleanup.json) completed at 04:05:47 UTC. Golden untouched, wall entry and tunnel removed. m74 restored to nightly 26.1202.7925 and lease released at 04:05:49 UTC (2026-12-03T04-05-49Z-release.json).
