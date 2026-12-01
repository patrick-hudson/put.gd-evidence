# Correction to README.md

`README.md`'s "Findings left on the stable scan, none blocking" list names only GStreamer CVE-2025-3887 (reported) and ICU CVE-2025-5222 (accepted until 2027-01-21). It leaves one out:

- **SQLite CVE-2026-119586, High, reported** (bundled SQLite 3.54.1 in the AppImage, no fix version). It doesn't block. Its acceptance in the stable policy came with #2177, which isn't part of `v26.1201.7501`.

The complete list is in this record's [`exact-asset-audit-vulnerability-summary.md`](exact-asset-audit-vulnerability-summary.md): four High findings across three CVEs (GStreamer in two components, SQLite and ICU), 0 flagged. Everything else in `README.md` stands.
