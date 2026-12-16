# Stable draft v26.1216.8709, 2026-12-16

**Pending.** [Mint scrolling corruption](https://github.com/patrick-hudson/put.gd-desktop/issues/2644) blocks publication and signing. [Issue #2621](https://github.com/patrick-hudson/put.gd-desktop/issues/2621) tracks release acceptance. The [receipt](acceptance.json) identifies the exact asset and placement of each check.

## Why the release is held

On physical Linux Mint 22.3 Cinnamon X11, the Ubuntu 24.04 DEB captured a full-screen GTK 4 ruler through a 1280 × 800 region starting at (240, 140) on the only 1920 × 1080 output. The ruler contained 100 numbered rows, each 40 pixels high. It advanced 80 pixels per notch. GTK reached 3200 pixels of movement and the independent final view showed rows 80 through 99 in both attempts.

| Operation | Reported result | Saved height | First wrong row |
| --- | --- | ---: | --- |
| b84bd7a8-20f6-4902-b6ab-7e430cfc09a3 | end_of_content, zero skipped frames | 4040 | 21 decoded as 20 |
| 21170d58-ce59-4521-8213-648c1dcf212c | done, four skipped frames, one recovery | 4042 | 21 decoded as 20 |

Both outputs repeated and omitted content. Three independent sample heights agreed. The tracker placed two steps at 257 and 263 pixels in the first run and at 259 and 263 in the second. Each pair exceeded two 240-pixel movements by exactly the excess image height. Both the detailed 80-pixel control and the original 53-pixel control produced the expected 1280 × 4000 image with every row in order. A second check classified the interior pixels of all 1,000 barcode cells per image. A cell failed if any red-channel value in the central 44 × 28 logical pixels was on the wrong side of the 125 threshold. The two failures had 214 and 164 mismatched cells respectively. Both Mint controls, the three Aurora images and all 16 completed Fedora GNOME images had zero mismatches.

## Evidence on the draft

[Release run 49858398287](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/49858398287) staged commit `add9e4bf13bf939bb4ac9e459903829c4d44a755`. All 19 draft assets and four paired source assets matched. The hosted and independent audits each reported 171 findings, two existing policy dispositions and zero blocking findings. The source rebuild receipt came from CI. The rebuilt and bundled Proton helper hashes matched.

The seven standard guest rows passed 128 checks in 128 attempts. The separate two-display Mint guest verified a genuine X11 focus transfer, cancellation, keyboard and pointer release, and no item or copy. Escape and right-click released both grabs too. The Mint guest also verified native and portable startup after fresh logins. The single-display guest exercised graphical editing, clipboard paste, memory limits, oversize refusal and the SDK editor.

Fedora 44 used GNOME 50 Wayland guests. Both the RPM and the mounted AppImage completed original and detailed scrolling checks at 100% and 125%, with and without a delayed relay. All 16 images decoded correctly and four pointer takeovers stopped the wheel. Two early AppImage preflight failures remain in the private record. Recording exercised Mutter and the portal. Only the hidden-bar exports count toward clean capture evidence. Physical Aurora passed all three scrolling controls with the mounted AppImage.

Upgrade from 26.1201.7501 passed in Mint, Ubuntu, Kubuntu, Fedora GNOME, Fedora Budgie and Omarchy guests. Removal cleared the 24 tracked executable and desktop entries in each guest while preserving synthetic data and settings. Fresh reinstalls passed.

## Physical checks and memory

The DEB and mounted AppImage on Mint Cinnamon X11, Debian Plasma Wayland and Kubuntu Plasma Wayland each saved moving MP4, WebM, GIF and WebP exports with the bar hidden. Kubuntu also passed both packages on a temporary Plasma X11 login. The machine returned to its original Wayland session. Aurora passed the four mounted formats. Debian started without the DEB installed, so its physical run proves installation and removal only. Mint and Kubuntu upgraded from installed nightlies and returned to those same packages.

The three-minute first-run samples included Settings. All six combined process families exceeded 40 MiB, although the resident itself stayed below 40 MiB. After saving a preference, exiting and relaunching with no visible window, the corresponding configured samples were below 40 MiB. The AppImage totals include the launcher and mount processes. All values are RSS in KiB.

| Physical desktop | First run DEB | First run AppImage | Configured DEB | Configured AppImage |
| --- | ---: | ---: | ---: | ---: |
| Mint | 94172 | 113184 | 8752 | 19444 |
| Debian | 122996 | 107856 | 9340 | 22248 |
| Kubuntu | 123252 | 96672 | 9492 | 19848 |

On all three desktops, fresh AppImage recognition used the Paddle helper on a synthetic fixture and left History empty. On Mint two early observations saw only the runtime probe. A separate tracing attempt prevented the image from mounting. A fresh run with a session-scoped observer recorded both the runtime probe and the Paddle recognition process. MCP inspection succeeded and listed 119 tools. The physical runs verified startup registration and removal. Only the separate Cinnamon guest login supplied direct startup proof for these tests.

In the active Cinnamon guest account, the DEB created a managed desktop entry and startup script with matching IDs. Removing the package cleared startup integration while configuration and History digests stayed unchanged. Inactive-account cleanup on the next login, migration of a legacy entry and re-creation after a manual restart on reinstall were not established by this observation.

## Additional Ubuntu coverage

A separate Ubuntu 26.04 GNOME Wayland guest passed 18 of 18 checks with the mounted AppImage. The file manager profile opened Nautilus’s Scripts submenu and selected the upload action. Operation `0a3e88d4-2159-49e0-9393-fe1d71892a8e` passed. The native package baseline stayed separate. The controller verified the guest evidence and retired the overlay.

These results cover the listed cases only. The complete scrolling matrix, Debian upgrade from the previous stable version, inactive-account cleanup at login and the remaining acceptance checks are still open. Fixes in later builds cannot clear this draft’s Mint failure.
