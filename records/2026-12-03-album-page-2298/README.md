# PR #2298 — live shared album acceptance

**Result:** all 38 browser/album/viewport rows passed the production-link and viewer checks, with the qualification on Firefox native 390px multitouch below. The 50-item page passed the coordinator's clarified reading-position gate (initial total height can change; content already on screen must not move more than about 20 CSS px). No confirmed product regression in the tested rows. The live result is for **d1429e422**, not the later PR head.

## Build and placement

- Aurora Fedora 45, physical Plasma Wayland desktop (aurora-amd, display wall), 2026-12-03 UTC. Clean profiles, real headed Chrome for Testing 159.0.8154.6 (Playwright 1255) and Firefox 159.0 (Playwright 1572). Firefox native touch and print used the same Firefox binary separately with Marionette. Device scale factor 2 at 390/820 and 1 at 1440.
- Before: published AppImage 26.1202.7925-nightly, commit 2efd391a3b251a65568d849220ebad1782b45356, tree ef1ac7d5249474eab454095f6bcaf094d98c8e77, viewer 46f1817328c4adfe9eaf34d91bc8044ea792aaec95c6d548cdea96fe566c0634.
- After: matching AppImage from manual CI run 47011413558, 26.1203.7966-dev+gd1429e4223cc, commit d1429e4223cc4cb37ac18f30b64b84c178f28667, tree 20aad5662eff4ba40493e94f6d3a4d618c40afec, clean source. Both version queries and live resident diagnostics confirmed the build. Package images were extracted in isolated scratch (no native system package changed).
- Coordinator advised that PR head moved to 0658d42a8 (passphrase input spellcheck/autocorrect/autocapitalize off plus unit test), and directed finishing the original candidate. That later code was **not** tested live here.

## Real destination checks

| Provider | Test | Plain albums | Encrypted albums | Passphrase |
|---|---|---|---|---|
| AWS S3, key set 2, isolated acceptance prefix | PASS | 1, 6, 50 | 6 | 6 |
| Cloudflare R2, object-scoped key, public r2.dev | PASS | 6 | 6 | — |
| Backblaze B2, bucket-scoped test bucket | PASS | 6 | 6 | — |
| Lab HTTPS WebDAV, isolated folder | PASS | 6 | 6 | — |

All objects were produced by upload.files / page.share on the real app (local History copies, six synthetic screenshots; the 50-item album repeated the six images eight times, plus a text/plain item and a binary item). All browser opens received HTTP 200 and the viewer entered its open state. The supplied encrypted link opened with its fragment; wrong then right passphrase tested in each passphrase row. No link fragment or credential is present in the published evidence. WebDAV resident Test used the lab CA appended to a private CA bundle; the clean browser contexts permitted the lab's private TLS CA (ignore HTTPS errors, no host trust changed). All public test objects were cleaned up at the end, so the annotated URLs are historical evidence, not persistent links.

## Browser × width × theme results

**Full matrix**: each six-item S3 row measured all six image boxes against natural dimensions and checked no horizontal page overflow (including the long caption), tall preview click anchoring, Ctrl+wheel, plain wheel/drag pan, +/−/0/1 and Fit/Fit width, arrow navigation stops at ends, Tab focus containment, Esc and focus return, double-click. Chromium mobile additionally used native CDP touch pinch, double-tap, horizontal swipe and down swipe. Firefox Playwright mobile checked tap/double-tap, and native Firefox touch checked pinch and swipes separately at actual 500 and 820 CSS px. Exact 390px native Firefox pinch/swipe was not established (native window min width 500; direct system-context resize unsupported); all other 390px Firefox checks passed. Reduced motion was queried via browser context.

**Spot**: open, six/one image measurements, no horizontal scroll, viewer open/close. **Fifty**: load and item count, immediate print and all 50 captions/48 images, title wraps, five-second scroll anchor. Long caption has line breaks and no horizontal overflow; its individual line count was not separately measured.

| Album | Browser | CSS width | Theme | Motion | Result | Scope |
|---|---|---:|---|---|---|---|
| s3-six | chromium | 390 | dark | Normal | PASS | Full matrix |
| s3-six | chromium | 390 | light | Normal | PASS | Full matrix |
| s3-six | chromium | 820 | dark | Normal | PASS | Full matrix |
| s3-six | chromium | 820 | light | Normal | PASS | Full matrix |
| s3-six | chromium | 1440 | dark | Normal | PASS | Full matrix |
| s3-six | chromium | 1440 | dark | Reduced | PASS | Full matrix |
| s3-six | chromium | 1440 | light | Normal | PASS | Full matrix |
| s3-six | firefox | 390 | dark | Normal | PASS | Full matrix (native 390 pinch/swipe unverified; native 500 fallback) |
| s3-six | firefox | 390 | light | Normal | PASS | Full matrix (native 390 pinch/swipe unverified; native 500 fallback) |
| s3-six | firefox | 820 | dark | Normal | PASS | Full matrix (native 820 touch supplemental) |
| s3-six | firefox | 820 | light | Normal | PASS | Full matrix (native 820 touch supplemental) |
| s3-six | firefox | 1440 | dark | Normal | PASS | Full matrix |
| s3-six | firefox | 1440 | dark | Reduced | PASS | Full matrix |
| s3-six | firefox | 1440 | light | Normal | PASS | Full matrix |
| s3-one | chromium | 1440 | dark | Normal | PASS | Spot |
| s3-one | firefox | 1440 | dark | Normal | PASS | Spot |
| s3-fifty | chromium | 390 | light | Normal | PASS | Fifty; see anchoring and print below |
| s3-fifty | chromium | 1440 | dark | Normal | PASS | Fifty; see anchoring and print below |
| s3-fifty | firefox | 390 | light | Normal | PASS | Fifty; see anchoring and print below (Firefox PDF at 1440 only) |
| s3-fifty | firefox | 1440 | dark | Normal | PASS | Fifty; see anchoring and print below |
| s3-encrypted | chromium | 1440 | dark | Normal | PASS | Spot |
| s3-encrypted | firefox | 1440 | dark | Normal | PASS | Spot |
| s3-pass | chromium | 390 | light | Normal | PASS | Wrong/right passphrase + spot |
| s3-pass | chromium | 1440 | dark | Normal | PASS | Wrong/right passphrase + spot |
| s3-pass | firefox | 390 | light | Normal | PASS | Wrong/right passphrase + spot |
| s3-pass | firefox | 1440 | dark | Normal | PASS | Wrong/right passphrase + spot |
| r2-plain | chromium | 1440 | dark | Normal | PASS | Spot |
| r2-plain | firefox | 1440 | dark | Normal | PASS | Spot |
| r2-encrypted | chromium | 1440 | dark | Normal | PASS | Spot |
| r2-encrypted | firefox | 1440 | dark | Normal | PASS | Spot |
| b2-plain | chromium | 1440 | dark | Normal | PASS | Spot |
| b2-plain | firefox | 1440 | dark | Normal | PASS | Spot |
| b2-encrypted | chromium | 1440 | dark | Normal | PASS | Spot |
| b2-encrypted | firefox | 1440 | dark | Normal | PASS | Spot |
| webdav-plain | chromium | 1440 | dark | Normal | PASS | Spot |
| webdav-plain | firefox | 1440 | dark | Normal | PASS | Spot |
| webdav-encrypted | chromium | 1440 | dark | Normal | PASS | Spot |
| webdav-encrypted | firefox | 1440 | dark | Normal | PASS | Spot |


## Measurements

- Nightly Chromium 1440: tall natural 1280×9000 rendered at 928×675.19; portrait 720×1560 rendered at 720×675.19. Nightly Chromium 390: tall rendered at 351×675.19; nightly Firefox 390: 366×675.20. Both nightly browsers showed the squashed capture and expanded inline instead of a dedicated viewer. Original before link opened in both browsers, and candidate CLI open returned page:true, form:plain, encrypted:false, six original names, captions and bytes, viewer digest 46f1817328c4adfe9eaf34d91bc8044ea792aaec95c6d548cdea96fe566c0634. The before pictures were retaken from a new album of the same six synthetic items/title on the same published nightly to avoid covering the title with a URL label.
- Candidate six-image matrix: largest fractional natural aspect-ratio error 0.00003165 (0.0032%). Largest difference between tapped fraction of the inline tall capture and viewer-center fraction 0.0001501 (0.0151 percentage point). Every full matrix row kept the clicked spot visible, verified Fit width by default and 1:1 honoring DPR.
- Firefox WebDriver native touch: actual 500×844 at DPR 2 scale 0.3125→1.40625; actual 820×900 at DPR 2 scale 0.4975→2.23875. Both horizontal swipe and down-to-close passed at each. Exact 390px scope is limited as described above.
- 50-item album title length 120 characters. Text/plain and binary file are steps 49/50. Document height before/after scrolling is retained below, including the originally flagged growth from PNG frame rounding, tall mobile item frames and text content loading. Per coordinator, height growth alone is not a failure; reading position is measured by the top item and its position. Each middle scroll used a freshly opened live album and sampled every 250 ms for five seconds.

| Browser | Width | Full scroll initial→final height (px) | Middle item at start→5 s | Max item-top movement (px) | Verdict |
|---|---:|---|---|---:|---|
| chromium | 390 | 22551→22692 (+141) | 25→25 | 0.094 | PASS |
| chromium | 1440 | 29374→29420 (+46) | 25→25 | 0.531 | PASS |
| firefox | 390 | 22525→22765 (+240) | 25→25 | 0.000 | PASS |
| firefox | 1440 | 29348→29397 (+49) | 25→25 | 0.083 | PASS |

### Printing

| Browser | Width | Pages | pdftotext captions | pdfimages -list entries | Full-size nested resource occurrences, by fixture | Result |
|---|---:|---:|---|---:|---|---|
| Chromium | 390 | 73 | all 1–50 | 88 | 8 landscape, 8 portrait, 48 tall (spans pages), 8 2x, 8 tiny, 8 panorama | PASS |
| Chromium | 1440 | 73 | all 1–50 | 88 | same | PASS |
| Firefox | 1440 | 65 | all 1–50 | 0 | same (Firefox wraps images in PDF pattern resources; recursively visiting resources identifies them; rendered page 1 visibly contains the image) | PASS |

PDFs were captured immediately on opening a 50-item album, before scrolling it. Firefox's PDF resource representation is why Poppler's pdfimages -list alone sees zero; pdftotext plus recursive pypdf resource inspection confirmed all eight occurrences of each non-tall image and repeated tall images. The PDF resource audit is included.

### Attempt notes and cleanup

Early infrastructure/driver issues were preserved locally, not counted as regressions: private runtime bus needed real DBus address, invalid clipboard preference fixed; Aurora's system CA bundle path corrected; R2 profile needed its two low-speed settings; WebDAV needed credential binding via the resident's authenticated local Settings transport. A harness expected a tall-image 0 shortcut to always choose Fit (it cycles Fit width/Fit); corrected and reran. Navigation wait and same-URL double-goto caused test-driver failures; corrected and reran. A controller termination at about three minutes began WebDAV cleanup before finishing later rows. Confirmed exact History records were marked removed; recreated those two WebDAV album objects and reran Firefox with HTTP 200. The final results are the corrected measured rows; every new run used a unique isolated prefix/profile, not existing objects. No product code changed.

Remote History delete operations all completed as removed: S3 album and source objects, R2 and B2 albums, WebDAV albums (including the refreshed Firefox objects), separate nightly retake. WebDAV isolated folder DELETE returned HTTP 204. Only unique lab keychain references were removed; resident quit; builder scratch retired by exact file and directory path, no pattern kills, no broad package transaction. Desktop release receipts 01:29:44Z, 01:35:43Z, 01:37:39Z, 01:49:23Z, 01:50:03Z; quiet lease cleanup receipt 01:50:14Z. Both leases were free after cleanup. No commits or PR writes were made to put.gd-desktop.

### Pictures

The 32 annotated PNGs are real headed browser content crops of the same synthetic six items on S3, the password gate (unfilled), and the fifty-item album. The red boxes and separate, fragment-free URL/build labels are added using PIL; the app content is not fabricated. For each browser there are pairs for 1440 dark and 390 light, with page top, tall inline, and tall click/zoom. No original user screenshots, credentials, passphrase values, or link fragments are included.
