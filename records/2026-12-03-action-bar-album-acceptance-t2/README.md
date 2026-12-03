# PR #2300 action bar and album acceptance — T2

2026-12-03 UTC. Exact candidate commit `fd4f2bd11001c5b4ce16cd9f62745d7e3dffa6e7`; tree `16cf43991b9877c8cdf76b838f35577196aac686`. CI run 47022052509: package jobs passed, Linux 26.04 catalog surface-map check failed (CI summary failed). Individually downloaded artifacts, not a rebuilt approximation.

| Desktop | Package | SHA-256 |
|---|---|---|
| Mint 22.3 physical Cinnamon 6.6.9 X11 (:0, 1920×1080) | putgd_26.1203.7977~dev+gfd4f2bd11001_amd64.deb | 1d9926cf0b495c89fee5ae325566a226ab5bb37031ab3fb5dd0318e6e6697f0e |
| Omarchy Hyprland 0.56.2 Wayland (m74 KVM, 1280×800; run 45de8baf-a00b-460b-9f3a-34d21de3229c) | putgd-26.1203.7977-dev+gfd4f2bd11001-x86_64.AppImage | e589cc35b8fb7a3e6668dbbac9148227111f9533cd0167d267b3d3cce42e92e9 |

Both `putgd-cli diagnostics` answered gitCommit/gitTree exactly as above, dirty false, version 26.1203.7977-dev+gfd4f2bd11001. Published comparison: v26.1202.7925-nightly, commit 2efd391a3b251a65568d849220ebad1782b45356, tree ef1ac7d5249474eab454095f6bcaf094d98c8e77. Nightly installed before candidate on Cinnamon; also checked nightly AppImage on the same Omarchy overlay after clearing test publication (SHA-256 280c3486d5c339f2e48b84e870ecad5b5a0b3d81c7230c6865bd9e8707930cea). All captures are cropped to the test application's windows, menus or picker, except copied.png which is the independent synthetic capture result.

## Result table

| Row | Cinnamon X11 | Hyprland Wayland |
|---|---|---|
| T1 | PASS | PASS (host width caveat) |
| T2 | PASS | PASS |
| T3 | PASS | PASS |
| T4 | PASS | PASS functionally (host width caveat) |
| P1 | PASS | PASS |
| W1 | PASS | — not assigned |
| W2 | PASS (text-scale test override) | — |
| W3 | PASS | — |
| W4 | PASS | — |
| W5 | PASS | — |

### Cinnamon

- T1: [idle menu](after-tray.png) contains all 21 named rows, in the specified order, 7 groups. Icon was matched from published ARGB using repo tray_pixels (0.9647, runner-up 0.4784). The native state in ui.snapshot was `native:false` (fallback); album state items 0, label Make an album. Visual menu is XApp's actual popup.
- T2: without destination, clicked Upload files…: chooser inspect open:false, last:null; equivalent ui.show rejected destination_required, destinations:0 with notice text “No upload destination is set up. Add one in Destinations, then try again.” Configured isolated S3 prefix; GTK portal picker opened. [Ctrl-click selection](upload-selected.png), last.paths contained only t2-blue.png and t2-red.png; two [uploaded History rows](upload-history.png), IDs cac77aae-6f57-4939-b4ad-940e9ef853ed and 674f6130-0e6a-4d7c-925f-bdab43bac9b2 respectively. Operation 69af2edf-ff2e-4ca8-a2ab-e1a57be30f42 state completed, copyStatus copied; independently observed final blue shared URL on X11 clipboard. This is each-link behavior (final clipboard holds last link, not a newline list). S3 prefix empty verified after exact-key cleanup.
- Lab correction: initial portal backend had stale user-manager DISPLAY=:2 and failed gtk portal service; first chooser invisible then fallback. Corrected activation environment to real :0, reset/start gtk portal and restarted portal service, no package/compositor change. An attempted path with trailing slash autocompleted to t2-; GTK submitted the incomplete path and showed error. Reopened picker and navigated to the owned images directory (Backspace cleared the autocomplete suffix), successfully selected two files. This is input-driving error, not a grading failure.
- T3/P1: [starts in Pictures](album-start.png); title Make an album from images — put.gd, portal mode openMany. [Shift-click three](album-selected.png); inspect last.paths exactly blue, green, red. [Composer](composer.png) says Added 3 items (3 total), 3 rows, Unfinished album · not shared yet. Separate cancel chooser yielded status cancelled, paths [], draft revision unchanged at 4, zero rows.
- T4: [Continue unfinished album (3 items)](continue-tray.png); ui.snapshot trayMenu album items:3 label exactly matches. Clicking reopened [three rows](continue-composer.png); Discard album returned zero rows, ui.snapshot label Make an album.
- W1: [1440 px](after-window.png) two rows, whole Capture group then Edit/Record, Copy, Upload/Make. All listed primary and split controls visible, no clipping. The spec's enumerated labels are 10 primary controls plus split-arrow targets; the prose calls this 12 buttons.
- W2: [1060 px](w1060.png) no clipped command group. At [1.5× / 1060 px](w1060-150.png) three rows. The Appearance section has Theme only in this build; used the production test environment override PUTGD_TEXT_SCALE=1.5 with a restarted native resident, not an offscreen catalog.
- W3: actual mouse and Alt+Down per button, respectively [Capture](w3-region.png) / [keyboard](w3-region-key.png), [Edit](w3-edit.png) / [keyboard](w3-edit-key.png), [Copy text](w3-copy.png) / [keyboard](w3-copy-key.png), [Upload](w3-upload.png) / [keyboard](w3-upload-key.png), [Album](w3-album.png) / [keyboard](w3-album-key.png). Capture only Repeat last region in the state measured; Upload includes encrypted files for configured S3.
- W4: clicked Copy text split arrow, chose Copy image from region; dragged (180,200) to (340,320) entirely within own synthetic purple ImageMagick fixture. Xclip yielded [160×120 PNG](copied.png), pixel at (80,60) srgb(128,0,128), History count unchanged at 2. No remote upload.
- W5: [two selected rows Make an album](history-select.png); ui.history selectionActions included sharePage. Seeded a single existing draft row, [Add to unfinished album and badge](history-add.png) appeared, no toolbar Page draft button. Discarded.

### Hyprland

- T1: tray_pixels located icon at [1147,8,8,11], score 0.8626, runner-up 0.3243. Right click [top](guest-menu-top.png), scroll [bottom](guest-menu-bottom.png). ui.snapshot diagnostics.trayMenu shows=1, opened=1, visible rows in order: Capture region, Repeat last region, Capture window, Capture monitor, Capture desktop, Capture scrolling region, Capture region & edit, Capture scrolling region & edit, Edit image, Record screen, Copy text from region, Copy image from region, Upload clipboard, Upload files…, Make an album, Make an album from images…, Capture delay: none, Capture output: Nothing is saved or uploaded, Open put.gd, Settings, Quit put.gd. Seven groups. Clipboard history plugin disabled; lab check historyOff:true.
- T2: menu click without destination [notice](guest-no-dest.png), chooser open:false, last:null. Configure separate unique isolated S3 prefix (session credentials kept only in process), open via tray. GTK portal chooser titled Upload files — put.gd; real Ctrl-click [blue/red](guest-upload-selected.png), inspect last.paths exactly /home/lab/Pictures/t2/t2-blue.png and t2-red.png. [History](guest-upload-history.png) two uploaded rows: 49241778-06ae-4eba-b942-e50622dae0f9 and ed2da218-bafa-43aa-92e7-dca025d4bda8. Operation 506703fd-ab94-4c50-bb41-4e8060453c78 state completed, copyStatus copied, copy {copied:2, links:2, separately:true, encrypted:false}. wl-paste independently read final blue link. Exact S3 keys cleaned, prefix empty independently confirmed.
- T3/P1: actual tray click opens [GTK desktop portal in Pictures](guest-album-initial.png), title Make an album from images — put.gd, mode openMany; real Shift-click [three images](guest-album-selected.png). Inspect last.paths exactly blue, green, red. ui.page showed rows=3, note Added 3 items (3 total), unfinished line, no new History records. Cancel after discard: [picker](guest-cancel-before.png), inspect cancelled, paths [], unchanged revision 2 and rows 0.
- T4: [tray continued](guest-continue-menu.png), ui.snapshot label “Continue unfinished album (3 items)” items:3. Click reopened [same composer](guest-continue-composer.png), ui.page open true rows 3. Click Discard album [empty composer](guest-discard.png), state rows 0, label Make an album and [reset tray](guest-reset-menu.png).

## Separate desktop observations (not product code changes)

- **Omarchy's fixed 420 px tray card cuts 'Continue unfinished album (3 items)' and 'Make an album from images…'.** Its actual menu is about 230 px wide; label text elides before the count. [Candidate cut rows](guest-continue-menu.png); [nightly existing cut “Capture scrolling region & edit”](guest-nightly-tray.png) on the same native Hyprland shell. The new rows do not exist in nightly. Functional T4 passed: exact served label and count, successful click, discard, and badge.
- Native compositor tiling puts the main window at 621×750 beside the composer (below its 1060 px minimum); Scrolling region is clipped. [Candidate](guest-tiling-candidate.png) and [nightly](guest-tiling-nightly.png) both exhibit the same clip under the same 621×750 side-by-side tiling. This predates the candidate and is not an assigned W row on Hyprland.

## Before/after pictures for PR

All annotations added with put.gd's own headless editor: editor.open → editor.apply add rectangle #D7263D width 4 → editor.saveCopy. Raw original frames retained.

- [Bar before: v26.1202.7925-nightly](before-window-annotated.png); [bar after: candidate fd4f2bd11](after-window-annotated.png). Both 1440×880 actual Cinnamon app windows.
- [Tray before: nightly](before-tray-annotated.png); [tray after: candidate](after-tray-annotated.png). Native Cinnamon tray popups.

No GitHub PR/issue comments, product changes, or golden modifications. Test uploads were isolated synthetic files, both prefix cleanups confirmed empty. Only the disposable Omarchy overlay is retired. Physical package restored to published v26.1202.7925-nightly.

### Cleanup receipts

- m74 first lock release after nightly shots: 2026-12-03T02-47-44Z-release.json (newest published package).
- m74 final lock release: 2026-12-03T03-14-07Z-release.json; check passed, no new desktop process or package.
- Omarchy t2a2300 stopped, completion manifest copied and SHA-256 matched on host, guarded cleanup dry-run passed and [actual cleanup completed](overlay-cleanup.json) at 03:14:05Z. Golden untouched; wall entry and owned tunnel removed.
