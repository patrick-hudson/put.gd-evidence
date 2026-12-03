# GNOME extension list with the dconf-service owner check (#2307, round 4)

What was tested: whether a put.gd resident started with private `HOME`, `XDG_CONFIG_HOME`,
`XDG_DATA_HOME` and `XDG_RUNTIME_DIR` on the real GNOME session bus rewrites
`org.gnome.shell enabled-extensions` and turns off the user's other extensions. This round's
build takes the unique owner of `ca.desrt.dconf`, its PID and UID, reads `/proc/<pid>/environ`,
and checks the owner again before using it. It runs `gsettings` with dconf-service's values,
while extension files follow the systemd user manager's HOME, XDG_DATA_HOME and XDG_DATA_DIRS.

- Host: f44 (Fedora 44, GNOME Shell 50.6, Wayland), desktop lock `i2307`, 2026-12-03 15:29-15:30 UTC.
- Before: the installed nightly RPM, `putgd 26.1202.7925-nightly`.
- After: put.gd-desktop branch `fix/gnome-extension-list-private-dconf` at `bfedcadba`, built on
  f44 with `cmake --preset dev` (`putgd 26.1203.10-dev+gbfedcadba5ca`).
- `run.sh` is the exact driver: start the resident, poll the list every 0.5 s for 12 s, ask
  `desktop.setup` and `desktop.setup.recheck`, stop it by PID, print both extensions' state.

Results (`f44-runs.txt`):

- The nightly dropped `appindicatorsupport@rgcjonas.gmail.com` 0.5 s after start.
- The fixed build left the list unchanged.
- With put.gd's entry removed by hand and an uninstalled `not-installed@example.org` added, the fixed
  build appended its entry and kept every other entry.

After every run the list was set back to `['background-logo@fedorahosted.org', 'putgd@put.gd',
'appindicatorsupport@rgcjonas.gmail.com']` and both extensions were confirmed ACTIVE.
