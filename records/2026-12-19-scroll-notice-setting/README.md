# Scroll capture warnings follow Show desktop notifications

What was tested: the notification that a finished scrolling capture's warning raises
("Scrolling capture stopped", "Scrolling capture incomplete", "Scrolling capture may have
gaps"), with Settings → Show desktop notifications off and on. Found in the #2708 masking
round on aurora, where the harness turned notifications off and still got these notices,
which then stood still inside later captures' region.

Builds:
- Baseline: published nightly deb 26.1216.8702 (gitCommit 3e325611bb9a0babfbb9958d05324c23c8b660b2).
- Candidate: 26.1219.8894-dev+g67570fc6504d (gitCommit 67570fc6504d98ec73972ac3144cc28fa500228d,
  gitTree 6b403f04559b94c4c58fdc64d6466a403966d2f2), debs from CI run 50465413732 on branch
  candidate/scroll-notice-setting.

Hosts: k72 (Kubuntu 26.04, Plasma Wayland, scale 1) and m74 (Linux Mint 22.3, Cinnamon X11),
each under its desktop lock. Target: a fullscreen GTK 4 ruler (600 rows) captured with
auto-scroll and a 5,000 px cap, so every capture ends `height_cap`. Each case ran in an isolated
resident (own XDG directories) with a local-only destination; Notify calls recorded with
dbus-monitor; frames from the wall VNC tiles.

Results:
- Nightly, notifications off (k72): the "Scrolling capture stopped" notice shows and stays
  after the resident quits (`k72-nightly-notifications-off-warning-shows.png`).
- Candidate, notifications off (k72 and m74): no Notify on the bus, nothing on screen; the
  History note and the Error log entry `scroll_height_cap` are still written.
- Candidate, notifications on, two captures in one resident (k72 and m74): capture A's notice
  shows; capture B's prepare logs "Notifications closed for a scroll capture" (count 2) and the
  notice is absent from B's image.
- Before the work, k72 still showed a two-day-old "Scrolling capture incomplete" notice left by
  an earlier harness resident (`k72-orphan-two-days-old.png`); it and other leftover put.gd
  notices on k72, m74 and d69 were closed afterwards.

Both hosts were returned to the published nightly 26.1218.8782 afterwards.
