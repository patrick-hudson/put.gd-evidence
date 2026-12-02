# Share as one page (#2217): Tier 1 tray_menu and history_delete on Kubuntu KDE

The merge gate for #2217 (Share as one page, #2179) asks for the Tier 1 recipes it could affect to
run against its CI package before the branch merges into nightly. Both ran green on their first
attempt.

| Recipe | Interactions | Result |
| --- | --- | --- |
| `outcomes.tray_menu` | `tray.context-menu`, `tray.menu-capture-region` | passed, attempt 1 |
| `outcomes.history_delete` | `history.delete-remote`, `confirm.history-delete` | passed, attempt 1 |

No other Tier 1 recipe was affected. The map-only PR #2263 lists what each recipe asserts and why
#2217 changes none of it.

## What was tested

- **Head under test:** `49faf54f7c2e86c92c71fe446d48e51f9e10704c` (`feat/2179-share-page`, PR #2217).
- **Merge commit built by CI:** `17528fa3c086db8832bf2cd1cd8a2d3f19118b65`. This is the pull-request
  merge into nightly. CI run 46868796159 was green.
- **Package:** `putgd_26.1202.7880~dev+g17528fa3c086_amd64.deb`, the `release-native-ubuntu26.04`
  artifact of that run. Its sha256 is
  `bab4b0bfc6287c36dd1c3450045c21656d6da587696a1b16281f3d4384714048`. Both receipts' `observed_build`
  is this clean commit, and the History status bar shows `26.1202.7880-dev+g17528fa3c086`.
- **Driver:** the Tier 1 surface driver at `49faf54`. The steps are the nightly worker's own: `lab.py
  launch`, the update hold, `lab.py install --deb`, `prepare`, `surface_driver.run --recipes
  outcomes.<flow>`, and `retire`. Only these two flows ran.
- **Desktop:** k72's nightly row, Kubuntu KDE (`kubuntu-kde-wayland`, profile `kde-wayland`). It ran
  in a disposable guest from golden `nightly-kde-49fcacff969b` (sha256 `49fcacff…`), guest run
  `cb36ee1f-777c-43d3-95d1-c1a5bfe237c3`.
- **Destination:** the synthetic loopback S3. Nothing was published off the guest.

## Lease and host

- The k72 desktop lease was taken at 11:35:06Z and released at 11:41:56Z with `--verified-clean`,
  well before the nightly's 12:15Z lease window. The guest was retired, and its overlay cleanup
  outcome is `passed` (`raw/completion.json`, `raw/retirement.json`).
- k72's own installed package (`putgd 26.1126.7275~nightly`) was never touched, so there was nothing
  to restore (`raw/lock-release.json`).

## Files

- `raw/<flow>-1/receipt.json` and `terminal.json`: the audited receipt and its terminal proof.
- `raw/<flow>-1/coverage.json`: the coverage rows.
- `raw/<flow>-1/frames/`: the desktop frames.
  - `history_delete`: the owned row, the exact deletion confirmation reading `Delete 1 file`, and
    the deleted object no longer resolving.
  - `tray_menu`: the agreed tray menu layout, read in order.
- `raw/summary.json`: both cells with their verdicts.
- `raw/install.log`, `raw/launch.log`, `raw/identity.json`: guest identity and installation.
- `raw/attachments.tgz`: the worker's own archive of the run.
