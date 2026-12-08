# Imgur set desktop recheck — 2026-12-08

Real physical k72 Kubuntu 26.04 Plasma Wayland desktop, 1920×1080, wall VNC. Session `imgur-recheck-e0011101`; no quiet lease taken. PRs #2413, #2417 and #2452. Required checks 1–5 PASS; optional check 6 not run. Minor nonblocking History count discrepancy below.

## Build identity

Downloaded exactly `release-native-ubuntu26.04` with `gh run download 48124028637 -n release-native-ubuntu26.04` into a new empty folder. Initial GitHub download failed HTTP 503 Egress over account limit; first backoff retry succeeded. Installed only its DEB `putgd_26.1208.8369~dev+g3226e6075084_amd64.deb`.

Diagnostics: gitCommit `3226e6075084581355f9f7bc5441a4bf34a571fb`, tree `f34fb44b531b668fa6716d0126177ce3d5e5da41`, clean. This is GitHub's test merge of PR head `e3ec1c00180e17c4828ddd1c82c893148fb5ace1` into `657e81ec6`, as confirmed by the coordinating Imgur lead. This resolves the difference from the requested PR head identity. See [build.json](build.json).

## Checks and pictures

Every picture is full desktop at original resolution. Red outlines/text are evidence annotations; unmodified captures are under `raw/`.

1. **PASS — Destinations → Imgur.** Scope says “Takes PNG, JPEG and GIF images: …”. Automatic help says it uses the default browser when put.gd can drive it. Check browser says “Uses Firefox (Snap), your default browser.” Other uploads has “Don't upload” and the expected three-sentence unlinked help. [Scope and Automatic](01-imgur-panel-annotated.png), [browser result and unlinked help](03-other-unlinked-annotated.png).
2. **PASS — Unlinked copied text.** Synthetic text copied with wl-copy, then main-window Upload clipboard. Normal “Upload didn't start” notice says “Imgur doesn't accept copied text. Choose where other uploads go in Destinations → Imgur, then upload again.” Button “Choose what happens” opens Destinations → Imgur. Pressing Space immediately opens Go to, demonstrating keyboard focus without clicking that control. History rows are muted “Copied text / Didn't start”, with no red. [Notice](33-refusal-notice-annotated.png), [focused dropdown](35-go-to-keyboard-focus-annotated.png), [History](06-refused-history-annotated.png).
3. **PASS — Linked Other uploads.** Imported a token-free custom HTTP uploader named Files, bound to a disposable local loopback receiver on k72 port 18452, then selected Files. All three help sentences match the accepted spec, including encrypted links/albums and size limits. [Linked card](07-other-linked-annotated.png).
4. **PASS — Mixed Dolphin selection.** Selected `check.png` (4,378 bytes) and `notes.txt` (50 bytes) in Dolphin, right-click → **Upload with put.gd**. Successful final request: Imgur operation `cab79a39-f1de-4a4c-be9a-8642b9cc295e`, Files operation `b6ad68b3-7ace-4159-895f-fee789f3f0ff`; both completed. ONE current completion notice: “Upload complete” / “1 file uploaded to Imgur and 1 to Files. 2 links copied to clipboard. Each link was copied as it finished; the clipboard has the last one.” [Notice](31-mixed-result-annotated.png). History's text details say “Uploaded · Shared link · Destination changed to Files because Imgur doesn't accept .txt files.” [Routing details](17-routed-details-annotated.png). Source file, receiver file and HTTP-fetched bytes all SHA-256 `31a22673ec5b888e99280ebe95d5e026bbcfe2c5d8b29169b780f8be44428b2a`.
5. **PASS — Real anonymous Imgur upload, History open, delete.** Three synthetic PNG uploads were made while checking entry points. History.openLink on ID `25b917e8-18b6-4603-ae42-50917f6055fc` returned opened=true, route=portal and launched the real Firefox Snap with `https://i.imgur.com/xOI7hqT.png`. Imgur redirects browser navigation to its image page; the page visibly shows our synthetic image. [Firefox page](18-firefox-imgur-page-annotated.png). All THREE images and albums were deleted using delete.prepare/delete.confirm through production History IDs; deletion operation `95eceb8f-c07f-4214-a98a-364dd06fffad` completed. Links xOI7hqT, gHkZznv and L64q31r each returned **302 → https://i.imgur.com/removed.png**. [Checks](removed-link-check.txt), [exact IDs and links](imgur-uploads-before-delete.json).
6. **NOT RUN — optional WebP screenshot.** This tested head exposes PNG still capture output; no still capture format choice was found in its configuration. Recording WebP is a separate capability. No format preference was changed.

## Minor finding

**History counters exclude refused clipboard rows.** Two muted refusal rows were visible while All items and Today said 0; `history.list` also returned no records for them. After successful uploads, the counters counted uploaded items but still omitted refusals. [Picture](06-refused-history-annotated.png). Coordinating lead accepted this as a minor follow-up, not a blocker.

## Investigation and corrected attempts

Initial per-action destination setup did not set the file-manager's global captureDefaults. Its mixed selection was refused with “Choose a default destination in Settings → Save & share, then try again.” The notification client processes 3516246/3516249 remained while that notice was alive, then exited themselves around the 120-second notice deadline; no upload operation existed. At elapsed 1:42 the argv for both was `/usr/bin/putgd --upload -- /home/patrick/work/tmp/imgur-recheck-e001/input/check.png /home/patrick/work/tmp/imgur-recheck-e001/input/notes.txt`; parent 3516246 belonged to user systemd PID1255, child3516249 to3516246. Parent wchan `do_wait`; child `poll_schedule_timeout.constprop.0`. Child fd0=/dev/null, fd1/2=socket, fd3/4=eventfd, fd5=socket. They had already exited when fuller collection was requested; no kills were needed. This was initially mistaken for an upload hang and corrected after checking actual global routing.

With proper captureDefaults, PNG-only Dolphin started `f80de208-c876-4329-99a3-82ea258cd176` and exited promptly. Linked text-only started `409b5c18-65c5-4bec-868f-d216c926e606` and exited promptly. Unlinked text-only refused without an operation and exited promptly. [PNG process check](dolphin-png-processes.txt), [unlinked text process check](dolphin-txt-unlinked-processes.txt).

The first receiver implementation omitted Content-Length. A subsequent linked text request got `http_outcome_unknown` because the response closed before Qt considered it complete. Corrected the owned receiver to send Content-Length, restarted only its exact PID, and reran the complete mixed Dolphin request successfully. The older receiver failure notice remains separately visible below the new successful mixed notice in its picture; it belongs to the earlier request. This is test harness evidence, not an Imgur failure. [Resident log](resident-upload-log.jsonl), [final mixed completion log](mixed-notification-log.jsonl).

## Cleanup

All test destinations removed from Settings. No pre-existing putgd configuration directory existed at acquisition, so there was no original config to back up. Resident quit cleanly; owned receiver stopped; owned Firefox closed. No test image or album remains on Imgur (all image URLs verified removed). k72 repository nightly restoration and desktop-lock cleanup receipts accompany this record.

Restored repository nightly **26.1208.8157~nightly** after refreshing apt metadata, using `apt-get install --reinstall putgd=26.1208.8157~nightly` (with explicit downgrade acceptance). Only putgd changed. Receiver port 18452 closed; no putgd or Firefox process remained. Owned scratch was retained privately before non-forced removal.

Desktop lock **released cleanly at 18:33:09Z**; [release receipt](desktop-release.json). The new configuration/data directories were archived privately and removed, restoring their original absence.
