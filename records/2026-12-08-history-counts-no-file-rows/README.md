# History counts rows that stored no file (#2443)

Real-desktop check on aurora-amd (Aurora Fedora 45, Plasma Wayland) at 2026-12-08 20:10 UTC, under the aurora-amd desktop
lock. A private resident ran a dev build of put.gd-desktop 6ac1790477ab31fba2123ffbfbb167914b72b719 (branch fix/refusals-not-failures) with its own XDG folders.
Its History held 6 stored files (synthetic uploads to a loopback receiver) and 4 rows that stored no file: three refused
requests shown as "Didn't start" and one more.

The sidebar's All items, the heading's count and the Today count all read 10, matching the rows shown; before this change
they counted only the 6 stored files. The pager's range uses the same total; it is hidden on a single page, and the
gui_history_view test checks it ("Items 1–2 of 2").

Result: pass.
