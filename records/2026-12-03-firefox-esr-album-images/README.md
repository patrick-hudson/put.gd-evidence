# Firefox ESR: album pictures show; the failing image checks were a broken test PNG

After #2320, `tests/encrypt/browser_vectors.py` failed seven image checks in Debian 13's Firefox ESR 153 on
d69 (and passed in Chromium 156 and Firefox 158). The unchanged nightly viewer failed the same seven. The
Sr Manager asked whether Debian users get broken album pictures.

**Answer: no.** The seven checks all use one 1x1 PNG in `tests/fixtures/encrypt/vectors.json`. That PNG had a
wrong IDAT CRC and a wrong zlib Adler-32. Chromium and Firefox 158 draw it anyway; Firefox ESR 153 refuses it,
the viewer then replaces the picture with its "can't show this image" note, and the checks find no picture.
PNGs put.gd writes are valid.

**By hand, on the d69 desktop (Debian 13 Plasma Wayland, desktop lock held 22:18Z to 22:20Z):** a real
6-item album (4 PNG, 2 JPEG, 3.02 MB) made by `putgd-cli --encrypt-job` from nightly 47d4886a0 (viewer
c93c6a1d), plain and encrypted, uploaded to the R2 test bucket and opened from its public link in
`/usr/bin/firefox` (Firefox ESR 153.5.0esr) with a fresh profile. Both opened with their pictures (pictures
1 and 2, full desktop from the wall VNC; the encrypted link's address bar is masked because it carries the
key). Earlier the same day, headless ESR 153 also loaded all 12 pictures of a 42.65 MB album from R2.

**Fix:** the PNG's two checksums corrected (same pixel, same 70 bytes) and the containers, bundles and streams
built from it rewritten with `PUTGD_ENCRYPT_WRITE_VECTORS=1` (`test_encrypt`, 17 of 17 pass). The browser
suite then passes in ESR 153 and Chromium 156 on d69 (269 checks, 0 failures) and Firefox 158 on f44 (134 of
134). The R2 objects were deleted afterwards.
