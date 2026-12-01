# GNOME rename recheck — 2026-12-01

PR #2190 head `4781dc32eadcdac11f33dfb9764ce0aa4a934aa6`, CI run
`46594690648`, artifact `release-native-fedora44`.

- Host: f44, Fedora 44 GNOME Wayland, physical desktop, display wall active.
- Lease: pr2190-accept, session t3-a69d4003-c913de9054904e7a,
  07:38:18–07:40:52 UTC, released verified-clean.
- Package: `putgd-26.1201.7601~dev+gcaf107e8bcf6-1.fc44.x86_64.rpm`.
- SHA-256: `7aac47fd74261bffa894d9ce2b22b71798d3df480bbe927216ee02a96ab658c4`.
- Resident diagnostics gitCommit: `caf107e8bcf6e087947678a433f7fca67974ab38`,
  GitHub's merge commit for the PR head; gitTree:
  `afa76d1fa03a99fc835adda699add1d623f721a6`.
- put.gd GNOME extension 27 and AppIndicator both enabled/active after installing
  the candidate and restarting GDM; isolated put.gd profile, local-only output.

| Check | Result | Observation |
|---|---|---|
| Main window Capture region & edit ▾ | PASS | First row reads “Capture scrolling region & edit” in full, with literal ampersand and no ellipsis or clipping. Assigned Ctrl+Shift+F9 in Settings → Hotkeys and the entire shortcut is rendered in the right column. |
| GNOME tray (AppIndicator) | PASS | Full literal “Capture scrolling region & edit” directly underneath “Capture region & edit” and above “Edit image”; no clipping or ellipsis. |

Both images are tightly cropped wall frames of the actual running candidate, with
red rectangle, arrow (4 px, #D7263D) and build caption added through put.gd's own
editor agent API, saved using editor.saveCopy. Annotation build identity matches
the native resident.

- [Main edit dropdown](main-menu.png)
- [GNOME tray](tray-menu.png)

No capture, upload or product-code change was performed in this rename-only check.
Restored nightly `26.1126.7275~nightly-1.fc44.x86_64` (gitCommit
`2763822436b89f53c47de6d303f8968e33c98e51`; gitTree
`1ceab554f2694c8eed2a4184fd73c9baf6550f98`) and restarted GDM. Extension 25
and AppIndicator both enabled/ACTIVE; empty unlocked desktop visible on wall.
Only put.gd changed in the reviewed DNF transactions. Lock released after cleanup
check; coordinator notified immediately.
