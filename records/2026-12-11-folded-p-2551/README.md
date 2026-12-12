# Folded P on Linux panels

[PR 2552](https://github.com/patrick-hudson/put.gd-desktop/pull/2552) changes the default put.gd artwork and adds native 16 and 22 px tray frames. The baseline is `a8f33e75f6d607a8c13bc6a7827db25d8b4b3d0a`. The candidate is `1c7fb9fbedf5048e63a27b2e86373fbda8fb6ce7`.

![Launcher and panel comparison](overview.png)

## What ran

A private C++20 driver compiled the two revisions of NativeTray, IconArt and Theme with put.gd's tray menu, catalog and common drawing code. It called NativeTray::setActivity with synthetic states on each real desktop session bus. The driver ran first with the old code, then with the new code, against the same panel. It used the distribution's dynamically linked Qt. No files were uploaded or recorded. The app tiles in the overview come from Qt's liftApp renderer.

| Desktop | Qt | Panel | Evidence |
| --- | --- | --- | --- |
| Debian 13 Plasma 6.3.6 Wayland | 6.8.2 | 22 px | [Plasma](d69-panel.png) |
| Fedora 44 GNOME 50.6 Wayland with AppIndicator | 6.11.2 | 16 px | [GNOME](f44-panel.png) |
| Linux Mint 22.3 Cinnamon 6.6.9 X11 | 6.4.2 | 24 px | [Cinnamon](m74-panel.png) |

Each row covers idle, capture, processing, 50% upload, completion, error, recording and pause. Both the turkey and the tree also ran at idle, 50% upload and completion. The green fill covers the lower part of each silhouette at 50%. A check appears at bottom right on completion. The default mark leaves the top right clear for recording, pause and error.

## Two independent checks

- **Published frames.** The repository's tray probe checked the desktop watcher and the exact process ID. The candidate exported 24, 48, 72, 22 and 16 px in that order. For every candidate state the SHA-256 of each IconPixmap matched the direct Qt render encoded in network ARGB order. The previous build exported 24, 48 and 72 px plus 16 px for the turkey.
- **Visible panel.** A shared, read-only RFB connection sampled the live display on the builder. Switching from idle to capture located the item. A search compared that region with renders at several sizes over the local panel color. Only the matching icon squares left each host. The annotated sheets show those actual pixels with nearest-neighbor enlargement. The screen comparison measures mean absolute RGB channel error on the 0–255 scale. It allows compositor rounding. The frame hashes above apply only to the bus payload.

During the first pass at `787d9b381`, GNOME still scaled a larger default frame. The idle screen error was 7.68 against the direct 16 px render. Adding a native frame for all states brought it to 0.10. The separate 22 px frame keeps Plasma from scaling the 24 px artwork.

Driver binaries built on Mint with GCC, Ninja and Qt 6.4.2. SHA-256 for the baseline was `a4ceffd8e305e7be835813f6c5ddfd49b4c075a75d185c5331220fd41ce9d19e` and the candidate was `1340eb986a15740a7c9a6878283ffc0f73b67e94e054f587b85ef2b8bfd84ded`.

These checks exercise tray rendering and delivery. They do not establish capture, upload, recording, memory or release acceptance.

## Live screen measurements

Each pair is the mean absolute RGB error before and after, relative to each version’s own direct render at the observed panel size. The result includes the effect of the panel background and any scaling.

| State | GNOME 16 px | Plasma 22 px | Cinnamon 24 px |
| --- | --- | --- | --- |
| Idle | 2.87 → 0.1 | 4.85 → 0.11 | 1.22 → 1.37 |
| Capture | 2.22 → 0.1 | 3.87 → 0.11 | 0.99 → 1.14 |
| Process | 2.41 → 0.1 | 4.13 → 0.11 | 1.06 → 1.2 |
| 50% | 4.29 → 0.1 | 3.86 → 0.1 | 1.47 → 1.62 |
| Done | 3.96 → 0.13 | 3.85 → 0.14 | 1.16 → 1.13 |
| Error | 3.13 → 0.09 | 4.81 → 0.12 | 1.12 → 1.66 |
| Live | 3.0 → 0.09 | 4.87 → 0.1 | 1.14 → 1.84 |
| Paused | 4.66 → 0.1 | 6.57 → 0.13 | 1.35 → 2.05 |
| Turkey | 0.11 → 0.11 | 6.03 → 0.15 | 2.9 → 2.9 |
| Turkey 50% | 0.11 → 0.11 | 4.5 → 0.16 | 3.8 → 3.8 |
| Turkey done | 0.13 → 0.13 | 4.91 → 0.18 | 2.14 → 2.14 |
| Tree | 2.23 → 0.1 | 4.0 → 0.1 | 2.77 → 2.77 |
| Tree 50% | 3.49 → 0.11 | 3.27 → 0.09 | 3.89 → 3.89 |
| Tree done | 3.54 → 0.11 | 3.36 → 0.12 | 1.84 → 1.84 |
