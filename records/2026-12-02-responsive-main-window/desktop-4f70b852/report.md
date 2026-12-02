# PR #2256 — fixed-head physical History retake

**PASS: the reported History splitter regression is fixed on all three real desktops.** All 14 final requested frames are unobstructed. The original m74 minimum-width defect did not recur.

## Exact build

Downloaded the `release-appimage` artifact from [CI run 46789758650](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46789758650) (successful pull-request build). All three remote AppImage SHA-256 receipts agree with the downloaded asset: `b41fcc2be8592c2e46890596ce03633300fc4b2928437b96bd7a318732c3f6c5`.

The resident's mounted `putgd-cli diagnostics` on each host reported version `26.1202.7734-dev+g7e27c4bbee7e`, commit `7e27c4bbee7ecfc78e5442162b188963318ac32d`, tree `5d8a6ebc492270ed6443f69c48e3e0c0edda60a9`, clean source. GitHub's merge-commit record confirms the parents are `1dbab30378ede6f20a4c883b2a3e94877c459787` and the required PR head `4f70b852d3d8b13dd413a2987cd4c300d239f1ed`. Before images are reused from the original proof under `../desktop/`, not recaptured.

## Results

All dimensions are actual window bounds before the 8 px edge inset used to crop the RFB frame. P = selected list item and split details visible, proper pane alignment and no obstructing desktop notice.

| Native host/session | Maximized | Default 1440×880 | Min 1060×680 from max | Min roundtrip 1 | Min roundtrip 2 | Min roundtrip 3 |
|---|---|---|---|---|---|---|
| k72, Kubuntu 26.04 Plasma Wayland | P (1920×1026) | P | P | P | — | — |
| m74, Mint 22.3 Cinnamon X11 | P (1920×1040) | P | P | P | P | P |
| f44, Fedora 44 GNOME Wayland (AppIndicator active and tray host registered) | P (1920×1048) | P | P | P | — | — |

The same item remained selected on each host. Every final frame has its own geometry JSON and successful `ui.history {"action":"inspect"}` JSON: `layout=split`, `inspectorVisible=true`, `detailsWanted=true`, `selectedRows=1`, `gridMode=false`. Minimum details naturally scroll vertically; no horizontal strip or overlap. The earlier k72/m74 synthetic clipboard recipes created three local-only items each, with operation receipts. f44 reused the previous proof's three verified local-only synthetic magenta screenshots in a separate private copied fixture; its fourth visible row is the previous proof's failed capture, not a new failure. The old notice visible *inside those image thumbnails* is part of the fixture image, not an overlapping desktop notification.

### m74 regression measurement

At y=600 in each 1044×664 inset PNG, the old defective frame has 135 px of white strip after the details background; the first correct old frame and every fixed-head minimum frame have only the normal 4 px edge. These measurements are recorded in `m74/strip-measurements.json`.

| m74 sequence | Right-edge white pixels | Result |
|---|---:|---|
| initial max → min | 4 | PASS |
| roundtrip 1 max → min | 4 | PASS |
| roundtrip 2 max → min | 4 | PASS |
| roundtrip 3 max → min | 4 | PASS |

The inspector sits at the right edge and retains the same approximately 368 px visible background span in each inset frame; the list regains the missing width. The defect was not reproduced in additional retakes either.

## Clean frames and cleanup

The first attempt at closing the GNOME extension notice with a short RFB click inadvertently activated the installed system instance; it was immediately stopped by exact newly observed PIDs 428534 and 428550, and the invalid geometry attempt was discarded from final evidence. A subsequent real held click via the existing host-input helper successfully closed the notice without launching another instance. On Cinnamon, short RFB and X11 clicks did not dismiss the persistent notice; a held X11 click on its close button did. No notice obscures any final frame. Temporary desktop notification banner settings were restored to their original true states (receipts in the host folders). No package changes. Failed/alternate frame attempts are retained separately; the final files are the top-level `<host>-after-history-<size>.png` and matching JSONs.

All exact PIDs started by the drivers were stopped. Cleanup receipts (UTC 2026-12-02):

| Host | Release(s) | Final cleanup |
|---|---|---|
| k72 | 02:04:22, 02:10:18 | clean |
| m74 | 02:04:40, 02:08:56 | clean |
| f44 | 02:07:48, 02:10:13 | clean |

Host receipt JSONs and release output are next to the frames. Final `desktop_lock.py status k72 m74 f44 --check` reports all free, pre-existing packages unchanged, and no new desktop processes; the pre-existing m74 SSH PIDs and f44 data directory were preserved. All leases released well before 12:15 UTC. Both resolved socket paths were preflighted (52 and 44 UTF-8 bytes). Pinned BatchMode SSH; no installs, uploads, credential access, repository edit, commit, push, GitHub comment or external evidence publication. Private evidence retained under `~/work/resp/desktop2/`.
