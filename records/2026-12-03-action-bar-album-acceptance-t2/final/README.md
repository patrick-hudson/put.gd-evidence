# T2 final acceptance recheck — a20bd21fa

2026-12-03 UTC. Final candidate head a20bd21facfa8eb8a967d381c23d33c603f1876c, Git tree 587db93c1ec4e13738b89c59c9a2e7192d2720e2. CI run 47038866674's native Ubuntu 24.04 and AppImage package jobs succeeded; non-package sanitizers (clang ASan/UBSan), Build and test under ASan/UBSan, failed. Lead notified. Run 47038257064 was cancelled by lead and its old head was not used.

| Desktop | Exact package | SHA-256 |
|---|---|---|
| Mint 22.3 physical Cinnamon 6.6.9 X11 | putgd_26.1203.8026~dev+ga20bd21facfa_amd64.deb | 2129fda01207be37a540a7839bc950062245e282ed647036e83d3bb292094a19 |
| Omarchy Hyprland 0.56.2 Wayland fresh m74 KVM guest t2f2300, run 6bf50572-baf7-4bc8-93fa-3c77f8136f4e, wall 1280×800 | putgd-26.1203.8026-dev+ga20bd21facfa-x86_64.AppImage | 84f166320fef7039a04f6c4dcf7d71be01d587fa0155be57b7406d638cd9a338 |

Both desktop `putgd-cli diagnostics` answers held the exact commit and tree above, dirty:false, version 26.1203.8026-dev+ga20bd21facfa.

| Row | Cinnamon | Omarchy |
|---|---|---|
| F1 — idle 21 rows / 7 groups; continue / discard | PASS | PASS |
| F2 — picker, 3 images, composer comes to front | PASS | PASS |
| F3 — Nemo drop on album item list | PASS | Not assigned |
| F3b — Nemo drop onto caption | PASS | Not assigned |

## Cinnamon results

- F1: actual XApp tray via repo tray_pixels match .9647 (runner-up .4784). [Idle menu — a20bd21fa](cinnamon-f1-idle.png): 21 rows and 7 groups in order, all new glyphs present. ui.snapshot trayMenu.album {items:0,label:"Make an album",typed:false}. F2 provided the initial 3-item album; after the F3/F3b tests removed the two added rows by exact indexes to restore that 3-item album. Closed composer: [Continue album (3) — a20bd21fa](cinnamon-f1-continue.png), snapshot items:3 and label exact. Click opened composer with three rows. ui.page discard label Discard album, rows:0; after closing composer [reset tray — a20bd21fa](cinnamon-f1-reset.png) showed Make an album, state items:0.
- F2: clicked tray's Make an album from images…, actual GTK xdg-desktop-portal chooser, mode openMany. Used its location field to navigate to the private synthetic image folder. [Real Shift-click of three images — a20bd21fa](cinnamon-final-picker-selected.png). Inspect last.paths exactly t2-blue.png, t2-green.png, t2-red.png. After Open, without any raise/focus command, `xdotool getactivewindow getwindowname` returned Album — put.gd. ui.page inspect open:true rows:3, note Added 3 items (3 total). [Foreground composer — a20bd21fa](cinnamon-final-composer-front.png).
- F3: user-like Nemo drag without modifier from synthetic t2-yellow.png thumbnail (434,315) to the inside of Album item-list viewport below existing rows (1300,620), not header. [Four rows — a20bd21fa](cinnamon-f3.png), note Added 1 item (4 total). ui.page inspect confirmed t2-yellow.png with nonempty copyId and empty caption. Original still exists; pre/post SHA-256 both 41e52041a73dd62b9c87e01458a0492e30e28785aeb36afbd46cf6f73c227710.
- F3b: Nemo drag t2-magenta.png thumbnail (288,315) onto first row's actual caption edit (1200,376), no modifier. [Five rows and unchanged caption — a20bd21fa](cinnamon-f3b.png), note Added 1 item (5 total). ui.page inspect returned 5 rows with nonempty copyId, every caption still empty, including first row. Source still exists; pre/post SHA-256 both ca24ccc9e3f6dcee3ff7fab30a185d8370446bf676c31ef7a8507db8c45b6cb8.

## Omarchy results

- F1: pinned putgd tray icon in fresh overlay; verified Omarchy clipboard history disabled (historyOff:true), icon matched repo tray_pixels .8626 (runner-up .3243). Actual [upper tray — a20bd21fa](omarchy-menu-top.png) and [lower tray — a20bd21fa](omarchy-menu-bottom.png), 7 groups, ui.snapshot diagnostics.trayMenu shows=1 opened=1; 21 visible labels in order: Capture region, Repeat last region, Capture window, Capture monitor, Capture desktop, Capture scrolling region, Capture region & edit, Capture scrolling region & edit, Edit image, Record screen, Copy text from region, Copy image from region, Upload clipboard, Upload files…, Make an album, Make an album from images…, Capture delay: none, Capture output: Nothing is saved or uploaded, Open put.gd, Settings, Quit put.gd. After F2, closed composer, tray [Continue album (3) — a20bd21fa](omarchy-continue.png) complete even in host's 420 px card, matching CLI items:3 and full label. Click reopened [composer — a20bd21fa](omarchy-continue-composer.png), ui.page open:true rows:3, discard rows:0, closed and reopened tray [Make an album — a20bd21fa](omarchy-reset.png), matches CLI items:0. Long Make an album from images… is still ellipsized by host card (known caveat from earlier rounds), but clickable. 
- F2: clicked real tray menu bottom row. Actual [GTK portal, starting in Pictures — a20bd21fa](omarchy-picker-start.png), inspect mode openMany, exact title. [Actual Shift-click selected three — a20bd21fa](omarchy-picker-selected.png), inspect last.paths all three. After Open without any raise/focus command, Hyprland `activewindow -j` returned Album — put.gd, [foreground composer — a20bd21fa](omarchy-composer-front.png) 3 rows, ui.page open:true rows:3 note Added 3 items (3 total). Main window at 621 px beside composer still clips Scrolling region, known nightly tiling limitation outside these rows.

## PR picture

[Annotated Cinnamon tray after — a20bd21fa](after-tray-annotated-a20bd21fa.png). Fresh actual final-head frame, rectangle #D7263D width 4 applied via the final-head put.gd headless editor, source original cinnamon-f1-idle.png. All pictures here show a20bd21fa.

No cloud publication, credentials, product code changes or GitHub PR comments were needed. All drafts discarded. 
Final cleanup: Omarchy guest t2f2300 stopped, evidence copied and hash-verified; guarded retirement [receipt](overlay-cleanup.json) completed 05:18:36 UTC. Golden untouched, wall entry and tunnel removed. m74 original published nightly 26.1202.7925 restored, lease release check passed at 05:18:37 UTC (2026-12-03T05-18-37Z-release.json).
