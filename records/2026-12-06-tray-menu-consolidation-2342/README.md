# System tray menu consolidation (#2342)

Before/after desktop captures and UI catalog / Omarchy 24-glyph card verification for the consolidated depth-1 system tray menu (`16` rows idle, `16` rows with encrypted destinations enabled, `21` rows worst-case).

## Measured idle tray menu dimensions (1920×1080)

| Desktop | Before (26 rows idle) | After (16 rows idle) | Height delta | Width delta |
| --- | --- | --- | --- | --- |
| KDE Plasma 6.8 Wayland (Aurora Fedora 45) | 233 × 637 px | 174 × 390 px | -38.8% | -25.3% |
| GNOME 50 Wayland (Fedora 44, AppIndicator) | 279 × 905 px | 230 × 553 px | -38.9% | -17.6% |
| Cinnamon X11 (Linux Mint 22.3) | 263 × 576 px | 210 × 353 px | -38.7% | -20.2% |

## Annotated comparison sheets

- `kde-plasma-wayland-before-after-annotated.png`
- `gnome-wayland-before-after-annotated.png`
- `cinnamon-x11-before-after-annotated.png`
- `ui-catalog-and-omarchy-24glyph-annotated.png`

## Raw captures & catalog

- `full-desktop/` — uncropped 1920×1080 before/after and expanded submenu (`Other captures`, `Files & albums`) captures across KDE Plasma Wayland, GNOME Wayland, and Cinnamon X11.
- `catalog/` — `putgd-ui-catalog` Qt fallback tray renders and `tray-native-layout.txt` (including the 24-glyph Omarchy card audit across all states: 0 top-level truncations).
