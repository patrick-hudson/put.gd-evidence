# Stable v26.1201.7501 acceptance

The stable `v26.1201.7501` promotes the nightly `v26.1130.7495-nightly` (`85d02d936`) exactly as it shipped. It adds only the `CHANGELOG.md` section (#2195). The tag is on `main`'s merge commit `72543132d6139b621d315c7194543ddbee70344c`. Release run [46574019674](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46574019674) built it and staged the draft.

## Result: passed

Everything below was tested on the exact draft bytes. Every row's asset checksums match the draft's `SHA256SUMS`.

| Check | Result |
| --- | --- |
| Exact-asset, source and CVE audit (in the release run, artifact `exact-asset-audit-v26.1201.7501`) | Passed. Stable policy, 0 flagged. Grype database v6.1.10, built 2026-11-30 |
| Tier 1 desktop check, `nightly_desktops.py v26.1201.7501 --stable-draft` (run `0d37ab5e`) | Six rows 18/18 green: Cinnamon (m74), Omarchy Hyprland (m74), Ubuntu GNOME (d69), Budgie Fedora 45 (d69), Kubuntu KDE (k72) and Aurora (aurora-amd) |
| Fedora GNOME (f44), rerun `--desktops f44` (run `ae52ecb2`) | 18/18 green |

**Fedora GNOME's first run** reported `not_run` and never tested the package. dnf resolved and downloaded the transaction, including the stable RPM. It then could not take the rpm transaction lock: another rpm transaction in the guest had started 8 seconds earlier. The guest was retired cleanly, and the rerun used the same draft bytes. That time dnf completed and all 18 cells passed.

The total is 7 desktops and 126 cells, covering the native DEB and RPM packages and the AppImage on Omarchy.

**Rehearsed before the merge, on d69, against `v26.1130.7495-nightly`'s packages:**
- `sbom.py` `tools`, `database` and `generate`, then the stable `scan`: 164 findings, 0 flagged.
- `audit_assets.py`: passed.

**Findings left on the stable scan, none blocking:**
- GStreamer CVE-2025-3887 is reported, with no fix available.
- ICU CVE-2025-5222 is accepted until 2027-01-21.
- None of the FFmpeg, HarfBuzz or SQLite findings flagged on #2047 remain.

**Files in this record:**
- the receipt `v26.1201.7501-acceptance.json`;
- both Tier 1 tables;
- the audit's vulnerability summary.
