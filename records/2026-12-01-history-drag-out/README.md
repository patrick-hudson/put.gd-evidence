# History drag-out on real desktops (#2182, PR #2188)

These checks drag a History row or gallery tile from put.gd onto real drop targets, using real pointer input through each builder's wall VNC (`tools/wall.py`). The drag must deliver the saved local file, or the live share link when there is no local copy. It must only ever copy.

## Setup

Each desktop ran a private lab resident (`tools/dragres.py`) from the PR's CI package for that distro, unpacked privately and not installed. The resident had its own XDG folders and runtime folder. Its History held three rows:

- **Dashboard bug 2026-11-30.png:** a saved local copy and a link.
- **Shared mockup.png:** a link only; the local copy was deleted after upload.
- **release-notes.txt:** a saved local copy and a link.

The links come from `tools/rx.py`, a local HTTP receiver imported as a custom uploader. The browser target is `tools/dropsite.py`, a page with a file input and a drop zone. It logs each drop's `DataTransfer` types, files (name, size, first bytes), `text/uri-list` and `text/plain`.

Builds:

| Build | Merge commit | Tree | Used on |
|---|---|---|---|
| PR head 853805545 | `55aa30f4faa0` | `5390adb048ab` | m74, k72, aurora (first row), f44 |
| PR head 9102217cf | `b315747e9fbb` | `2cf9724e9d7d` | aurora (final drag picture), d69 Nautilus |
| Local dev builds of 508ea727e and 55631c30f | — | — | d69 Nautilus, after the fix |
| Nightly 26.1126.7275 | `2763822436b8` | `1ceab554f269` | f44 "before" |

## Results

| Desktop | Target | Row | Result |
|---|---|---|---|
| f44 GNOME Wayland, nightly | Nautilus | image | No drag: press and move only selected rows (picture 01) |
| m74 Cinnamon X11 | Nemo | image | File copied, byte-identical (02) |
| m74 | Firefox upload field / drop zone | image / link / text | File, link as text, file (log) |
| m74 | Chrome upload field / drop zone | image / link / text | File, link in `text/uri-list` and `text/plain`, file (03) |
| m74 | Thunderbird composer | text / image | Attachment / inline image (07) |
| m74 | Nemo, gallery tile | press on the tile's Copy link button, then move | No drag, nothing copied (08) |
| m74 | Nemo | two rows with local copies | Both files copied |
| k72 Plasma Wayland | Dolphin | image | Dolphin's menu offers Copy and Link, no Move; copied byte-identical (04) |
| k72 | snap Firefox | image / link / text | File, link as text, file |
| k72 | Chrome on Wayland and on XWayland | image / link / text | File, link in both formats, file |
| aurora Plasma Wayland | Flatpak Firefox (no access to `~/work`) | image / link / text | Files arrived through the file-transfer portal; both files appear under `/run/user/1000/doc/` (05) |
| f44 GNOME Wayland | Firefox | image / link / text | File, link as text, file (06) |
| f44 | Nautilus, PR head 853805545 | image | Saved as a re-encoded "Dropped Image.png", because Nautilus prefers the image/png bytes the drag also offered (16). Fixed in d473dda77, which offers only the file. |
| f44 | Nautilus | text | File copied, byte-identical |
| aurora, PR head 9102217cf | Dolphin | image / link / text+image | Final drag pictures (09, 10, 11); the left-out notice for the link-only row (12) |
| d69 Plasma Wayland, Nautilus 48 (GTK 4.18), PR head 9102217cf | Nautilus | image, text | Refused with the not-allowed cursor; Nautilus logged "Invalid transfer" (17). Nautilus reads the portal key twice (preview, then drop), and the autostop transfer had closed after the first read. |
| d69, local build of 508ea727e, then 55631c30f | Nautilus | image, text | Both copied byte-identical under their own names (18). With 55631c30f a D-Bus monitor shows per drag: StartTransfer, AddFiles, RetrieveFiles ×2, StopTransfer, TransferClosed. |
| f44 GNOME Wayland, Nautilus 50, PR head f48e1a7bb (merge `6fb2db80f776`, tree `adb399ec6f0e`) | Nautilus | image, text | Both copied byte-identical under their own names (19). D-Bus per drag: StartTransfer, AddFiles, RetrieveFiles, StopTransfer, TransferClosed. |

Pictures 13–15 are the offscreen UI catalog's drag-picture specimens, in dark, light and 1.5× text.

No Electron chat app is installed on any builder. Chrome stands in for Chromium-based targets.

## Pictures

`pictures/` holds the annotated frames. `tools/annotate.py` with `annotate-spec-*.json` draws the annotations on the raw wall frames.
