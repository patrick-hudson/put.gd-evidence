# Hotkeys page first view: rows side by side from the first frame

Patrick reported that on the first view of Settings > Hotkeys after opening the window, every
row put its caption above its key, and the rows only snapped side by side after a later capture
refreshed the page. Cause: the page is built hidden, so each row still had Qt's unplaced 100 px
width when the editor measured it; the editor re-measured only on its own resize, which runs
before its rows are laid out.

What was captured: `test_gui_settings_capture` (offscreen Qt 6.11.2, Fedora 45 toolbox on
aurora-amd) opens MainWindow at 1440x880 on Settings > General, waits for the opening snapshot,
clicks Hotkeys in the rail, and grabs the window as soon as the rows first paint, with no
snapshot or status refresh in between. Dark and light themes.

- `first-view-before-*.png`: nightly `597cde259` (unfixed). Every row is stacked.
- `first-view-fixed-*.png`: branch `fix/hotkey-first-view-layout` at `cb6e22479` (source
  checked by SHA-256 against the built tree). Rows are side by side.
- `hotkeys-first-view-{dark,light}.png`: annotated before/after pairs used in the pull request.

Result: the regression test `hotkeyRowsAreInlineOnTheFirstViewOfTheirPage` fails on nightly and
passes with the fix; `hotkeyRowsStackWhenNarrowAndUnstackWhenWide` likewise. All 20 `gui_*`
ctest suites pass on aurora with the fix.
