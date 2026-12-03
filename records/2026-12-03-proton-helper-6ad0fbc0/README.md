# Proton helper 6ad0fbc0: native relink and desktop/resource acceptance (P6, #2317)

The fix for #2314 (a link password failing to save on KDE about 1 in 300 times) changed the Proton
helper to SHA-256 `6ad0fbc08dcf81f374826adeffd028dbde9ef3bd33edbcee584fd756614dad4b`. This record
holds the evidence that closes its two open gates. The method is #2025's
(`2026-11-25-proton-helper-7fc568ce`), plus a link password saved on every desktop.

**Packages:** the push-CI packages of nightly commit `44769f6ef1c72db6114d85ad44e82b17f04859c6`
(the #2318 merge), from CI run 47200470504. They are **not a published nightly**. Their build
identity is `26.1203.8079-nightly`, and no release carries that tag.

| Package | SHA-256 |
| --- | --- |
| ubuntu24.04 deb (m74) | `b57599c9f67ccb9b623d6756d7f502a43dd46bdb020b038c48b18fbe0d5b17f5` |
| ubuntu26.04 deb (k72) | `c834f2be79b4ee6c320bf93751b4801ea5293cd437dfef043842399d45889ee2` |
| debian13 deb | `6d2cb31ce00569ead56015e2c5f6f389d39d5af5cb32190741f1818a247534f6` |
| fedora44 rpm (f44) | `17f210e6eaacc8320c882a038ea1714810d289482159b33d2dafe93aa58ce94e` |
| fedora45 rpm | `b4c3a4d80509e18b9885b4a026c7db424289228e28a2106b7bf8777ce4bdc3d2` |
| Arch package | `09563919ce692cff26a78fb181aa83a5e1ec38707a8973736649fa42b5ff227d` |
| AppImage | `c3ee473ceb0df52b1f4f8affcec3a72153a2b0d862a31703259774271914de7f` |

**Desktops.** Each ran on a physical builder with the installed package, a private profile, and
the Proton lab account under that builder's desktop lock, Proton lock and quiet lease. After each
run, putgd was put back at the newest version in the host's repository.

| Host | Desktop | Functional | Idle window 1 / 2 (RSS, CPU one core) | Active |
| --- | --- | --- | --- | --- |
| m74 | Mint 22.3 Cinnamon 6.6.9 X11, Qt 6.4.2 | 27/27 | 11.7 MiB 0.003% / 12.7 MiB 0.003% | 4/4 |
| f44 | Fedora 44 GNOME 50.6 Wayland, Qt 6.11.2, AppIndicator tray and putgd@put.gd 27 ACTIVE | 23/23 | 13.1 MiB 0.003% / 13.1 MiB 0.000% | 4/4 |
| k72 | Kubuntu 26.04 Plasma 6.6.6 Wayland, Qt 6.10.2 | 27/27 | 11.6 MiB 0.010% / 11.6 MiB 0.007% | 4/4 |

Each host checked the installed helper hash before measuring. The functional run covered Proton
upload, share, inspect and revoke of every link, plus `link-password`: a random synthetic link
password saved in the desktop keychain through `setup.storeSharePassword` (what Settings calls),
then a link made with it. That passed on all three hosts, including Kubuntu KDE. The remaining
steps were the region-helper lifetime, a normal UI exit (code 0), a 180 s settle, and two quiet
windows of at least 300 s each, with no swap, no helper and host load below 1.

**Findings, none a product failure:**
- f44's first attempt (`p8f1` in `f44-numeric.tar.gz`) failed its two region cases with
  `helper_outdated`. The upgrade moved `putgd@put.gd` from version 25 to 27, and GNOME keeps the
  loaded version until the user logs out and in. After a `gdm` re-login, `p8f3`/`p8f4` passed in full.
- `m74-history.png` shows an "Action failed" notification. The tested resident never sent one: its
  log has no warning notification. Cinnamon keeps earlier lab residents' notifications (see the
  34dda9fa record).
- `f44-history.png` is a stale wall frame (15:46 CST, from the functional run), not the end state.

**Native relink (aurora-amd, putgd-build Toolbx).** The transport was downloaded again from the
public release URLs and verified. Bun 1.4.5 was built fresh from source with the marker patches,
and the helper was relinked from the current overlay. It passed 79 tests (610 assertions), 12
compiled stdio cases, 3 session cases, the stdout drain and the modified Argon/OpenPGP fixture.
`native/` holds the driver scripts. The complete archive is kept on aurora at
`/var/home/patrick/archives/proton-native-relink-2317/` (SHA-256 `11eb2b22…7526`, verified
readback).

**Installers.** `tools/releases/audit_assets.py --proton-ci` ran on d69 from a checkout at
`44769f6ef` and passed for all seven packages above. Each carries helper `6ad0fbc0…` with Bun 1.4.5
and catalog `7bc1aed8…`, and no official Bun advisory applies. The advisory snapshot (byte-identical
to #2025's) was served by `installers/gh-wrapper.sh`.

**Files:**
- `<host>-numeric.tar.gz`: numeric samples, results, events and drivers. No profiles, credentials,
  links or payloads.
- `<host>-history.png`
- `installers/`
- `drivers/`: the P6 scripts.
- `native/`: the relink driver scripts.
