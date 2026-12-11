# Issue #2530: AppImage Command Line Tools in `~/.local/bin` (PR #2541)

Before-and-after full-desktop verification screenshots captured on Aurora Fedora 45 Atomic (`testing-45.20261101.2`, Plasma 6.8.2 on Wayland, `/home -> /var/home`).

## Builds

- **Before:** `putgd-26.1211.8623-nightly-x86_64.AppImage` (`v26.1211.8623-nightly`)
- **After:** `putgd-26.1211.8636-dev+g81e55b2e2fa1-x86_64.AppImage` (PR #2541 head `2e1e996d6c3ddbc27ce41d2dbdae7e5fad9ead7a`, CI run `48835565007`, SHA-256 `9a20462c2fa4cc056dda14c6e012b72a438c71d7ac95955151b71d662ad1b792`)

## Screenshots

1. `01-before-nightly.png` — Nightly AppImage Settings -> General: File manager goes directly into Updates with no Command line section.
2. `02-after-active.png` — Candidate AppImage default-on state: new Command line card checked by default with full-width status `putgd and putgd-cli are ready in ~/.local/bin.`
3. `03-after-disabled.png` — Candidate AppImage toggled off via `putgd-cli settings.patch`: managed shims removed cleanly (`Off. Managed commands removed from ~/.local/bin.`).
4. `04-after-conflict.png` — Candidate AppImage with a user-owned script at `~/.local/bin/putgd-cli`: refuses to overwrite the user file and reports `Skipped putgd-cli in ~/.local/bin because a file put.gd does not manage is already there.`
