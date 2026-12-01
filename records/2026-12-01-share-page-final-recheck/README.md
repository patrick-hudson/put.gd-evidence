# #2217 final-head recheck — Share as one page

**PASS on fallback k72 (Kubuntu 26.04, native Plasma Wayland)** on December 1, 2026. [PR #2217](https://github.com/patrick-hudson/put.gd-desktop/pull/2217), head `25586d27e58afd8484de4e67f251ece093217dde`, [CI #46735526741](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46735526741) (success). Installed native Ubuntu 26.04 DEB from that run as a user would. Installed package: `26.1201.7775~dev+g1d56918295d0`; build merge commit `1d56918295d029dc970297565f45c28d334be216`, Git tree `8107e2f8f717522b223a637590fa4dfa41e1f9b9`, clean. [Build provenance](build-info.json). Native session was KDE Wayland (`wayland-0`); desktop was on wall throughout. The resolved Unix socket was 40 UTF-8 bytes. d69 was unchanged; see fallback below. No product changes or PR pushes.

## Results

| Row / destination | Firefox 159.0 at 1100 | Firefox 159.0 at 390 | Chrome for Testing 159.0.8154.6 at 1100 | Chrome for Testing at 390 |
|---|---|---|---|---|
| 1. Ordinary encrypted PNG | [PASS](shots/ordinary-firefox-1100.json) | Not requested | [PASS](shots/ordinary-chrome-1100.json) | Not requested |
| 2. S3 plain, 3 items including one redacted | [PASS](shots/plain-firefox-1100.json) | [PASS](shots/plain-firefox-390.json) | [PASS](shots/plain-chrome-1100.json) | [PASS](shots/plain-chrome-390.json) |
| 2. S3 encrypted, 3 items including one redacted | [PASS](shots/encrypted-firefox-1100.json) | [PASS](shots/encrypted-firefox-390.json) | [PASS](shots/encrypted-chrome-1100.json) | [PASS](shots/encrypted-chrome-390.json) |

All browser cells opened real live HTTPS URLs in visible, headed browser sessions, checked the order and captions, clicked every Download control, and measured actual downloaded file SHA-256. Same-named PNGs are full page screenshots, not browser chrome; covered copies are also shown in the corresponding `-covered.png` files. The ordinary link was a single encrypted file, not a page: [upload](shots/ordinary-upload.json), [Firefox](shots/ordinary-firefox-1100.png), [Chrome](shots/ordinary-chrome-1100.png). No key/link strings in receipts. Source [hashes](shots/sources.json). The sensitive synthetic PNG was covered by the app; its original SHA-256 begins `296f841b`, covered SHA-256 begins `5cf82d59`, and each recipient download matched the latter, not the former. The browser pictures and downloaded image pixels visibly show an opaque black cover over the synthetic card; the heading remains intact. The other two source hashes matched exactly. [Plain composer](shots/plain-composer.png), [plain prompt](shots/plain-redact.png), [plain share](shots/plain-shared.json); [encrypted composer](shots/encrypted-composer.png), [encrypted prompt](shots/encrypted-redact.png), [encrypted share](shots/encrypted-shared.json).

| Native row (browser/width N/A) | Result | Receipts |
|---|---|---|
| 3. Composer recovery — reorder, edit caption, Share, Cancel at sensitive prompt, draft returns, Share again | PASS | [Cancel prompt](shots/recovery-cancel.png), [restored draft](shots/recovery-restored.png), [exact order and caption comparison](shots/recovery-draft.json), [second Share with Redact](shots/recovery-redact.png), [result](shots/recovery-shared.json). Cancel chosen on the first sensitive prompt; no cover was chosen before cancellation (conditional cover-retention case not triggered). Reopened composer visibly said “Nothing was shared.” |
| 4a. Delete page in native History | PASS | [Native confirmation](shots/page-delete-confirmation.png) says only page is deleted; [receipt](shots/delete-page.json): authenticated HTTP 404, all three source objects HTTP 200 and SHA-256 unchanged. |
| 4b. Delete an item on a live page in native History | PASS | [Native confirmation](shots/item-delete-confirmation.png) named both live pages (“Final recheck recovery” and “Final recheck plain”). [Receipt](shots/delete-item.json): item's prior link HTTP 404, plain page HTTP 200, CLI open after deletion matched all three embedded SHA-256s. |

## Fallback and harness errors (not product failures)

1. d69 acquired and released without installation or changes; existing quiet lease prevented the package/test job. Exact refusal:
```
d69 quiet lease (Debian 13 Plasma Wayland): d69 quiet lease is already locked. Do other work and retry acquire later; never sleep holding nothing
  trayhk (trayhk-d69), acquired 2026-12-01T20:52:49Z
  purpose: build+test tray hotkey text fix
  expires in 43 min, heartbeat 2 min ago
  load at acquire: 0.02 0.03 0.00 (4 CPUs)
d69: command not run: this session does not hold the lock
```
2. Debian 13 package downloaded as specified from exact CI run. On the permitted fallback, k72, `sudo -n apt-get -s install ~/work/f2217/test.deb` refused without changing any package. Exact dependency error:
```
The following packages have unmet dependencies:
 putgd : Depends: libavcodec61 (>= 7:7.1.5) but it is not installable
         Depends: libavfilter10 (>= 7:7.1.5) but it is not installable
         Depends: libavformat61 (>= 7:7.1.5) but it is not installable
         Depends: libavutil59 (>= 7:7.1.5) but it is not installable
         Depends: libswresample5 (>= 7:7.1.5) but it is not installable
         Depends: libswscale8 (>= 7:7.1.5) but it is not installable
         Recommends: tesseract-ocr-chi-sim but it is not going to be installed
         Recommends: tesseract-ocr-jpn but it is not going to be installed
         Recommends: tesseract-ocr-kor but it is not going to be installed
         Recommends: tesseract-ocr-rus but it is not going to be installed
         Recommends: tesseract-ocr-ara but it is not going to be installed
         Recommends: tesseract-ocr-heb but it is not going to be installed
         Recommends: tesseract-ocr-hin but it is not going to be installed
         Recommends: tesseract-ocr-tha but it is not going to be installed
         Recommends: tesseract-ocr-ell but it is not going to be installed
E: Unable to satisfy dependencies. Reached two conflicting assignments:
   1. putgd:amd64=26.1201.7775~dev+g1d56918295d0 is selected as an upgrade
   2. putgd:amd64=26.1201.7775~dev+g1d56918295d0 Depends libavcodec61 (>= 7:7.1.5)
      but none of the choices are installable:
      [no choices]
```
Corrected by downloading `release-native-ubuntu26.04` from the same CI run; same verified commit, version and tree. No dependency overrides. Not a claim of final-head Debian native acceptance.

3. After native page deletion succeeded, harness `check-item-after --label page` received a connection reset while fetching the original source objects (`untouched=all(fetch(d['link'])==200 for d in other)`):
```
ConnectionResetError: [Errno 104] Connection reset by peer
urllib.error.URLError: <urlopen error [Errno 104] Connection reset by peer>
```
This aborted the first verification before item selection. Subsequent authenticated, retrying GETs verified page HTTP 404 and all item HTTP 200 with original SHA-256; see [receipt](shots/delete-page.json). Item deletion and read-back passed thereafter. The retry path only read exact test object keys.

## Cleanup

[Cleanup receipt](shots/cleanup.json): 8 History records accounted for, no failures. Isolated S3 profile used live key set 2 in session-only mode; no keyring entry was created. Profiles removed before quitting resident. [Independent S3 list](shots/prefix-cleanup.json): zero objects and zero incomplete multipart uploads in exact isolated prefix `acceptance/final2217-kde-81ac18dbac/`. Private test resident, browser profiles, venv/browser artifacts, test DEBs and runtime tree removed by individually named paths after [verified transfer](transfer.sha256). Restored exact k72 package `26.1126.7275~nightly`. d69 remains with no package installed (preexisting config-only package state); its copied test DEB removed.

Desktop verified-clean releases: d69 `2026-12-01T20:54:31Z-release.json`; k72 `2026-12-01T21:02:20Z-release.json`. Quiet leases also released. No desktop lease remains held by this tester.
