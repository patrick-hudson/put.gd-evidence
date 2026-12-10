# Live Imgur Tier 1 cell and the daily Imgur canary, first proof

These are the acceptance runs for the two Imgur checks added in put.gd-desktop #2497 (docs in
#2498, `docs/testing/imgur-canary.md`). Each check uploads anonymously through imgur.com's own
upload page in a real browser and deletes every image it uploads. Only redacted text receipts
are kept here. The History frames, which showed the links while the images still existed, stay
out of this record.

## Live Imgur cell (`outcomes_live.imgur_region_upload`)

- **Build:** published `v26.1209.8531-nightly` (commit `654fd75de8a79e66a82f0c7a5497f7b44d488adc`,
  clean).
- **Driver:** branch commit `9d8d99b8e1bdb45338e8d2a53eabd155861c16f7`. The commits after it changed
  only the canary and the worker-only `--flow` option.
- **How it ran:** the Tier 1 worker (`nightly_desktops.py --worker … --flow imgur_region_upload`), in
  fresh nightly guests.
- **Time:** 2026-12-10, 01:08–01:14 UTC (2026-12-09, 19:08–19:14 US Central).

| Row | Browser | Result |
| --- | --- | --- |
| m74, Mint Cinnamon X11 (DEB) | `imgur_browser=firefox/native` (Mint's own Firefox) | green on attempt 1 |
| k72, Kubuntu KDE Wayland (DEB) | `imgur_browser=firefox/snap` (Snap Firefox) | green on attempt 1 |

What each row checked, in order:

1. Check browser found Imgur's file input, and no person check was showing.
2. A real region capture was uploaded and its link copied automatically.
3. The builder fetched the link: `imgur_link_status=200`, `imgur_link_type=image/png`, and its
   pixels equal the saved capture (`imgur_pixel_match_count=1`).
4. History deleted the image (`deletion_count=1`), and the link then answered as removed
   (`imgur_link_gone_count=1`).
5. The guests were retired and the leases released.

Files: `m74-mint/` and `k72-kubuntu/` (`result.json`, `identity.json`, and the attempt's audited `receipt.json`).

## Daily canary (`tools/lab/imgur_canary.py`) on d69

d69 runs Debian 13 with Firefox ESR from the distribution. Each canary run unpacks only
`putgd-imgur-worker` from the newest published nightly's Debian 13 package and runs its Test
upload and link.

| Run (UTC) | Release | Mode | Result |
| --- | --- | --- | --- |
| 00:58:44 | v26.1209.8531 | `--force-failure page-changed --no-report` | `page_changed` (`imgur_layout_changed`), nothing uploaded |
| 00:59:33 | v26.1209.8531 | `--no-report` | passed: link 200, PNG of the test size, image and album deleted, link missing after |
| 01:14:34 | v26.1209.8533 | `--force-failure page-changed` | `page_changed`; opened issue #2496 |
| 01:15:56 | v26.1209.8533 | normal | passed; commented on #2496 and closed it |

Files: `d69-canary/run-*.json`. They record no link and no delete key. The timer
`putgd-imgur-canary.timer` was installed on d69 at 01:35 UTC from `~/nd` at `1458d970e`, and runs
daily at 15:20 UTC.
