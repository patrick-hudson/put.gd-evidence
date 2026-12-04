# PR #2327: Settings -> Hotkeys Redesign (Before vs. After Screenshots)

Annotated before/after full-desktop and UI catalog screenshots verifying the Settings -> Hotkeys redesign from [PR #2327](https://github.com/patrick-hudson/put.gd-desktop/pull/2327) (companion docs PR #2329), merged into `nightly` at `3da01c5d30ce014858730d6efb2f571250c8edaa` and published in `v26.1204.8118-nightly`.

Unannotated raw captures are preserved under `raw/`; annotated finals with extended footers and non-obstructive callouts are at the record root.

## Builds Compared

| Role | Release Tag | Commit | Verified Artifact(s) & SHA-256 |
| --- | --- | --- | --- |
| **Before** | `v26.1203.8061-nightly` | pre-PR #2327 | `putgd-26.1203.8061-nightly-x86_64.AppImage` (`e80fc78afcb79a4cc2d52ccd45da431f49b96b27e24daf33bcf917b4c4b78a65`, aurora-amd); installed `putgd-26.1203.8061~nightly-1.fc44.x86_64` (f44); installed `putgd 26.1203.8061~nightly` deb (m74) |
| **After** | `v26.1204.8118-nightly` | `3da01c5d30ce014858730d6efb2f571250c8edaa` (PR #2327 merged at `edad90b49`, docs PR #2329 at `3da01c5d3`) | `putgd-26.1204.8118-nightly-x86_64.AppImage` (`a0b438e84f7d28df046ee3ca4b8038dc3d8e98392345953ad5ce3b0d7717e195`, all three physical desktops) |

## Physical Desktop Hosts & Environments

| Host | OS | Desktop / Compositor | Session | Resolution | Notes |
| --- | --- | --- | --- | --- | --- |
| `aurora-amd` | Aurora Fedora 45 (`testing-45.20261101.2`) | KDE Plasma 6.8.2 / KWin 6.8.2 | Wayland (Dark) | 1920×1080 | Live `org.kde.KGlobalAccel` bindings; external `setForeignShortcutKeys` edit (`Ctrl+Shift+3` -> `Meta+F3`) verified live with inline `Changed in System Settings` + `Restore Ctrl+Shift+3`, then cleanly restored |
| `f44` | Fedora Linux 44 (Workstation Edition) | GNOME Shell 50.6 | Wayland (Light) | 1920×1080 | Live GNOME extension `putgd@put.gd` active (`appindicatorsupport@rgcjonas.gmail.com` active); zero system package churn |
| `m74` | Linux Mint 22.3 (Zena) | Cinnamon 6.6.9 | X11 (Light) | 1920×1080 | Live X11 global bindings (`put.gd holds these keys while it runs.`) |
| UI Catalog | `putgd-ui-catalog` | Offscreen catalog render | Dark & Light | 1440×960 | Reference renders from PR #2327 (`06-settings-shortcuts` and `06a-settings-shortcuts-states`) |

## Key Redesign Changes Highlighted

- **Option A 2-column, 4 named cards (17 actions):**
  - Left column: **Screen capture** `[10]` (`Capture region`, `Capture window`, `Capture monitor`, `Capture desktop`, `Capture scrolling region`, `Repeat last region`, `Capture region & edit`, `Capture scrolling region & edit`, `Capture region (encrypted)`, `Record screen`)
  - Right column: **Copy to clipboard** `[2]` (`Copy text from region`, `Copy image from region`), **Upload** `[3]` (`Upload clipboard`, `Upload files…`, `Upload encrypted files…`), **Albums** `[2]` (`Make an album`, `Make an album from images…`)
- **Set vs. unset keycap differentiation:** Filled set keycaps with adjacent clear (`×`) buttons vs. subdued `Not set` keycaps, plus single-line desktop holder caption.
- **5 newly exposed actions:** `Capture region (encrypted)`, `Upload files…`, `Upload encrypted files…`, `Make an album`, and `Make an album from images…`.
- **External desktop shortcut edit preservation & Restore:** On KDE Plasma Wayland, external edits via `KGlobalAccel` update the live keycap (e.g., `Meta+F3`) and display `Changed in System Settings from Ctrl+Shift+3.` with a one-click `Restore Ctrl+Shift+3` action instead of failing as a conflict.

## Screenshot Inventory

| Annotated Image | Raw Original | Environment | Build / Scenario |
| --- | --- | --- | --- |
| `kde-before-v26.1203.8061.png` | `raw/kde-before-v26.1203.8061.png` | Aurora Fedora 45 · KDE Plasma 6.8.2 Wayland (Dark) | Before (`v26.1203.8061-nightly`): unlabeled cards, 12 actions |
| `kde-after-v26.1204.8118.png` | `raw/kde-after-v26.1204.8118.png` | Aurora Fedora 45 · KDE Plasma 6.8.2 Wayland (Dark) | After (`v26.1204.8118-nightly`): 4 named cards, 17 actions, live KDE bindings |
| `kde-after-changed-restore-v26.1204.8118.png` | `raw/kde-after-changed-restore-v26.1204.8118.png` | Aurora Fedora 45 · KDE Plasma 6.8.2 Wayland (Dark) | After (`v26.1204.8118-nightly`): external KDE edit (`Ctrl+Shift+3` -> `Meta+F3`) showing `Changed in System Settings` + `Restore Ctrl+Shift+3` |
| `gnome-before-v26.1203.8061.png` | `raw/gnome-before-v26.1203.8061.png` | Fedora 44 · GNOME Shell 50.6 Wayland (Light) | Before (`v26.1203.8061-nightly`): unlabeled cards, 12 actions |
| `gnome-after-v26.1204.8118.png` | `raw/gnome-after-v26.1204.8118.png` | Fedora 44 · GNOME Shell 50.6 Wayland (Light) | After (`v26.1204.8118-nightly`): 4 named cards, 17 actions, live GNOME extension |
| `cinnamon-before-v26.1203.8061.png` | `raw/cinnamon-before-v26.1203.8061.png` | Linux Mint 22.3 · Cinnamon 6.6.9 X11 (Light) | Before (`v26.1203.8061-nightly`): unlabeled cards, 12 actions |
| `cinnamon-after-v26.1204.8118.png` | `raw/cinnamon-after-v26.1204.8118.png` | Linux Mint 22.3 · Cinnamon 6.6.9 X11 (Light) | After (`v26.1204.8118-nightly`): 4 named cards, 17 actions, live X11 bindings |
| `catalog-before-dark.png` | `raw/catalog-before-dark.png` | UI Catalog · Dark (1440×960) | Before: `06-settings-shortcuts` legacy layout |
| `catalog-after-dark.png` | `raw/catalog-after-dark.png` | UI Catalog · Dark (1440×960) | After: `06-settings-shortcuts` Option A redesign (Dark) |
| `catalog-after-light.png` | `raw/catalog-after-light.png` | UI Catalog · Light (1440×960) | After: `06-settings-shortcuts` Option A redesign (Light) |
| `catalog-after-states-dark.png` | `raw/catalog-after-states-dark.png` | UI Catalog · Dark (1440×960) | After: `06a-settings-shortcuts-states` (named conflict, external change + Restore, readiness note) |
