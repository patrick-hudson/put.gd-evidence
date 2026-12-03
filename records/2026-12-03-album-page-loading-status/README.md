# Album page: no failure text while a large album downloads

Patrick reported (2026-12-03) that a shared album page showed "This page didn't load completely. Ask the
sender for the link again." while its pictures were loading, and that it went away once they had loaded.

**Cause.** The viewer's status line held that text in the markup, and the script that replaces it came after
the page's data (up to about 90 MB of base64). The browser shows the markup while the data downloads, so the
failure text stayed on screen for the whole download.

**How this was tested.** On d69 (Debian 13), put.gd's own `putgd-cli --encrypt-job`, built from nightly
44769f6ef, made a real 12-item album (10 PNG, 2 JPEG, 42.65 MB of content), plain and encrypted. Each data
element was placed in the old viewer (e50c62a8, nightly) and the new one (e656c3c8, commit 0d3a3c0bf on
fix/album-page-loading-error-flash). The four pages were uploaded to the R2 test bucket and opened from their
public links in headless Chromium 156 and Firefox ESR 153 through a proxy limited to 2 MB/s (about a 41 s
load). A screenshot and the status line's state were taken every 2 s.

| Viewer | Run | Frames showing the failure text | Opened, pictures loaded |
|---|---|---|---|
| old e50c62a8 | Chromium plain / encrypted | 18 of 22 / 19 of 22 | yes, 12 of 12 |
| old e50c62a8 | Firefox plain / encrypted | 19 of 21 / 19 of 21 | yes, 12 of 12 |
| new e656c3c8 | Chromium plain / encrypted | 0 of 22 / 0 of 22 ("Opening…") | yes, 12 of 12 |
| new e656c3c8 | Firefox plain / encrypted | 0 of 21 / 0 of 21 ("Opening…") | yes, 12 of 12 |

Real failures still say so with the new viewer: the same page cut in half (Chromium) and the same page with
its script blocked by a wrong CSP hash (Firefox) both show the text (picture 3).

Pictures: 1 Chromium plain before/after at 20 s, 2 Firefox encrypted before/after at 20 s, 3 the two
failure cases, 4 the plain album open in Chromium after the throttled load (new viewer).
The test objects were deleted from the bucket afterwards.
