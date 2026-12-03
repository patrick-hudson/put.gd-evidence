# GNOME extension list read with the session's environment (#2307, round 2)

What was tested: whether a put.gd resident started with private `XDG_CONFIG_HOME`,
`XDG_DATA_HOME` and `XDG_RUNTIME_DIR` (and in two runs a private `HOME`) on the real GNOME
session bus rewrites `org.gnome.shell enabled-extensions` and turns off the user's other
extensions. This round's build reads HOME, XDG_CONFIG_HOME, XDG_DATA_HOME and DCONF_PROFILE
from the systemd user manager over the session bus and writes nothing when it can't.

- Host: f44 (Fedora 44, GNOME Shell 50.6, Wayland), desktop lock `i2307`, 2026-12-03 14:40-14:42 UTC.
- Before: the installed nightly RPM, `putgd 26.1202.7925-nightly`.
- After: put.gd-desktop branch `fix/gnome-extension-list-private-dconf` at `a740c680c`, built on
  f44 with `cmake --preset dev` (`putgd 26.1203.10-dev+ga740c680cd4d`).
- `run.sh` is the exact driver: start the resident, poll the list every 0.5 s for 12 s, ask
  `desktop.setup` and `desktop.setup.recheck`, stop it by PID, print both extensions' state.

Results (`f44-runs.txt`, `f44-append-run.txt`):

- The nightly dropped `appindicatorsupport@rgcjonas.gmail.com` 0.5 s after start.
- The fixed build left the list unchanged, with private XDG directories and with a private HOME as well.
- With put.gd's entry removed by hand and an uninstalled `not-installed@example.org` added, the fixed
  build (private HOME too) appended its entry and kept every other entry.

After every run the list was set back to `['background-logo@fedorahosted.org', 'putgd@put.gd',
'appindicatorsupport@rgcjonas.gmail.com']` and both extensions were confirmed ACTIVE.
