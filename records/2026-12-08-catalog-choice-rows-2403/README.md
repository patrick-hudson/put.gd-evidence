# Catalog choice rows at their own height (#2403)

Before/after renders of the Catbox Uploads card and the Dropbox Links card in `putgd-ui-catalog`, dark and light, for put.gd-desktop issue #2403.

- **Host:** m74 (Linux Mint 22.3, Qt 6.4.2), offscreen catalog through `tools/ci/check_catalog_render.py` at the fixed catalog clock, under the m74 quiet lease.
- **Before:** put.gd-desktop `a80cca0b0` (nightly after #2399/#2400) plus only the new catalog checks, with the checks logging instead of failing so the states still render. The checks reported `dropboxCreateShareLink: "Anyone with the link…" is 238 px tall for 17 px of text` and `catboxAnonymous: … is 136 px tall for 17 px of text`.
- **After:** the fix commit `c7d84574a` (rebased onto nightly as `c9465dbf9` with no change to its files): full dev build, all 20 `gui_*` ctest suites passed, and the full dark and light catalog renders passed with the row checks.

Each picture boxes the first choice row and labels its height: Anonymous 176 px before, 57 px after; Create a share link 278 px before, 57 px after.

| File | State |
| --- | --- |
| `settings-catbox-{dark,light}.png` | Catbox, anonymous uploads, connection test in the Uploads card |
| `settings-catbox-userhash-{dark,light}.png` | Catbox with a userhash; the connection test moved to Credentials |
| `settings-dropbox-links-{dark,light}.png` | Dropbox scrolled to its Links card (new catalog state) |
