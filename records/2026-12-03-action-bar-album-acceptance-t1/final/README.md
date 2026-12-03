# PR #2300 — final desktop recheck (T1), a20bd21fa

2026-12-03 UTC. **10/10 assigned cells PASS.** The final head supersedes the build named in the initial final-recheck brief; the extra F3b caption-drop check is included.

- Commit: `a20bd21facfa8eb8a967d381c23d33c603f1876c`
- Tree: `587db93c1ec4e13738b89c59c9a2e7192d2720e2` (from `git rev-parse a20bd21fa^{tree}`, identical to installed `build.gitTree` on [KDE](kde-build.json), [GNOME](gnome-build.json), [Budgie](budgie-build.json)).
- [Candidate CI 47038866674](https://github.com/patrick-hudson/put.gd/actions/runs/47038866674): foreground watch completed red; sanitizer job (clang ASan/UBSan) failed, all native package jobs, Linux 24.04/26.04, contracts and CI summary passed. The lead was notified; no substitution. [Exact package SHA-256s](package-sha256.txt).
- KDE physical k72, Plasma Wayland, Ubuntu 26.04 DEB; GNOME physical f44, Fedora 44 Wayland, RPM, [AppIndicator ACTIVE](gnome-tray-host.txt); freshly cloned Fedora 45 Budgie Wayland KVM guest on d69, native Fedora 45 RPM. Real rendered desktops and native picker actions; CLI corroborates, does not replace visual evidence.

| Row | KDE | GNOME | Budgie |
|---|---|---|---|
| F1 — 21 ordered rows, seven groups, live label and reset | PASS [idle](kde-f1-idle-clean.png) · [live](kde-f1-live.png) · [reset](kde-f1-reset.png) | PASS [idle](gnome-f1-idle.png) · [live](gnome-f1-live.png) · [reset](gnome-f1-reset.png) | PASS [idle](budgie-f1-idle.png) · [live](budgie-f1-live.png) · [reset](budgie-f1-reset.png) |
| F2 — tray picker, 3 images, composer in front without another click | PASS [selection](kde-f2-selected.png) · [result](kde-f2-after2.png) | PASS [selection](gnome-f2-selected.png) · [result](gnome-f2-after.png) | PASS [selection](budgie-f2-selected.png) · [result](budgie-f2-after.png) |
| F3 — item-list drop from file manager adds copy, source remains | PASS [result](kde-f3-after.png) | — | — |
| F3b — caption drop adds image, no pasted path | PASS [result](kde-f3b-after.png) | — | — |
| F4 — share, redesigned viewer, edit as new | PASS [share](kde-f4-shared.png) · [viewer](kde-f4-browser-all.png) · [edit](kde-f4-edit.png) | — | — |
| F5 — Upload files… two chosen files and links copied | PASS [selection](kde-f5-picker.png) · [result](kde-f5-result.png) | — | — |

### Observations

- F1: all three rendered menus have 21 rows in the [agreed TRAY_LAYOUT order](tray-layout.txt), separated into seven groups (six separator lines). Actual KDE [tray hierarchy](kde-f1-idle.json) and [live state](kde-f1-live.jsonl). The exact label is "Continue album (3)" in the live state, "Make an album" after discard. On GNOME, first restart after operator clicked the former location of the moved Discard button retained the draft; reopened correctly, discarded at actual location, and reset verified. AppIndicator re-enabled after each startup; it was loaded during all menu checks.
- F2: real menu action opened a multi-select images picker on each desktop; three synthetic PNGs selected; after Open, composer visibly in front without another click. GNOME initially has a scrollable list due to the no-destination warning; the 3-item total and [CLI rows](gnome-f2-cli.jsonl) prove all three, and [reopening](gnome-restart-reopen.png) displays all three. [KDE CLI](kde-f2-cli.jsonl), [Budgie CLI](budgie-f2-cli.jsonl).
- F3: dropped fourth PNG from Dolphin onto the item-list row (not header); fourth independent copy ID and unchanged source SHA-256 ([before](kde-f3-source-before.txt), [after](kde-f3-cli.txt)). F3b: fifth PNG dropped on first row caption; five rows, all captions empty, source still in Dolphin ([CLI and SHA-256](kde-f3b-cli.txt)).
- F4: shared all five to isolated S3 destination; History row uploaded and draft cleared ([CLI](kde-f4-share-cli.jsonl)). Open launched Firefox (temporarily made the default, original association and zoom restored). Redesigned viewer displayed each of five synthetic images; [100% frame](kde-f4-browser.png), [50% all five](kde-f4-browser-all.png). Edit as new album reopened the five-item draft, with `editKind=editAsNew` ([CLI](kde-f4-edit-cli.jsonl)).
- F5: two new History rows, both uploaded, same operation ID, native notice says "2 files uploaded. 2 links copied to clipboard one at a time. The clipboard holds the last one." [CLI](kde-f5-cli.txt) confirms two new uploaded records and an HTTPS last link in clipboard.
- Test data was synthetic; the test S3 prefix was emptied and credential reference removed ([receipt](s3-cleanup.txt)).

### Fresh annotated PR pictures (final a20bd21fa, KDE Wayland)

All three real frames annotated with put.gd's own editor, #D7263D, width 4, using the exact candidate package.

- [Bar at 1,440 px — a20bd21fa](after-bar.png)
- [Album badge and tooltip — a20bd21fa](album-badge.png)
- [Album composer — a20bd21fa](composer.png)

### Lab cleanup

- k72: restored `26.1202.7925~nightly`; released 05:21:14 UTC.
- f44: restored `26.1202.7925~nightly-1.fc44` and confirmed AppIndicator active; released 05:23:43 UTC.
- d69: [fresh guest launch](budgie-launch.json), [live wall tile](budgie-wall.json), visually [unlocked desktop](budgie-desktop.png), [run identity](budgie-state.json), 14 evidence member checksums verified on host. Guest quit, stopped, then retired via guarded [dry-run](budgie-cleanup-dry-run.json) and [retirement receipt](budgie-retirement.json); immutable golden retained. Owned tunnel and tile removed. d69 released 05:27:26 UTC.
- No product source changes, no GitHub comments.
