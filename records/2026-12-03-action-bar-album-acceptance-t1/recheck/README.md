# PR #2300 fixed-head recheck — T1

Tested 2026-12-03 UTC on exact CI run [47029613740](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/47029613740) head `5943772628876aac0193c92e1f58119f5d8ef5bf`, tree `7097d2b0a990ea3f826e5e7e30b0fcff1d790619`. Foreground `gh run watch 47029613740 --interval 120 --exit-status` returned 0; CI summary passed. Both native package jobs passed.

| Host | Package | SHA-256 | Running identity |
| --- | --- | --- | --- |
| k72 Kubuntu 26.04 Plasma Wayland physical | putgd_26.1203.7998~dev+g594377262887_amd64.deb | `b7ee91ba51f9617d325f34458c26f89dc75b654248107c851333a5d70cb4b6d0` | [diagnostics](kde-build.json) |
| f44 Fedora 44 GNOME Wayland physical | putgd-26.1203.7998~dev+g594377262887-1.fc44.x86_64.rpm | `b726ffbcc0a5942f83cf61b7ee2446535cf170ba6a74f34cbbe0e84047facb36` | [diagnostics](f44-build.json) |

Verified each package checksum on the host and installed native candidate. Both running diagnostics match exact commit and tree. Real 1920×1080 physical sessions and native pickers, no offscreen substitute. GNOME AppIndicator became inactive after package setup; enabled again and confirmed ACTIVE with registered host before test ([receipt](f44-trayhost-active.txt)).

## Results

All seven assigned cells **PASS**. Only R6 assigned on GNOME.

| Row | KDE | GNOME | Evidence |
| --- | --- | --- | --- |
| R1: picker raises composer automatically | PASS | — | [Already open](r1-open-after.png), [Previously closed](r1-closed-after.png) |
| R2: Dolphin drop raises composer, keeps file | PASS | — | [Drop result](r2-after.png), [same source SHA and one row](r2-retry-source-after-cli.txt) |
| R3: no-destination upload opens Destinations | PASS | — | [Bar](r3-bar-dest.png), [tray](r3-tray-dest.png) |
| R4: conflicting encrypted picker refused | PASS | — | [Picker still open](r4-after-refusal.png), [refusal](r4-refusal.jsonl), [upload](r4-result.png) |
| R5: both actions disabled during slow add | PASS | — | [Before](r5-before.png), [during](r5-during.png), [after](r5-after.png), [CLI samples](r5-poll.jsonl) |
| R6: Continue album (3), then Make an album | PASS | PASS | KDE [live](r6-kde-live.png)/[reset](r6-kde-reset.png), GNOME [live](r6-f44-live.png)/[reset](r6-f44-reset.png) |

### R1 — exact foreground fix

On KDE, opening Make an album created an empty visible composer ([before](r1-before-open.png)). With the composer already open, selected Make an album from images… from the tray and chose one small synthetic PNG in the [native portal picker](r1-open-picker.png). No click after choosing; composer came to the foreground on its own and displayed one row ([frame](r1-open-after.png), [CLI](r1-open-cli.jsonl)). Closed the composer ([frame](r1-closed-before.png)); used Make an album ▾ → Make an album from images… and selected two additional images ([picker](r1-closed-picker.png)). Composer foreground automatically with 3 items; [frame](r1-closed-after.png), [CLI](r1-closed-cli.jsonl). Confirmed after two seconds without intervening pointer input. The old candidate's foreground failure is fixed on these two paths.

### R2 — real drag from Dolphin

With the empty composer open after Discard, opened Dolphin on the owned scratch images directory. An initial drag travelled through Dolphin's breadcrumb bar and activated its folder menu; no drop reached put.gd. Moved Dolphin to the left, then dragged yellow t1-4.png directly from its thumbnail to bar Make an album. On release the new entry was copied and the composer surfaced by itself; no click afterward ([frame](r2-after.png)). Before/after SHA-256 of the same absolute source path match exactly ([before](r2-source-before.txt), [after and CLI](r2-retry-source-after-cli.txt)). Source remained in Dolphin's directory.

### R3 — no destination

Fresh configuration with no destination. Bar Upload clipboard ▾ → Upload files… displays Destinations and the no-destination explanation dialog ([frame](r3-bar-dest.png)); `ui.fileDialog uploadFiles inspect` open false ([CLI](r3-bar-cli.jsonl)). Closed explanation, returned to History; same tray action opens Destinations and shows explanation ([frame](r3-tray-dest.png)), no picker, profiles empty ([CLI](r3-tray-cli.jsonl)).

### R4 — picker conflict

Configured separate live S3 destination with credentials loaded strictly in process through the private stdin bridge. Test upload and encrypted-link check passed ([receipt](s3-setup.txt)). Opened plain Upload files… picker; while open invoked `putgd-cli ui.show '{"view":"uploadFiles","encrypt":true}'`. Exact response `ok:false,error.code:"file_dialog_open"`; original portal chooser remains open with `encrypt:false` before and after ([CLI](r4-refusal.jsonl), [still open](r4-after-refusal.png)). Selected two owned PNGs via Ctrl-click. Both uploaded, plain `https://put.gd/` links without encryption fragments, and operation copyStatus copied; [History](r4-result.png), [completion notice](r4-notice.png), [CLI](r4-uploaded-cli.jsonl).

### R5 — live slow add

With one small item and S3 destination verified, Share album and Discard album were both enabled ([frame](r5-before.png), [CLI](r5-before-cli.json)). Added ten synthetic 2000×1000 RGB random-noise PNGs (6,003,070 bytes each) through the real portal, Shift-click selecting all ten ([picker](r5-picker.png)). Captured VNC burst and simultaneous read-only CLI samples. At ~987 ms after click, the real composer visibly says Adding 10 images…; both Share album and Discard album are greyed out ([frame](r5-during.png)). All 17 CLI samples where `adding:true` had `shareEnabled:false` and `discard.enabled:false`; elapsed 506–1313 ms relative to poll start. On completion all ten were added (11 total), both controls enabled again, no ongoing add ([frame](r5-after.png), [CLI](r5-after-cli.jsonl)). Discarded instead of publishing the large album. The exact owned album-copies folder contained no file afterward.

### R6 — corrected title

KDE: R1 left three items; closed composer, opened real native tray and saw Continue album (3), selected it and clicked Discard album. Tray text returned to Make an album; [live frame](r6-kde-live.png), [reset frame](r6-kde-reset.png), [CLI](r6-kde-cli.jsonl).

GNOME: seeded the three synthetic local paths using `page.addToDraft`, verified exact 3 rows ([seed](r6-f44-seed.jsonl)). AppIndicator active and real native tray opened: Continue album (3). Clicking opened all three items ([composer](r6-f44-composer.png)); Discard album returned row to Make an album. [Live](r6-f44-live.png), [reset](r6-f44-reset.png), [CLI](r6-f44-cli.jsonl).

## Cleanup

S3 isolated UUID prefix emptied and temporary exact keychain reference deleted. Draft discarded and no unreferenced copies remained. Both residents quit and native packages restored to published nightly `26.1202.7925`. k72 lock released 04:07:45Z; f44 lock released 04:09:38Z. Both verified free after. No new VM was needed for this round. All SSH used pinned BatchMode. No credentials published or product source changed.
