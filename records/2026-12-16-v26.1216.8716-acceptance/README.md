# Stable draft v26.1216.8716 acceptance

**Passed for the agreed 8716 campaign on December 17, 2026 UTC.** Testing began on December 16. This record covers the staged files before signing or publication. The [receipt](acceptance.json) binds each check to its installer and lists the checks deferred for this build.

Patrick delegated the choice of acceptance scope to the senior manager. On December 16 at 23:56 UTC the manager chose the [7501 precedent](https://github.com/patrick-hudson/put.gd-evidence/tree/c1bb5cb9d20f902a7f3b8d68af5d8ca5011654c6/records/2026-12-01-v26.1201.7501-acceptance) plus the current physical, lifecycle, integration and regression work. The decision applies only to 8716 and leaves the standing matrix unchanged.

## What was verified

[Release run 49913047314](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/49913047314) staged [9a54244a076ea0b40ad57e26ca8755af41efb7f8](https://github.com/patrick-hudson/put.gd-desktop/commit/9a54244a076ea0b40ad57e26ca8755af41efb7f8). The full-history checkout had 8,716 commits and tree `460106077477ebd92849a6561005d631b56144cc`. All 19 draft files matched, including the checksum list covering the other 18. Four paired source assets matched their delivery manifest. CI supplied the production rebuild receipt for all 18 programs.

Both the hosted and independent audits reported 171 findings, two existing policy dispositions and zero blockers. The ICU disposition expires January 21, 2027 and SQLite on March 1, 2027. Ten High FFmpeg 9.1 records listed no fixed version. No new exceptions were added.

The Proton upstream review covered the change from Drive SDK 0.23.0 to 0.25.0. It identified no mandatory migration. All seven packaged helpers and manifests matched the exact-source rebuild. The December 8 workload measurements apply only to the identical helper. The standard desktop runs below supply the current live upload checks.

## Desktop evidence

The seven standard guests passed 128 checks. A separate Ubuntu GNOME Wayland guest passed 18 checks on the mounted AppImage after removing the preinstalled DEB. The isolated file-manager profile selected the Nautilus Scripts submenu. The worker used the desktop tooling at `3e325611bb9a0babfbb9958d05324c23c8b660b2`, unchanged under `tools/lab` at the release commit. All qualifying attempts identified the current build. Each row lists its own installer digest.

On Ubuntu 24.04.5, GNOME 46 used native X11 and the xcb plugin. All nine window, desktop, region, clipboard and cancellation checks passed. After 180 seconds the only remaining process was the resident at 12,668 KiB RSS and 9,346 KiB PSS. The Mint two-display guest verified independent paste and cancellation on actual activation of a second window, Escape and right-click. Both grabs were released.

Physical Mint, Kubuntu, Debian and Aurora covered configured idle memory and moving MP4, WebM, GIF and WebP exports. Kubuntu also ran native and mounted X11 recording and returned to Wayland. Debian exercised the portal separately. Fedora 44 used fresh GNOME 50 Wayland guests, including the extension, Mutter and portal recording, refusal with a placeholder encoder, Cisco OpenH264 and mounted x264.

The 17 physical scrolling images from Mint, Kubuntu, Aurora and Debian reached the end at 1280 by 4000 with zero skipped frames and all 1,000 barcode cells correct in each image. Mint contributed five DEB captures including the split-step regression. Fedora 44 passed 16 unattended captures across RPM and AppImage, 100% and 125%, original and detailed fixtures, with normal and delayed delivery. Four real pointer takeovers paused capture. The receipt also lists the Omarchy, Budgie and Aurora guest controls.

Fresh install, upgrade from 26.1201.7501, retention and removal covered all six native installers. Mint checked login startup, disable and active removal for native and mounted builds. Native checks also covered legacy migration, recreation after reinstall and inactive cleanup on the next login. The editor, memory and MCP checks are listed separately. Screenshots, account state and raw logs remain private.

## Attempts and limits

- The first independent audit ended with status 143. The signal source is unconfirmed. A separate full audit on another builder completed and matched CI.
- The initial Kubuntu desktop run stopped at the remote object check. The identified test object was conditionally removed with HTTP 204. The object, prefix and versions were verified absent. The fresh full rerun supplied all 19 qualifying checks.
- The first Kubuntu AppImage GIF and Debian WebP recording attempts timed out. The retries passed. Neither timeout is counted as a pass.
- Five Fedora preflight stops preserved the blocked views. Scored scrolling runs used clear fixtures without resuming paused operations.
- The initial Mint fixture exited after the first window check. The retained run used the driver's keep option. The MCP observer was corrected to read the returned mime_type field.
- The first Ubuntu X11 fixture stopped before capture because the isolated harness lacked tests/desktop/common.yaml. The complete rerun used the verified file from the tag.
- First-launch windows are separate from configured tray-only idle samples. Only the settled 180-second measurements are used for configured idle.

The following cases were deferred for 8716. None count as passes.

- Remaining unequal-monitor combinations, capture delays, repeat runs and associated older-helper and session-lock permutations.
- Extended recording edits, undo, counter, audio combinations, seam and static-content checks beyond the listed exports.
- Remaining manual and mixed-driver scrolling, browser, sticky-content, long-page, height-limit, recovery, hotkey and MCP scrolling permutations.
