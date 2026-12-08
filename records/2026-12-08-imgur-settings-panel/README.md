# Imgur Settings panel and "Other uploads" card (PR 3 of the Imgur destination)

Renders of Destinations → Imgur from put.gd's own UI catalog (putgd-ui-catalog, tests/gui/ui_catalog.cpp),
built from put.gd-desktop branch feat/imgur-settings at commit 8aa1bcc965059ad14ba134f2e2f61905733bbdad (on feat/imgur-provider e3d52fefc).
Run on the m74 builder (Linux Mint 22.3, Qt 6.4.2) under xvfb-run with QT_QPA_PLATFORM=xcb, dark theme,
at the catalog's default width of 1060 px; the two full-panel shots make the window 1700 px tall so the
whole panel shows from the title down through its last card.

- settings-imgur-full-not-linked.png: a new Imgur destination, Anonymous, Browser Automatic, Other uploads
  "Go to: Don't upload" with its help text.
- settings-imgur-full-linked.png: the same destination linked to "Backup S3", added through Go to's
  "Add destination…" and linked once saved; the help text names where text, other files, recordings,
  encrypted links and albums go.
- settings-imgur-signed-in.png: Account set to Signed in before any check: the sign-in state line,
  Sign in and Sign out, and the note about the window Sign in opens.

All data is synthetic. Same tree: 26 gui/imgur/tray/main_window/encrypt/file_uploads/routing ctest suites,
check_layers, check_test_waits, test_rounded_corners and the MCP helper suite passed.
