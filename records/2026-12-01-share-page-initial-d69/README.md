# Share as one page #2179: initial live destination acceptance

Exact packaged Debian 13 native build: `26.1201.7673-dev+g6cc9001ebbbe`, source merge SHA `6cc9001ebbbe7c06f911778200cef338d54f30fe`, PR #2217 head `e052e87192d9ecd8448e8d8fed545e8121ccb95d` (merge parent's verified head). CI run 46611011460 completed successfully. Host d69, Plasma Wayland, real physical session. Synthetic images, text and short recording; isolated S3/B2 prefix `acceptance/f2179-kde-a6f0ec6da6/`. Credentials session-only. No bearer links included. Browser receipts use headed Firefox 159.0 and Chrome for Testing 159.0.8154.6, 1100×800 and 390×780 viewport.

## Initial build matrix

| Acceptance row | Destination | d69 outcome and receipts in `shots/` |
|---|---|---|
| 1 History compose | S3 | **FAIL**: genuine History multi-selection opened the composer, four items; move made a visible edit but saving the draft failed, Share disabled. Images: `d69-history-selection.png`, `d69-composer-initial.png`, `d69-draft-save-retry.png`. Agent history action refused too (below). |
| 1/8 direct share | S3 plain | PASS `plain-direct-share.json`: four items in requested order, captions, content hashes, clipboard, notification. |
| 1/8 direct share | S3 encrypted | PASS `encrypted-direct-share.json` |
| 1/8 direct share | S3 passphrase | PASS `passphrase-direct-share.json` |
| 1/8 direct share | B2 public | PASS `b2-direct-share.json` |
| 1/8 direct share | WebDAV | PASS `webdav-direct-share.json` |
| 1/8 direct share | SFTP with HTTPS Link address | PASS `sftp-direct-share.json` |
| 2 recipient | each of six preceding modes | PASS all 24 combinations. See `<mode>-firefox-1100.json`, `-firefox-390.json`, `-chrome-1100.json`, `-chrome-390.json` and same-named PNGs. All show correct captions/order/numbers, zoom toggle, video time advances, all four downloaded bytes match original SHA-256. Both passphrase recipient widths and browsers prompted for passphrase before decrypting. |
| 3 CLI open | all six modes | PASS `<mode>-open.json`, `putgd-cli open - -o <new folder>`; 4 original item hashes match, passphrase input file when required. |
| 9 Cleanup | all | PASS `cleanup.json`: 18 history records, failures empty. Separate prefix verification S3 current objects 0, incomplete multipart 0; B2 versions 0, no pagination. d69 released verified clean, receipt `2026-12-01T09-16-22Z-release.json` (host lock history). Local CA removed and package restored to no installed putgd. |

Remaining composer/other desktop/deletion/old/oversize/refused/custom rows scheduled for corrected PR #2220 build. This evidence is not a claim of release acceptance on all desktops.

## Failures and corrected attempts

- `ui.history {"action":"sharePage"}` → `invalid_request Invalid request fields or parameter types`; resident allowlist omitted page actions. Actual button worked.
- `ui.page {"action":"move","from":3,"to":1}` → `invalid_request Invalid request fields or parameter types`. Actual composer error: `Couldn't save the draft. Invalid request fields or parameter types`. Share disabled, Try again unchanged. Coordinator confirmed composer sent revision as a string instead of integer and assigned fix; next build recheck pending.
- Initial browser harness used Playwright `wait_for_function`, blocked by page's intentionally strict CSP (`call to eval() blocked by CSP` / `EvalError: Evaluating a string as JavaScript violates ... 'unsafe-eval' is not an allowed source of script`). Corrected to poll the video element's currentTime through locator evaluate. Prior JSON receipts retained.
- VP9 video-only synthetic fixture stalled Firefox at `time:0,duration:2,paused:false,ready:2,network:1,error:null,buffered:1` on the page and **also standalone local HTML with the exact fixture** (including hardware decode disabled). Chrome played. The independent 4s VP8+Opus fixture local control played (time 3.006938, duration 4.008, ready 4); repeated all six modes with that fixture, pass in both browsers.
- A second encrypted-page test accidentally inherited the passphrase profile mode, CLI open failed exit 1 without a passphrase-file, browser waited for items while the passphrase prompt was shown. Harness stopped that exact attempt, then explicitly reset profile mode to off before ordinary encrypted share; successful rerun retained along with prior receipts. No product fault inferred.
- Local HTTPS destination recipients initially failed browser trust (`SEC_ERROR_UNKNOWN_ISSUER`, `net::ERR_CERT_AUTHORITY_INVALID`); Qt/CLI already trusted the lab CA. Imported CA into each fresh private browser NSS database with certutil, did not bypass TLS, reran both local destinations successfully. Prior JSON receipts retained.

## Cleanup verification

S3 `objectCount=0, incompleteMultipartCount=0`; B2 `versionCount=0, more=false` for the exact isolated prefix. All 18 history records deleted through original destination with explicit prepared IDs, acknowledgements and final remote status checks; removed profiles; stopped resident. d69 package removed, private run data and runtime dir removed after transfer manifest verification, system test CA removed, verified-clean lease released. Test servers remain reserved for the upcoming corrected build, with cleanup at end.
