# PR #2438 / issue #2436: withheld links over plain HTTP

Native Linux Mint 22.3 Cinnamon X11, physical m74, 2026-12-08. Exact running build `5ee40b6ae98fba9d4aa0760dfdfd076ae6062185`, from candidate CI run 48107233394's successful ubuntu24.04 native package job; all native Linux package jobs were green before installation. No local build. The only destination was a synthetic custom HTTP uploader listening on literal loopback. Phase A returned a loopback file URL; Phase B returned an off-computer plain HTTP URL on the reserved, non-resolving name files.example.invalid. Its deletion endpoint stayed on the loopback fixture. No real public host or data used.

| Row | Result | Evidence |
| --- | --- | --- |
| A — safe encrypted loopback | PASS | Actual encrypted-link Test passed, uploaded 8192-byte synthetic payload. History recorded encrypted link, clipboard matched exactly, putgd-cli open accepted it through stdin and recovered identical bytes. Both SHA-256 `8ba369d7e9b2b1ca12106556f0eac9dc2a37e6332924e6ffd739fc1a87331f14`. The key is not in evidence. |
| B — off-computer plain HTTP encrypted link | PASS | 12288-byte source uploaded as 86085-byte ciphertext-containing HTML. Operation completed, copyStatus no_result; clipboard canary unchanged. History row and detail say Link not given out (plain http), Delete enabled, Copy link and Open unavailable, QR disabled. All three session calls refused link_unavailable. Notification body captured from the private resident's DBus Notify. History detail, complete list, and operation inspect all contained neither fragment nor key; link empty, keyForgotten true for the item. Raw key-pattern scan of the History SQLite DB and any journal files matched zero both before and after. |
| C — Delete ciphertext | PASS | Prepared exact B History ID b903ff27-2e22-45de-90f6-f093fb0c78bf and acknowledged the deletion effect; fixture id effdd72f3c65 transitioned from deleted:false to true and independent GET on loopback returned 404. The app correctly did not claim verified removal because its off-computer plain-HTTP link cannot be fetched; its deletion state is completed with item unknown, HTTP 200 deletion request. |
| D — plain album | PASS | Shared an album with a synthetic PNG from draft, Encrypt false. Upload completed, History says Link not given out (plain http), no link and no clipboard change; notification gives the reason explicitly for album. |

A's positive control key was intentionally forgotten once its copy and decryption were independently established, so the Phase B raw byte scan could start from a zero-match database, rather than conflating the legitimate A key with B. Scan matched the requested shape (v1 dot plus 43 URL-safe base64 characters), without outputting the key or any fingerprint. No WAL/journal file existed in the private data directory at the time of either scan. The receipts record only status fields; no link fragment, key, deletion reference, or payload is published.

## Exact notification

Title: Finished with errors

B body: Uploaded. The destination answered with a plain http link, so put.gd didn't give out this encrypted link: on plain http anyone on the network path could replace the page. Its key was forgotten, so what was uploaded can't be opened; Delete removes it. Check the destination's link address, then select Test upload and link in Destinations → Mock Custom HTTP.

D body: Album uploaded. The destination answered with a plain http link, so put.gd didn't give out this album: on plain http anyone on the network path could replace the page. Check the destination's link address, then select Test upload and link in Destinations → Mock Custom HTTP.

## Observations

Two small wording issues: the details summary has a separate "Link: No share link requested" line despite the withheld-link outcome; and the deletion outcome message reads "the link returned , so put.gd can't confirm whether the file was deleted" when the off-computer transport prevents a check. The actual deletion and conservative unknown result are correct. No functional acceptance failures.

## Pictures (head 5ee40b6a)

- [Encrypted destination Test passed](a-test-passed.png) — 5ee40b6a; no key visible.
- [Withheld encrypted link, History and notice](b-history.png) — 5ee40b6a.
- [Annotated History and Delete](b-history-annotated.png) — 5ee40b6a; crop and red #D7263D marks applied using put.gd's headless editor.
- [Withheld plain album](d-history.png) — 5ee40b6a.

Native and headless residents quit, fixture and clipboard canary process stopped, private scratch removed. Original `26.1207.8148~nightly` DEB restored from exact cached package. Desktop lock release confirmed free at 16:46:32Z (receipt 2026-12-08T16-46-32Z-release.json).
