# Stable draft v26.1216.8695, 2026-12-16

**Pending.** The draft is not approved for publication or signing. [Issue #2621](https://github.com/patrick-hudson/put.gd-desktop/issues/2621) tracks acceptance. [The machine-readable record](acceptance.json) binds each result to the installer digest and distinguishes guest from physical measurements.

## What was tested

[Release run 49744516360](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/49744516360) staged commit `4b52f63cfe292fddf61b2432b153063eed6de9e9`, tree `9f5fc24bd91242cb3b66be17177f45bcca06fccf`, commit count 8695. The release tag, main, detached full-history checkout and package receipts agreed. The stable notes use the curated changes from #2623. Only the changelog changed between the tested nightly source and the promoted tree.

The installer release contained 19 assets. The SHA256SUMS digest was `0af76179f84ded8568cea354398fd40005983b536df7eb7c0329f2e406c190bb` and all 18 entries matched. The paired source release contained four assets. The producer and collector agree on this layout despite older documentation listing 15 or 17 files.

Both the hosted audit and a separate Debian audit reported 171 findings, two accepted under existing policy and zero blocking. The Debian rerun used the hosted exact-source rebuild receipt. Its first extraction under a restrictive umask failed a permissions check. A fresh extraction with normal modes inside the private directory passed. The source receipt covered 18 programs and matched the bundled Proton helper. All seven package SBOMs were checked. The ten High FFmpeg findings listed no fixed version. The affected filters were absent from the shipped library. The existing ICU and SQLite decisions cover absent tools and code paths only. No exception was added or extended.

## Desktop results

The seven standard guest rows passed 128 of 128 checks in 129 attempts. A Fedora 45 Budgie S3 check got no unsigned HTTP response on its first attempt. The retry got the expected signed success and unsigned rejection. Both receipts checked origin cleanup. The automated rows include resident memory and live-service checks. Their scope ends at the recorded cells.

Two additional AppImage guests initially stopped before any check ran because the package indexes were stale. After refreshing those indexes, Mint passed 19 checks in 20 attempts. Update Manager covered History on the first delete attempt and the retry passed. Ubuntu GNOME passed 17 of 18 checks. Both file manager attempts looked for a top-level Nautilus entry, as used by the DEB. The AppImage installs a script under Scripts. On a new guest the single failed check passed on the first attempt after selecting Scripts in the private test profile. The driver, package, expected result and all other profile fields were unchanged.

The previous stable packages upgraded to the draft on Mint, Kubuntu, Fedora 44 GNOME, Fedora 45 Budgie and Omarchy guests. A saved preference and the History database survived. Removal cleared the 24 checked executable and desktop paths while preserving user data. Fresh profile reinstalls passed. Budgie's 66 protected desktop packages and compositor process stayed unchanged. Debian's physical upgrade and removal also restored its original package source file. The package remained uninstalled with a newer configuration-only database entry.

On one Mint display, all nine capture, clipboard and cancellation scenarios passed with a separate synthetic fixture. The graphical editor passed the pixel, command rejection and independent paste checks. All five editor memory cases passed, including 24 MP, 100 edits and five open/cancel cycles. A 6000 by 4001 image was rejected. The MCP test passed 13 checks after the private adapter forwarded the request ID and used the installed SDK's field names. The initial adapter errors are retained.

On two Mint displays, nine of ten cases passed. Alt+Tab did not settle the selection on either attempt. The X11 selector grabs the keyboard. A further comparison in the same guest on the previous stable and the draft showed the same timeout on both. The X11 active window and capture process stayed unchanged across Alt+Tab. Neither run establishes cancellation on actual focus loss. A separate single-display driver first lacked its fixture and then failed its pixel comparison on this layout. The subsequent single-display pass does not erase either result.

## Physical results

On physical Kubuntu Plasma X11, the Ubuntu 26.04 DEB exported all four formats with x11 capture and motion. The first three MP4 video engine samples rose from 100868904 to 210646945 to 330345893 ns. The first analysis incorrectly expected every frame sample, including idle intervals, to be positive. The retained sequence shows the increase during MP4. The temporary SDDM session switch was reversed, and the original nightly package and Wayland session were restored.

On Mint Cinnamon X11, Kubuntu Plasma Wayland and Debian Plasma Wayland, both native and AppImage monitor recording exported MP4, WebM, GIF and WebP with motion under a synthetic cover and the control bar hidden. Plasma registered temporary screenshot and screencast permissions and removed them on exit. The captured AppImage GStreamer paths were on the image mount. Two Kubuntu SSH wrappers exited 143. Host artifacts survived both, and an independent completion marker confirmed the second driver's success. Its last WebP used the portal picker.

On physical Aurora 45, the AppImage exported all four formats for the full monitor and a 1600 by 900 region with the bar hidden. AMD video engine counters advanced. The first fixture was unavailable. With the default control bar the full monitor cover check rejected the bottom edge on this draft and the previous stable MP4 control. Those attempts do not count as successful recordings.

After 180 seconds, the six Mint, Kubuntu and Debian residents were below 40 MiB RSS and PSS. The full AppImage families, including launcher, mount and the visible first-run UI, exceeded the strict target on all three. Full-family RSS was 109.1, 98.9 and 106.6 MiB respectively. The existing AppImage overhead exception is recorded separately from measured results.

AppImage startup registration was enabled and disabled on each of those three desktops. A real login remains unverified. MCP inspection exposed 119 tools. A clean first recognition on Kubuntu and Debian used the Paddle helper and matched synthetic text without changing the preference. A pre-probe status naming Tesseract did not describe that operation. The first Kubuntu probe was refused during initialization before a recognition operation started.

### Scrolling capture on physical Aurora

[Issue #2626](https://github.com/patrick-hudson/put.gd-desktop/issues/2626) tracks a false end of content. In a full-screen GTK 4 fixture, each of 100 numbered rows was 40 pixels high. The draft scrolled the 1280 by 800 viewport by 80 pixels per wheel event. All three attempts reported reaching the end but saved only rows 0 through 29. The last fixture offset was 720 pixels, far short of 3200. The previous stable returned 22 rows. At 53 pixels per event the draft reached the real bottom and all 100 decoded rows were present in order. This control does not close the failure.

## Holds

The designated physical Fedora machine runs Fedora 45 with GNOME 51.2. The packaged extension supports GNOME Shell 50 only. No suitable physical Fedora 44 system or safe boot target was available. No physical machine was rebooted, downgraded or repartitioned. Fedora 44 guest results and the separate Fedora 45 observations cannot satisfy physical GNOME 50 RPM or AppImage requirements.

The remaining checks include the wider display and scrolling matrix, recording with fallback, audio and recovery, X11 GNOME coverage, editor and OCR stress on each desktop, portable integration and real autostart login. The live checks do not establish every service migration or recovery path. The JSON lists the open gates. No prior waiver was carried forward. The receipt remains pending and the draft stays unpublished.
