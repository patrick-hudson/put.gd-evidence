# History shows each file of a multi-file upload as its own row (#2287)

Desktop check for put.gd-desktop PR #2293 (issue #2287) on k72, Kubuntu 26.04 Plasma Wayland with Dolphin, taken under k72's desktop lock on 2026-12-02/03.

**Setup.** A private put.gd resident (packaged `/usr/bin/putgd`, private XDG config/data/state, the session's runtime directory so Dolphin's menu reaches it) uploaded to a loopback HTTP receiver imported as a `.sxcu` custom uploader (session credentials, no secrets). Four synthetic 480x320 PNGs (`photo-1.png` … `photo-4.png`) were selected in Dolphin with real uinput keys (Ctrl+A, Shift+F10) and uploaded with **Upload with put.gd**, as a user does.

**Before** — published nightly `26.1202.7925~nightly` (commit 2efd391a3): the receiver got 4 uploads and `history.list` held 4 records, but History showed **1 row** ("photo-1 · 4 files"). `before-history.png`.

**After** — PR #2293's own CI package `26.1202.7930~dev+g371a336f880b` (commit 371a336f880b904d986515eb99e14b19aa923d28, CI run 47000136654): 4 uploads, 4 records, **4 History rows**, one per photo; selecting the 4 files selects 4 rows (`selectionSummary` items 4, files 4, all uploaded). `after-history.png`.

`dolphin-four-selected-upload.png`: the four files selected in Dolphin with put.gd's menu entry, on the PR build.

k72 was returned to `26.1202.7925~nightly` afterwards and its scratch removed.
