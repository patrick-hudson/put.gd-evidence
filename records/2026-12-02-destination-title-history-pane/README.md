# Destination name and History details fit (PR #2259, issue #2258)

Catalog renders (offscreen `putgd-ui-catalog`, window-width sweep) for put.gd-desktop PR #2259, head `2a26c91242fe6c1e993ba9080636f3fbf162b961`, built on k72 (Kubuntu 26.04).

- `2259-destination-header.png`: an S3 destination named "Project archive" in Destinations at 150% text in the minimum window (1060 × 680). Before, on nightly from before #2256, the name was cut to "Proje…" because "Make default…" and "⋯" shared its row. After, those actions move under the name and the name is whole.
- `2259-history-pane.png`: History's details at 1060 × 680, right edge at 2× zoom. Before, on #2256's build, the content was sized without the pane's scroll bar, so Copy link ran into it (6 px of content past the viewport). After, the content fits beside the scroll bar.

The width sweep now fails on any widget that ends past the side of its scroll area. It reports none at either text size with this change, and fails without the History fix.
