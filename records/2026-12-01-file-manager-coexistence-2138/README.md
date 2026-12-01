# File manager menus: AppImage and package side by side (#2138, PR #2181)

Desktop proof, 2026-12-01 UTC, on one desktop of each file manager kind: a
running put.gd resident from the AppImage, with a DEB or RPM installed,
upgraded, removed and downgraded underneath it, and the right-click menu on a
file read each time. Nothing was restarted between steps except where a row
says so.

## Result

All five rows pass on all three hosts with the current candidate. Three things
need a reader's eye and are listed under "Findings".

| Row | m74 Nemo (Mint Cinnamon X11) | f44 Files (GNOME Wayland) | k72 Dolphin (Kubuntu Plasma Wayland) |
|---|---|---|---|
| 1. Old package, then AppImage (L3) | pass (note 1) | pass | pass |
| 2. Candidate package installed under the running AppImage (L1) | pass | pass (note 2) | pass |
| 3. Package removed under the running AppImage (L1) | pass | pass (note 3) | pass |
| 4. AppImage first, then the old package (L3) | pass (note 1) | pass (note 2) | pass |
| 5. AppImage removed | pass | pass | pass |

## Builds

| Part | Exact build |
|---|---|
| Candidate | GitHub Actions run 46558650339, branch `candidate/i2138`, commit `16c8248a96de2bc3e3dcf8c318a0cc2e02a68e2d`, tree `14f804ffd5a15abd14c71f8bfd49ba961fcc816a`, version `26.1201.7507-dev+g16c8248a96de` |
| AppImage | `putgd-26.1201.7507-dev+g16c8248a96de-x86_64.AppImage`, sha256 `e75663d72c64d0018ebfcbf2a36ac716ab57dfaba89550031caa0dcd2df1ade0`; the resident's `diagnostics` reported the same commit and tree on every host |
| Candidate DEB (k72, Ubuntu 26.04) | `putgd_26.1201.7507~dev+g16c8248a96de_amd64.deb`, sha256 `77105cd43a6de12d3f31e4f40c4e96c0ea55c8e7e887a35013155ea486c56b95` |
| Candidate DEB (m74, Ubuntu 24.04) | same file name, sha256 `e36a0424f0391a00ef547eb1be804962dc352d13e68d77d80a40d874989be55b` |
| Candidate RPM (f44, Fedora 44) | `putgd-26.1201.7507~dev+g16c8248a96de-1.fc44.x86_64.rpm`, sha256 `bb7cde013c49904aa00081cada5775e9d68165958be3719ec4a182c5873acbb4` |
| Old package | nightly `26.1126.7275` (tag `v26.1126.7275-nightly`), the build before #2119: it ships only "Upload with put.gd". Installed on all three hosts before and after the run. |

The PR branch has moved on since this candidate (`03687c3fe`, Sol round 2); the
rows were run against `16c8248a9` as instructed.

## Hosts

| Host | Desktop and file manager |
|---|---|
| k72 | Kubuntu 26.04, Plasma on Wayland, Dolphin 4:25.12.3 |
| f44 | Fedora 44, GNOME Shell 50.6 on Wayland, Files (Nautilus) 50.4, AppIndicator extension active |
| m74 | Linux Mint 22.3, Cinnamon 6.6.9 on X11, Nemo 6.6.3 |

Each desktop was leased with `desktop_lock.py` (owner `i2138-lab`, session
`i2138`) and released after its cleanup check. The AppImage resident was
started in the desktop session in its own `systemd-run --user --scope`.

A destination is needed for the encrypted entry to show at all (#2136 hides it
when no destination exists). Each run added one session-credential S3
destination (`i2138-s3`, pointing at a bucket that is never contacted) with
`settings.patch`; no upload was made. The marker
`~/.local/share/putgd/file-manager/encrypted-entry-hidden` was gone after it
(resident log: `shown: true`).

The test folder was `~/work/i2138-lab/files` with one 29-byte text file. Menu
pictures are cropped to the menu; frames come from the host's loopback VNC
(`tools/lab/rfb.py`); pointer input was `xdotool` on m74 and RFB pointer events
on the two Wayland hosts.

## What each row did

### Row 1, old package then AppImage

The old package was installed, no resident ran, and no per-user menu files
existed. The AppImage resident started at the time shown in the log and wrote
its entries (first-run notice shown).

- **m74** ([picture](images/m74-row1-menu.png)): the menu shows Upload with
  put.gd twice and Upload encrypted with put.gd once. See note 1.
- **f44** ([picture](images/f44-r1-menu.png)): the old plugin's top-level
  Upload with put.gd, and Scripts > Upload encrypted with put.gd only. No
  plain script.
- **k72** ([picture](images/k72-row1-menu.png)): the AppImage's per-user
  service menu shows both entries once each.

### Row 2, candidate package installed under the running AppImage

Before each install, one AppImage copy the package replaces was hand-edited by
appending a comment line: the encrypted Nemo action on m74, the KIO service
menu on k72, the encrypted Nautilus script on f44. The package was then
installed with the resident running and nothing restarted.

- **m74**: install began 02:24:21; the pass ran at 02:24:30.8, about 1.5 s
  after the package's files landed. The AppImage's exact copies were removed
  and the edited encrypted action was moved to
  `~/.local/state/putgd/file-manager-replaced/20261201T022430Z/data/nemo/actions/putgd-upload-encrypted.nemo_action`
  with its bytes intact (sha256 `1b5b333b…6374`, the same as the edited file
  before the install). Menu ([picture](images/m74-row2-menu.png)): both
  entries once each, from `/usr/share/nemo/actions`.
- **k72**: install began about 02:38:28; the pass ran at 02:38:38.6. The
  AppImage's service menu, edited, was moved to
  `file-manager-replaced/20261201T023838Z/data/kio/servicemenus/putgd-upload.desktop`
  (sha256 `af333ad8…18b4`, intact). Menu ([picture](images/k72-row2-menu.png)):
  Upload with put.gd from the packaged service menu, and Upload encrypted with
  put.gd from the package's KF6 plugin further down, after Share and Compress,
  as the design says. Dolphin picked the plugin up with no restart.
- **f44**: the running Files had the old plugin mapped, so after the RPM
  replaced the file its mapping read `libputgd-nautilus.so (deleted)`. The pass
  at 02:32:36.0 moved the edited encrypted script to
  `file-manager-replaced/20261201T023235Z/data/nautilus/scripts/Upload encrypted with put.gd`
  (sha256 `10ef7f35…63fcb`, intact) and kept the AppImage's Scripts entries,
  writing a fresh encrypted script and a plain one, because that Files could
  not offer the new plugin's entries. Menu while that Files kept running
  ([picture](images/f44-r2a-menu.png)): the old plugin's top-level Upload with
  put.gd, Scripts > both entries. After Files was restarted (my own Files, by
  exact PID) it loads the new plugin
  ([picture](images/f44-r2b-menu.png)): both entries at the top level plus
  both in Scripts. The scripts went at the next put.gd pass, which I started
  by touching `/usr/lib64/nautilus/extensions-4` (directory mtime only)
  at 02:34:00.1 ([picture](images/f44-r2c-menu.png)): both entries once each,
  from the plugin, no Scripts.

### Row 3, package removed under the running AppImage

- **m74**: pass at 02:25:20.8, within about 5 s of the removal; both
  Nemo actions, the KIO menu, Thunar, FileManager-Actions and Contractor files
  came back, plus the Nautilus and Caja scripts ([picture](images/m74-row3-menu.png)).
- **k72**: pass at 02:39:31.1; the service menu with both actions came back
  ([picture](images/k72-row3-menu.png)).
- **f44**: pass at 02:34:24.5; both scripts came back within about 3 s. The
  running Files still had the removed plugin in memory, so it showed its entries
  and the scripts together ([picture](images/f44-r3a-menu.png)). After Files was
  restarted: Scripts holds both entries and nothing else
  ([picture](images/f44-r3b-menu.png)).

### Row 4, AppImage first, then the old package

The old package was installed again with the AppImage resident still running
and nothing restarted.

- **m74**: pass at 02:26:10.4 removed the AppImage's Nautilus and Caja plain
  scripts and kept its Nemo files. Menu ([picture](images/m74-row4-menu.png)):
  Upload with put.gd twice, Upload encrypted with put.gd once. See note 1.
- **k72**: pass at 02:40:23.0; the per-user service menu with both actions
  stayed ([picture](images/k72-row4-menu.png)).
- **f44**: the new Files had no plugin mapped yet, so the AppImage kept both
  scripts ([picture](images/f44-r4a-menu.png)). After Files was restarted
  (the old plugin now loaded) and a pass was started as above (02:36:19.5), the
  plain script went and the encrypted one stayed
  ([picture](images/f44-r4b-menu.png)): the old plugin's top-level Upload with
  put.gd, and Scripts > Upload encrypted with put.gd only.

### Row 5, AppImage removed

The AppImage resident was quit (`ui.quit`) and the AppImage file deleted. The
removal watch ran within 4 s on every host and deleted only the AppImage's exact
entries and its own folder's files; the package's entries remained, and the
moved-aside edited copy was untouched (sha256 checked again after the watch).
Pictures: [m74](images/m74-row5-menu.png), [f44](images/f44-r5-menu.png),
[k72](images/k72-row5-menu.png), each showing only the old package's plain
entry (the old package has no encrypted one). `appimage.stamp` stays in
`~/.local/share/putgd/file-manager/` by design.

## Findings

1. **Nemo shows "Upload with put.gd" twice beside an old package and the
   AppImage (m74, rows 1 and 4).** The old package's plain-only action does not
   count as a package that offers both entries, so the AppImage keeps its own
   plain action, and Nemo lists the system and per-user file separately. The
   skip rule (`systemCopy`) is unchanged by this PR, so this is the earlier
   behaviour, not a regression. Both entries are present, which is what the row
   asks for.
2. **GNOME Files keeps duplicates until a later pass.** While a running Files
   hasn't loaded the package's current plugin, the AppImage keeps its Scripts
   entries (the new behaviour). Restarting Files does not by itself start a
   pass: the scripts went only when something else made one run (here, a
   directory touch; in real use the next package change, a put.gd restart, or a
   change to the File manager menu setting). Until then Files shows both its
   plugin entries and the scripts. The wanted behaviour, said the coordinator;
   noted so nobody is surprised.
3. **An earlier candidate failed row 2 on m74.** CI run 46554991066 (commit
   `cd9d7882b`, AppImage `26.1201.7506`) overwrote the hand-edited encrypted
   Nemo action during an install: a pass ran while dpkg was still unpacking, and rewrote the edited copy
   back to the AppImage's text, with nothing moved aside; the next pass,
   after the package was complete, removed it.
   The edit was lost. That is fixed in `16c8248a9` (the edit is moved aside
   first) and is not counted in the table; the log lines are in
   `logs/m74-OLD-candidate-46554991066-resident-file-manager-log.txt`.
4. **f44 started with per-user menu files from earlier AppImage runs**
   (kio, nemo, Nautilus script "Upload with put.gd", Thunar, FileManager-Actions,
   Contractor; dated 2026-11-13, marked managed, no `.owned` record). They would
   have made the plain script appear twice, so I moved them aside for the rows
   and put them back at the end, byte for byte (hashes match the start state).
5. **Host state.** `dnf` warned on f44 that the transactions invalidate a pending
   offline update that `dnf5daemon-server` had staged on 2026-11-30 07:51; that
   is the only side effect, and it is a normal consequence of any rpm
   transaction. On m74 the first reinstall of the old DEB (after a remove)
   pulled nine `tesseract-ocr-*` language packages as recommends; I removed them
   by exact name and used `--no-install-recommends` for every later install
   (f44: `install_weak_deps=False` and `dnf remove --no-autoremove`).

## Files

- `images/`: the menu crops, named by host and row; f44's pictures put the main
  menu and the opened Scripts page side by side.
- `states/`: listing of the per-user files with sha256 (`<host>-start.state`
  first), the `*.owned` record and system files at the end of each row, and a
  one-second poll of the per-user folder around each package change.
- `logs/`: the resident's "File manager menu applied" and "Moved aside" lines
  per host, and the old candidate's.

## Restore

After each host's rows its resident was quit by `ui.quit`; the AppImage, my
Files/Nemo/Dolphin window (by exact PID), the test folder, the staged packages,
`~/.config/putgd`, `~/.local/share/putgd`, `~/.cache/putgd`, the resident's log
and the moved-aside copies were deleted by exact path and their emptied folders
removed with `rmdir`. Each host ended with nightly 26.1126.7275 installed, as at
the start (m74 and k72 DEB, f44 RPM), no put.gd resident of mine running, and
its lease released after the cleanup check (receipts under
`~/putgd-lab/locks/history/` on each host).
