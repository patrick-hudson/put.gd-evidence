# Tier 1 Proton cleanup finishes an unknown share link, then revokes it (#2493)

Live check of put.gd-desktop PR #2494 (merged into nightly as a35d7b78) for issue #2493.

**What was tested.** When a Tier 1 Proton publish ends with an unconfirmed share link, History disables
Revoke link… and offers Finish share link. Before #2494 the cell's cleanup could only press Revoke, so it
kept the guest and stopped the rest of the desktop's row (8515, Kubuntu). After #2494, cleanup presses
Finish share link, then revokes the link that results.

**Setup.** Builder k72 (Kubuntu 26.04 Plasma Wayland), the nightly Kubuntu golden
(sha256 49fcacff969b…), the published v26.1209.8531-nightly Ubuntu 26.04 deb (sha256 c7cae7677752…,
matching the release SHA256SUMS), resident build 654fd75de, surface driver a35d7b78. The nightly worker's own
steps ran for the Kubuntu row with only the Live Proton cell (`outcomes_live.proton_region_upload`), on
2026-12-09 23:41Z–23:51Z. A lab hook forced the incident state right after the upload: it quit the
private resident, added a running create share row (the #1496 recipe) and restarted it. Recovery gave
`shareStatus=unknown, linkFinishable=true, linkAvailable=false`.

**Result (both attempts the same).**
- The cell is red, as intended: auto-copy timed out because the hook removed the link.
- Cleanup pressed Finish share link (`finish_share_link_count=1`); the link settled `shared`.
- Cleanup then revoked it (`revocation_count=1`), and History shows "Link revoked".
- Cleanup succeeded, so the controller ran attempt 2 on the same guest. The row continued; it no longer stops.
- Retirement completed, no guest was retained, the desktop lock was released with nothing left over, and
  the Proton account check passed after each attempt.

Frames: `02-…` is History before cleanup (Finish share link offered, Revoke link… disabled); `05-…` is after
cleanup (Link revoked). The frame between them shows part of the share link and is not published.
