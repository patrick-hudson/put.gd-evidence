# Proton helper 148d4c62: native relink and desktop/resource acceptance (P6, #592 / #2378)

Updating `@protontech/drive-sdk` to 0.25.0 and `ky` to 2.2.0 (#2378) changed the Proton helper to
SHA-256 `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b`. This record holds the
evidence that closes its two open gates. The method matches #2322 (`2026-12-03-proton-helper-6ad0fbc0`),
including the `link-password` keychain case on every desktop.

**Packages:** the push-CI packages of nightly commit `2ab2b9353a1b17458705d5d62a695a437dc94b55`
(the #2378 merge), from CI run 47963845080. They are **not a published nightly**. Their build
identity is `26.1208.8156-nightly`, and no release carries that tag.

| Package | SHA-256 |
| --- | --- |
| ubuntu24.04 deb (m74) | `231f2bbe75581f7886866b4c5ab15ac4c6175be2333daa034c6e4297be2261d6` |
| ubuntu26.04 deb (k72) | `ac25f955c6882d0d86ba7b33c17831c735d283ecfd15f59f35edaf56619a7ca1` |
| debian13 deb | `facadd4677b40e014b379f0058efc9e7330c51b3641b677d3c5b7e36bf02eaab` |
| fedora44 rpm (f44) | `ea0eb99bc7ce374f009e413715a3780f1dc22639452cf2301667b647a021dc48` |
| fedora45 rpm | `9b67d9a747cd2f968134bfb9cc992bb1af65d3c33313ef3496db393baedf825d` |
| Arch package | `5de13e6e3fad7fc4da75605bc37418429eeede09be6c814070b0e55dd2e032b3` |
| AppImage | `8119ce15cabe941963094b0e28481ee3b476797c3dcc55b8076aa3665a0c6502` |

**Desktops.** Each ran on a physical builder with the installed package, a private profile, and
the Proton lab account under that builder's desktop lock, Proton lock and quiet lease. After each
run, putgd was put back at the newest version in the host's repository (`26.1207.8148~nightly`).

| Host | Desktop | Functional | Idle window 1 / 2 (RSS, CPU one core) | Active |
| --- | --- | --- | --- | --- |
| m74 | Mint 22.3 Cinnamon 6.6.9 X11, Qt 6.4.2 | 27/27 | 11.6 MiB 0.007% / 11.6 MiB 0.003% | 4/4 |
| f44 | Fedora 44 GNOME 50.6 Wayland, Qt 6.11.2, AppIndicator tray and putgd@put.gd 28 ACTIVE | 23/23 | 13.1 MiB 0.000% / 13.1 MiB 0.000% | 4/4 |
| k72 | Kubuntu 26.04 Plasma 6.6.6 Wayland, Qt 6.10.2 | 27/27 | 11.7 MiB 0.007% / 11.7 MiB 0.010% | 4/4 |

Each host checked the installed helper hash before measuring. The functional run covered Proton
upload, share, inspect and revoke of every link, plus `link-password`: a random synthetic link
password saved in the desktop keychain through `setup.storeSharePassword` (what Settings calls),
then a link made with it. That passed on all three hosts (`0.26 s` on m74, `0.28 s` on f44,
`0.28 s` on k72, none redirected elsewhere). The remaining steps were the region-helper lifetime,
a normal UI exit (code 0), a 180 s settle, and two quiet windows of at least 300 s each, with no
swap, no helper and host load below 1.

**Findings, none a product failure:**
- On f44 the RPM upgrade moved `putgd@put.gd` from version 27 to 28, so `gdm` was restarted before
  testing so GNOME Shell loaded version 28. The fresh GNOME login started in Activities Overview,
  so `p9f1` passed 23/23 functional cases and stopped when `Alt+F4` did not close the History
  window from Overview. After sending `Escape` to exit Overview, `p9f2`/`p9f3` passed in full
  without reinstalling; `p9f1` is kept in `f44-numeric.tar.gz`.

**Native relink (aurora-amd, putgd-build Toolbx).** The transport
`proton-sources-0.25.0-crypto2.2.0-bun1.4.5` was downloaded again from the public release URLs and
verified. Bun 1.4.5 was built fresh from source with the marker patches (11m 50s, `-j4`, two Rust
jobs, no resume), and the helper was relinked from the current overlay. It passed 79 tests (617
assertions), 12 compiled stdio cases, 3 session cases, the 1,048,337-byte stdout drain, TinyCC
compile/run and the modified Argon/OpenPGP fixture. `native/` holds the driver scripts. The
complete archive is kept on aurora at
`/var/home/patrick/archives/proton-native-relink-148d/native-proof-148d4c62-complete.tar.gz`
(SHA-256 `4a9020a6…3fce`, 84 members, verified readback).

**Installers.** `tools/releases/audit_assets.py --proton-ci` ran on d69 from a checkout at
`2ab2b9353` and passed for all seven packages above. Each carries helper `148d4c62…` with Bun
1.4.5, SDK `js@0.25.0` and catalog `e79cca5e…`, and no official Bun advisory applies. The advisory
snapshot (byte-identical to #2025's and #2322's) was served by `installers/gh-wrapper.sh`.

**Files:**
- `<host>-numeric.tar.gz`: numeric samples, results, events and drivers. No profiles, credentials,
  links or payloads.
- `<host>-history.png`: end-of-run History screenshots (every link revoked).
- `installers/`
- `drivers/`: the P6 scripts.
- `native/`: the relink driver scripts.
