# GNOME extension list read with dconf-service's environment (#2307, round 3)

What was tested: whether a put.gd resident started with private `HOME`, `XDG_CONFIG_HOME`,
`XDG_DATA_HOME` and `XDG_RUNTIME_DIR` on the real GNOME session bus rewrites
`org.gnome.shell enabled-extensions` and turns off the user's other extensions. This round's
build reads the running dconf-service's environment from `/proc/<pid>/environ` (service started
with a Peer.Ping, PID and UID from the bus) and runs every `gsettings` call with its `HOME`,
`XDG_CONFIG_HOME`, `XDG_DATA_HOME`, `XDG_RUNTIME_DIR`, `XDG_DATA_DIRS`, `XDG_CONFIG_DIRS` and
`DCONF_PROFILE`, unset where the service has none. It writes nothing when that fails.

- Host: f44 (Fedora 44, GNOME Shell 50.6, Wayland), desktop lock `i2307`, 2026-12-03 14:59-15:00 UTC.
- Before: the installed nightly RPM, `putgd 26.1202.7925-nightly`.
- After: put.gd-desktop branch `fix/gnome-extension-list-private-dconf` at `bb49729db`, built on
  f44 with `cmake --preset dev` (`putgd 26.1203.10-dev+gbb49729db398`).
- `run.sh` is the exact driver: start the resident, poll the list every 0.5 s for 12 s, ask
  `desktop.setup` and `desktop.setup.recheck`, stop it by PID, print both extensions' state.

Results (`f44-runs.txt`):

- The nightly dropped `appindicatorsupport@rgcjonas.gmail.com` 0.5 s after start.
- The fixed build left the list unchanged.
- With put.gd's entry removed by hand and an uninstalled `not-installed@example.org` added, the fixed
  build appended its entry and kept every other entry. A write happens only after the service's
  environment was read, so this also shows the `/proc` read works on a real session.

After every run the list was set back to `['background-logo@fedorahosted.org', 'putgd@put.gd',
'appindicatorsupport@rgcjonas.gmail.com']` and both extensions were confirmed ACTIVE.
