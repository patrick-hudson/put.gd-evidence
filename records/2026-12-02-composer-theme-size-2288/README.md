# Share as one page: put.gd's frame, opening size and History's names (#2288, PR #2294)

These are the PR pictures for #2288. They were taken on 2026-12-03 UTC from real desktop windows:

- k72: Kubuntu 26.04, Plasma Wayland.
- f44: Fedora 44, GNOME Wayland, with the AppIndicator tray host active.

Each picture shows put.gd's History window beside its Share as one page window, from the same build. The call-outs
are drawn with put.gd's own image editor (rectangle and text, colour #D7263D).

## Builds

| Pictures | Build | Source |
| --- | --- | --- |
| "before", `01-*` | `26.1202.7925-nightly` (`2efd391a3b25`), the published nightly AppImage, run extracted from a private folder | release `v26.1202.7925-nightly`, SHA256SUMS checked |
| "after", `02-*` | `26.1203.7929-dev+g84dfb0d73a09`, the `release-appimage` artifact of CI run [47001113600](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/47001113600) on `fix/2288-composer-theme-size` at `84dfb0d73a09`, run extracted from a private folder | PR #2294. The final head `03bc5e0` changes only when Edit page's composer shows during a capture, which these pictures don't use |

`raw/*-build.json` is `putgd-cli --version-json` from each run.

## How

`tools/page2288.py` starts a private resident of the build under test on the builder's desktop. It has its own XDG
folders and runtime folder, session credentials only, and nothing of the desktop user's configuration or keyring.
It drives put.gd through `putgd-cli` as an agent would, and takes frames from the host's loopback wall VNC.
`tools/crop.py` cuts each window out by comparing a frame with the window open and one without it.

- **Destination:** the restricted Backblaze B2 test bucket, under a run-only prefix. Its key was read on the
  builder inside the script only. It was never printed, logged or written, and a scan of each run's files for it
  found none.
- **Data:** six synthetic JPEGs drawn by the script. As in the report, `image-100.jpg` and `image-1000.jpg` were
  uploaded twice, so their second copies were stored under a name with put.gd's UUID suffix.
- **Steps:** select all six items in History, select **Share as one page**, wait, read `ui.page inspect`
  (`raw/*-composer-state.json`), and take a frame.
- **Cleanup:** after each run, every uploaded object was deleted through put.gd, the draft was discarded, the
  destination removed, and the private resident quit.
- **Tray host:** f44's AppIndicator extension was found disabled before the "after" run. It was re-enabled under
  the desktop lock (`gnome-extensions enable`), and the run went ahead with it active.
- **Annotation:** `tools/annotations.json` holds the call-outs. `tools/annotate-run.sh` draws them in a headless
  private resident of the "after" AppImage.

## Pictures

| File | Shows |
| --- | --- |
| `pictures/01-kde-plasma-before.png` | Nightly on Plasma: the composer in KDE's own title bar, opening 762 × 259 px and showing 1 of the 6 items. `raw/k72-before-composer-state.json` names items 5 and 6 `image-100-755de830-….jpg` and `image-1000-2606f19a-….jpg`. |
| `pictures/01-gnome-before.png` | The same on GNOME: Qt's own title bar, 762 × 266 px, 1 of 6 items. |
| `pictures/02-kde-plasma-after.png` | PR #2294 on Plasma: put.gd's own header (minimize, maximize, close, as History's), the window opening at 729 × 704 px with all six items whole and no scrolling (`window.listScrolls: false`), and items 5 and 6 named `image-100.jpg` and `image-1000.jpg`, as History names them. |
| `pictures/02-gnome-after.png` | The same on GNOME, where put.gd's header shows only close, following GNOME's button layout. |
| `catalog/page-composer-items-{1,6,20}.png`, `catalog/page-composer-items-6-large-text.png` | The UI catalog's new opening-size states on a 1080p screen area (1, 6 and 20 items; 6 at text ×1.5), rendered offscreen on aurora from the PR's first head `35588a1`. |

Result: on both desktops, every picture shows the expected state on the named build. Nothing of the desktop user,
no other window contents, keys or credentials are in any picture.
