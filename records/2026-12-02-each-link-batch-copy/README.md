# #2289: Copy link after each upload, 4 files from Dolphin on KDE

**What was tested.** Issue #2289 and PR #2290. With **Settings → Save & share → After uploading** set to **Copy each link as it finishes** (`each_link`), 4 images were selected in Dolphin and uploaded with **Upload with put.gd**. Then the same 4 were uploaded again with **Copy a list when uploads finish** (`list`) for contrast. Klipper's clipboard history and put.gd's notification were recorded each time.

**Host and build.** k72 (Kubuntu 26.04, Plasma Wayland, Dolphin, Klipper), under the k72 desktop lock (2026-12-02 23:30Z to 23:39Z), shown on the display wall. Package `putgd_26.1202.7926~dev+g332e3a82c620_amd64.deb` came from CI run 46994139085 on `candidate/2289` (commit 332e3a82c, PR #2290's code). Destination: S3 bucket `put.gd`, prefix `acceptance/i2289-k72/`, with session-only credentials. Klipper's history was cleared before the first upload. Input went through `tools/lab/host_input.py` (uinput) and frames came from the wall VNC tile. The pictures were cropped and then annotated with put.gd's own editor, run headless (`tools/spec.json`).

**Result: pass.**

| Setting | Clipboard commits | Klipper (newest first) | Notification | Operation `copy` record |
| --- | --- | --- | --- | --- |
| each_link | 4, one link each, in finish order 3, 2, 1, 4. The two 665 B files finished first; photo-4 waited for an upload slot (3 at a time). | photo-4, photo-1, photo-2, photo-3 | "Upload complete. 4 files uploaded. 4 links copied to clipboard one at a time." | `{links: 4, copied: 4, encrypted: false, separately: true}`, copyStatus `copied` |
| list | 1, the 4 links in file order, one per line | one entry with 4 lines | "Upload complete. 4 files uploaded. 4 links copied to clipboard." | `{links: 4, copied: 4, encrypted: false}`, copyStatus `copied` |

Before the fix, each_link behaved like list for any operation with more than one file (#2127).

**Pictures.** `01-setting-each-link.png` (the setting), `02-each-link-notification.png`, `03-each-link-klipper.png`, `04-list-notification.png`, `05-list-klipper.png`.

**Cleanup.** All 8 uploaded objects were deleted through History (`delete.prepare`/`delete.confirm`); their links return 403. The test destination was removed and the resident quit. A scan of the 661 profile and scratch files found no credential. The new put.gd profile folders and lab scratch on k72 were deleted. k72 was put back on the published nightly 26.1202.7925 from pkg.put.gd.
