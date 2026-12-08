# Hyprland: History's delete confirmation over a full-screen History window (#2433)

What was tested: the Tier 1 S3 live cell (`outcomes_live.s3_region_upload`) on Hyprland (Omarchy 4.6, Hyprland 0.57.2), golden `omarchy-hyprland-20261206`, guest run `hc1` on m74, using the published v26.1208.8157-nightly AppImage (build `597cde2597912daf2efaf04ffa93e30661c77a99`). The driver was the 8157 nightly's own driver commit `03efcd24b` with the #2433 probe change applied, because live admission requires the driver's secret pin to match the build.

- `1-before-8157-nightly-confirmation-refused.png`: frame from the 8157 nightly (evidence m74 `~/ne/08f208f9/hyprland-(omarchy)`). The confirmation is drawn over History, which Omarchy 4.6 made full-screen (`misc:on_focus_under_fullscreen = 1`). The unpatched driver refused to click **Delete 1 file** with "obscured by 'put.gd'". The same failure reproduced on a fresh guest with the unpatched driver (run `s3-2`).
- `3-after-confirmation-the-driver-clicked.png`: the confirmation the patched driver clicked (run `s3-4`).
- `2-after-patched-driver-deleted.png`: History afterwards: "Deleted from destination". The cell's own S3 check confirmed the object gone (`s3_origin_absence_count=1`).

While the dialog was open, `hyprctl -j clients` reported History with `fullscreen: 2`, and the dialog with `floating: true`, `allowedOverFullscreen: true` and `focusHistoryID: 0`. Result: all six interactions in the cell passed, with no cleanup errors and no live-cleanup marker left behind.
