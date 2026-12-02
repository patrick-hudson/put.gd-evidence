# Responsive main window: desktop proof (PR #2256)

Real-desktop proof for put.gd-desktop PR #2256, which makes the main window's pages use the width they have:
- Settings pages split into two columns on wide windows.
- Hotkeys shows one card per action group.
- Captions stay on one line where their row has room.
- Destinations widens.
- History's details pane takes a share of a wide list page.

Every frame is put.gd's own window, cropped on the host from its loopback VNC. Content is synthetic, and every capture was local only: nothing was uploaded.

## Builds
- **Before:** published nightly `26.1201.7650-nightly`, commit `ec0d36da6267925189dac6f2748123a01cff9e6f`.
- **After, first pass:** CI run 46780803527, PR head `483ad1923bc3f454993f3bef0c2c616811e287ae`. The AppImage reports `26.1202.7731-dev+g3c83a0cc4249`, GitHub's merge commit with that head as its parent. Frames are in `desktop-483ad192/`.
- **After, History retake:** CI run 46789758650, PR head `4f70b852d3d8b13dd413a2987cd4c300d239f1ed`. The AppImage reports `26.1202.7734-dev+g7e27c4bbee7e`, the merge commit with that head as its parent. Frames are in `desktop-4f70b852/`.

Between 483ad192 and 4f70b852 only History's splitter fix and two Error log keyboard fixes changed. The Settings, Hotkeys and Destinations frames from the first pass therefore show the final build's layout.

## Desktops
- **k72:** Kubuntu 26.04, Plasma 6.6 Wayland.
- **m74:** Mint 22.3, Cinnamon 6.6 X11.
- **f44:** Fedora 44, GNOME Shell 50 Wayland, AppIndicator tray host enabled.

Each was tested at the minimum window (1060 × 680), the default (1440 × 880) and maximized. Each desktop was leased with `tools/lab/desktop_lock.py`, and every lease was released clean.

## Results
- **Settings, Hotkeys and Destinations:** the new layout shows on all three desktops at all three sizes. `ui.settings inspect` agrees on every host, for Hotkeys and General:

  | Page | Window | Columns | Content width |
  | --- | --- | --- | --- |
  | Hotkeys | minimum | 1 | 640 |
  | Hotkeys | default | 2 | 1148 |
  | Hotkeys | maximized | 2 | 1152 |
  | General | minimum | 1 | 768 |
  | General | default | 1 | 880 |
  | General | maximized | 2 | 1552 |
- **History:** the first pass found one bug on m74. At 1060 × 680, after the window had been wider, the details pane kept a wider splitter slot, which left an empty strip and squeezed the list (`m74-history-min-fix.png`, top). Head 4f70b852 fixes it. The retake passes on all three desktops at all three sizes, including three wide→minimum round trips on m74 (bottom).
- In the first pass, desktop notifications covered some window chrome on m74 and f44, in both builds. The retake dismissed them first. Each folder's `report.md` has the full per-host table.

## Annotated pictures
- `k72-hotkeys-max.png`: Hotkeys, maximized. Before: the long caption wraps and half the window is unused. After: one card per group in two columns, and the caption is on one line.
- `k72-general-max.png`: General, maximized. Two columns, left column first.
- `k72-destinations-default.png`: Destinations at the default size. The form widens from 760 to 880 px.
- `k72-history-max.png`: History, maximized. The details pane takes its share and the preview grows (after frame from head 4f70b852).
- `m74-hotkeys-min.png`: Hotkeys at the minimum size on Cinnamon X11. One card per group, nothing cut off.
- `m74-history-min-fix.png`: the History bug the proof found, and the fix.
