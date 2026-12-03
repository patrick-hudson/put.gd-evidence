# GNOME tray menu keeps closed-time changes (PR #2306)

Tier 1's rerun of v26.1203.8038-nightly went red on Fedora GNOME and Ubuntu GNOME `tray_menu`: the resident reported "Upload encrypted files…" as shown, but the AppIndicator menu didn't have it, and the menu's "Capture output" still said "Local only" while the lane routes captures to S3 ("mixed" on KDE).

## Cause

When the menu opens, GNOME's AppIndicator extension (gnome-shell-extension-appindicator 64) calls `GetLayout`, then `AboutToShow(0)`. When put.gd's `AboutToShow` refresh found a change (in Tier 1, the lane's hotkeys getting bound), it sent `ItemsPropertiesUpdated` and `LayoutUpdated` inside that call. The extension's second layout read cancels the first one's property read after the first had cleared its "items changed" flag, so the changes made while the menu was closed are never re-read: no `GetGroupProperties` follows. `guest-dbus-trace.txt` shows it in a Fedora GNOME guest on f44 (nightly 26.1203.8043 RPM, the real `outcomes.tray_menu` recipe, red there too).

`fakesni.py` is a stand-alone dbusmenu item that replays the sequence on f44's host desktop (GNOME 50.6). `fake-item-lost-vs-fixed.png`: left, sending `LayoutUpdated` from `AboutToShow` (the closed-time conditional row and "Output: mixed" are lost); right, the fix's behaviour (`ItemsPropertiesUpdated` only, reply `true`), with everything shown. Two runs each, same result.

## Fix verified on the candidate

Candidate: branch `candidate/gnome-tray-about-to-show`, commit `11289cf5676961ee0a5ab43d6bbedac9323b053c` (version 26.1203.8044-dev+g11289cf56769), CI run 47117633238 (all jobs passed). The PR's later head only changes comments.

- `fedora-gnome-tray-before-after.png`: Fedora GNOME guest on f44 (Tier 1 golden `transfer-de0468ff530f`, AppIndicator installed and enabled as Tier 1 does). Before: Tier 1's frame on nightly 26.1203.8038. After: `outcomes.tray_menu` passed on the candidate RPM, "Upload encrypted files…" in its agreed place under "Upload files…".
- `ubuntu-gnome-tray-before-after.png`: Ubuntu GNOME guest on d69 (Tier 1 golden `gnome-provisioned-20261016-trimmed-20261113`). Before: Tier 1's frame on 8038. After: `outcomes.tray_menu` passed on the candidate DEB, and "Capture output: mixed" matches the lane.
- `f44-host-hidden-then-shown.png`: f44's own GNOME 50.6 desktop with the AppIndicator extension, the candidate RPM's binaries and a private resident. With no destination the row is hidden; after an S3 destination is set with the menu closed, the next open shows it.
