# Early upload progress on the Folded P

[Code PR #2561](https://github.com/patrick-hudson/put.gd-desktop/pull/2561) compares base `171d87eb37f2f21eb492653305229cb25dcd8535` and candidate `9a81cd0804d6355a32e77f590e084cbbc59e6cf3`.

![Live panel comparisons and opaque pixel counts](progress.png)

## Native Plasma

A C++20 driver used production NativeTray, IconArt and Theme to display synthetic upload states on Debian 13 Plasma 6.3.6 Wayland with distro Qt 6.8.2. Each driver was built on Mint 22.3 using Qt 6.4.2. SHA-256 was `781ee574a98ea1037bcffc7b6effb2d3e2b714df9d25babf5999a1f8551a412f` before and `db73e27e54994728814b6f8b003908d714b37d9746d71b05420afa1f669b0c68` after.

The native watcher and the repository tray probe verified the item's process. For each captured state, the advertised frame sequence was 24, 48, 72, 22 and 16 px. Each frame's network ARGB hash matched its direct render. Separately, the physical panel was read over the shared loopback display, matching its 22 px slot on the host. Only icon crops were exported. The images above enlarge them with nearest-neighbor sampling.

The unmodified tray_progress.py check_tooltip function consumed the probe's live IconPixmap counts with a synthetic uploading row. At 10% it returned storageActive false before and true after for the normal, recording and paused icons. The same held at 20%. At 30% and 50% both versions passed. This tests the all(filled) condition, not a provider transfer or a full VM replay.

## Rendering sweep

On Debian, the first opaque green pixel in the 16 px compact P used to appear at 29%. Both panel palettes now show an opaque green pixel in every advertised size at 10%. For each size and badge state the 91 renders from 10% through 100% were distinct, with no decrease in fully opaque upload pixels. The 0% and 100% renders matched the baseline. All 2,020 turkey and tree renders without recording badges were byte-identical to the baseline across both palettes, five sizes and 101 levels. During recording or pause the normal compact P replaces the seasonal drawing.

Scope is limited to the P. At 10%, the previous and current turkey at 16 px and tree at 16, 22 and 24 px lack an opaque upload pixel. This separate seasonal limitation remains.
