# PR #2256 physical-desktop proof — exact CI artifact

**Result: not unconditional acceptance.** The native responsive Settings changes are visible on all three desktops, and all 72 requested before/after page/size frames are present. k72 is clean on the requested layout observations. The candidate has an inconsistent minimum-width History layout on m74; both builds also show desktop-generated notices on m74/f44 that obscure part of window chrome in some frames. They are not a new responsive-layout defect but the affected frames fail the brief's strict unobstructed-frame test.

## Identity

* Before: published nightly `26.1201.7650-nightly`, commit `ec0d36da6267925189dac6f2748123a01cff9e6f`, AppImage SHA-256 `b5598ca9ee2ee8f822e06aa33220ba2204f8d99eb3a08d42cd3f761a938e32f4`.
* After: CI run 46780803527, PR head `483ad1923bc3f454993f3bef0c2c616811e287ae`; the actual artifact's version is `26.1202.7731-dev+g3c83a0cc4249`, compiled Git commit `3c83a0cc42494cbec4202884e7b6ac688d573038`, tree `c900fdad1451daf98ee57b7ae00bfc602ca5109f`, AppImage SHA-256 `e6ddeb30e1d3b21e06cabd6ff2bcd1edb2f5881be3b6d22a69746e598f5b8d23`. GitHub confirmed this is the CI merge commit, with the exact PR head as its second parent. The running resident on **each** desktop reported the same identities through the AppImage's mounted `putgd-cli diagnostics`.
* Actual desktop versions: k72 Kubuntu 26.04.1, Plasma/KWin 6.6.6 Wayland; m74 Mint 22.3, Cinnamon 6.6.9 X11; f44 Fedora 44, GNOME Shell 50.6 Wayland, AppIndicator enabled and tray registered.

## Result tables

P = requested responsive content shown, no improper layout overlap/cutoff in captured viewport. F-notice = layout content is correct but a pre-existing put.gd desktop notification overlaps chrome, so strict unobstructed-frame proof fails. F-layout = candidate visual layout anomaly. Normal content below the bottom of a vertically scrollable viewport is not horizontal clipping.

| k72 (max 1920×1026) | 1060×680 | 1440×880 | Maximized |
|---|---|---|---|
| Hotkeys | single ungrouped → grouped 1 column P | single → grouped 2 columns P | single → grouped 2 columns P |
| General | single → single P | single narrow → wider single P | single → two columns P |
| Destinations | compact → compact P | 760 → 880 px form P | 760 → 880 px form P |
| History | list/detail → list/detail P | list/detail → list/detail P | narrow → wider inspector P |

| m74 (max 1920×1040) | 1060×680 | 1440×880 | Maximized |
|---|---|---|---|
| Hotkeys | single → grouped 1 column P | single → grouped 2 columns F-notice | single → grouped 2 columns F-notice |
| General | single → single P | single narrow → wider single F-notice | single → two columns F-notice |
| Destinations | compact → compact P | 760 → 880 px form P | 760 → 880 px form P |
| History | normal → inconsistent inspector/list F-layout | list/detail → list/detail P | narrow → wider inspector F-notice |

| f44 (max 1920×1048) | 1060×680 | 1440×880 | Maximized |
|---|---|---|---|
| Hotkeys | single → grouped 1 column F-notice | single → grouped 2 columns F-notice | single → grouped 2 columns F-notice |
| General | single → single F-notice | single narrow → wider single F-notice | single → two columns F-notice |
| Destinations | compact → compact F-notice | 760 → 880 px form F-notice | 760 → 880 px form F-notice |
| History | list/detail → list/detail F-notice | list/detail → list/detail F-notice | narrow → wider inspector F-notice |

The after inspect JSON on all three hosts agrees: Hotkeys at minimum/default/max = 1/2/2 columns with contentWidth 640/1148/1152; General = 1/1/2 columns with contentWidth 768/880/1552. The long Hotkeys caption is a single line at wide widths; the minimum viewport remains naturally scrollable. Destinations and History also have the requested inspect responses (their hidden Settings page has no layout column/width values). History list/detail is driven and populated with local actions.

## Findings

* **Minimum History, m74:** Compare `m74/m74-before-history-min.png` to `m74/m74-after-history-min.png`. On repeat the candidate leaves about 134 px of unused white strip at right; the list becomes unnecessarily narrow and filenames/status elide. The first candidate run `m74/m74-after-history-min-first.png` looked normal at the exact same size. Keep both; do not claim the cell passed based on the first run alone.
* **Cinnamon notification:** both versions show an existing “No output is enabled” action-failed notification at upper right in Hotkeys and General default/max and History max (including after multiple recaptures). This is not a new layout defect; it obstructs some window chrome. The successful operations were strictly local. See `m74/m74-after-hotkeys-max.png`.
* **GNOME environment:** both AppImages carry extension v27, while the installed system extension is v25. The persistent own Desktop setup notification obscures part of the top chrome. See `f44/f44-after-destinations-max.png` (some destination-header controls covered). No package changes permitted. Region capture is refused as `helper_outdated`; initial local clipboard fixture attempts failed without source data; one native capture attempt reported a second put.gd instance connected. Successful retry on each build produced three genuine native desktop PNGs, all local-only: full synthetic magenta cover except the known own extension notification (verified in memory before and after each capture). The failed operations appear as additional History rows; no upload was requested or performed. Thus History comparisons are available and no real desktop/user payload escaped. An attempt to dismiss the notification inadvertently launched the system app; identified owner-time scope/PIDs 416758 and 416773, stopped them explicitly without package changes. Cleanup subsequently passed.
* Development-build General update controls differ legitimately from the published nightly; this is not caused by responsive layout.

## Evidence and cleanup

* `/home/patrick/work/resp/desktop/{k72,m74,f44}/` — 24 PNGs per host, exact geometry JSON, 12 after settings-inspect JSONs per host, before/after diagnostics and 3 local-only operation receipts per build, page comparison sheets, and lease-release receipt. Failed and alternate frames retained where relevant; builder-side failures retained under their respective `~/work/resp-proof/` run directories.
* k72/m74 History seeded by three synthetic clipboard image captures per build (all completed local_only; remote destination is credential-free synthetic S3, no provider used). f44 uses three native desktop captures per build.
* All three locks released **clean**, UTC 2026-12-02, well before 12:15: k72 01:05:28, m74 01:09:08, f44 01:25:17. Final `desktop_lock.py status k72 f44 m74 --check` reports every desktop free, original packages unchanged, no new desktop processes. Every process started for the proof stopped. The f44 pre-existing data directory and m74 pre-existing non-desktop SSH processes were preserved.
* Pinned BatchMode SSH; no package installs, upload, repository edit, commit, push, GitHub comment or credential access. No evidence published externally.
