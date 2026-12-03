# GNOME extension list with a private XDG_CONFIG_HOME (#2307)

What was tested: whether a put.gd resident started with private `XDG_CONFIG_HOME`,
`XDG_DATA_HOME` and `XDG_RUNTIME_DIR` on the real GNOME session bus rewrites
`org.gnome.shell enabled-extensions` and turns off the user's other extensions.

- Host: f44 (Fedora 44, GNOME Shell 50.6, Wayland), desktop lock `i2307`, 2026-12-03 14:19-14:23 UTC.
- Before: the installed nightly RPM, `putgd 26.1202.7925-nightly` (`/usr/bin/putgd`).
- After: put.gd-desktop branch `fix/gnome-extension-list-private-dconf`, head `6bbfe0c0d`,
  built on f44 with `cmake --preset dev` (`putgd 26.1203.10-dev+gc0cde6ec28d5.dirty`: commit
  c0cde6e plus the refusal message's final wording, which is the squashed head).
- `run.sh` is the exact driver: start the resident, poll the list every 0.5 s for 12 s, ask
  `desktop.setup` and `desktop.setup.recheck`, stop it by PID, print both extensions' state.
- `probe.cpp`, linked against the same `putgd_gnome` library, prints the Shell's view as put.gd
  parses it and what `runExtensionSetup` decides, because the resident's reported state is
  `login_required` for an unrelated reason (Shell has extension version 25 loaded, package 27).

Results:

- `before-nightly.txt`: the nightly dropped `appindicatorsupport@rgcjonas.gmail.com` 0.5 s after
  start (AppIndicator went INACTIVE). Same with a private HOME as well.
- `after-fix.txt`: the fixed build left the list unchanged, with private XDG dirs and with a
  private HOME as well. In the second case the probe shows the gsettings read
  `['background-logo@fedorahosted.org']`, the Shell's view (mode `user`, three extensions on) and
  setup refusing with `settings_unavailable`.
- `after-fix-normal-append.txt`: with put.gd's entry removed by hand, the fixed build appended
  it and kept AppIndicator.

After every run the list was set back to `['background-logo@fedorahosted.org', 'putgd@put.gd',
'appindicatorsupport@rgcjonas.gmail.com']`, and both extensions were confirmed ACTIVE.
