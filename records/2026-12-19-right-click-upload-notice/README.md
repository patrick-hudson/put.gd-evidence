# Right-click upload notice: stale Tier 1 oracle (v26.1217.8757-nightly)

The Tier 1 run of 2026-12-18 12:30Z marked **Right-click upload** red on all seven rows with
`timeout: desktop notification: Upload complete`. The app was right; the recipe's expected notice
body was a copied literal of `tray.copy.holds_last`, which #2685 reworded.

- `kde-v26.1217-nightly-red-after-timeout.png`: the nightly's k72 frame after the 112 s wait. The
  three files were uploaded; the banner had already gone, so the frame shows no notice.
- `kde-v26.1217-fixed-oracle-banner.png`: the same cell rerun on k72 (Kubuntu 26.04 KDE guest,
  `nightly_desktops.py --worker k72 --row "Kubuntu KDE" --flow file_manager_upload`) against the
  published v26.1217.8757-nightly packages (build 9e0bac7c80b6be001f5ae1243c3132473d31f006, SHA256SUMS
  verified), driver = nightly 01152cbb3 plus the fix. The banner reads "3 files uploaded. 3 links
  copied to clipboard. Links copied as uploads finished. The clipboard holds the last link." The
  cell is green on attempt 1: three History rows, exact bytes, auto-copy of the last link.
- `k72-recheck-results.json`: the worker's redacted result for that recheck.
