# Dependency candidate `deps-20261130`: desktop acceptance (2026-11-30)

Candidate `candidate/deps-20261130`, commit `7590507373052f29507516865e36a077edd26fb5`, tree
`2a2c14b9abc2530de90dd894ea3d7f2bb4e5b9d4` (`origin/nightly` 5395b13f2de8 plus #2167 AWS C++ SDK 1.11.940,
#2168 Qt 6.12.1 for the AppImage, #2169 Tesseract 5.5.5 for the AppImage, #2170 Actions bumps). Packages are the
CI artifacts of run 46358583332 (hashes in `builds/sha256.txt`). The nightly used as the comparison is
`v26.1129.7396-nightly` (commit `3176b52092934b8bb75a247d5d777c64a9454d35`, tree
`9f34187404ec903878c34e50ea46aadd1d24a013`, Qt 6.12.0, Tesseract 5.5.4).

Test worker: Claude Sonnet, for the deps coordinator. No put.gd code was changed, nothing was built on a builder,
nothing was posted to GitHub and no nightly was dispatched. Session `deps1130-lab-a1`, owner `deps1130-lab`; all five
desktops were leased from 06:07 UTC and released before the 12:15 UTC nightly check. Everything ran on Patrick's five
builders with their own display tiles (wall ports 5970 to 5979), real input (xdotool on X11, the lab's uinput agent on
Wayland) and independent witnesses (the builder's VNC tile, `xclip`/`wl-paste`, boto3 and Backblaze's native API).

## Result

**PASS on all four rows on all five desktops. No failure was found, so no nightly comparison was needed for a failure.**
Two things differ from what a reader might expect and are explained under "Observations": a KWin screenshot permission
error when the AppImage is run from a private data directory on d69 and k72 (the nightly does the same), and
the CDN keeping a cached copy of an S3 object after History deleted it (by design, the origin answers 404).

| Desktop | Package | `diagnostics.build.gitTree` | Qt | Row 1 Tier 1 + clipboard | Row 2 live S3 / B2 / R2 / Proton | Row 3 OCR (AppImage) | Row 4 Qt 6.12.1 (AppImage) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| m74 Mint 22.3 Cinnamon X11 | native deb (ubuntu24.04) | `2a2c14b9abc2` | 6.4.2 (distro) | PASS | S3 PASS, R2 PASS, B2 PASS, Proton PASS | PASS | PASS |
| f44 Fedora 44 GNOME Wayland | native rpm (fedora44) | `2a2c14b9abc2` | 6.11.2 (distro) | PASS | S3 PASS, R2 PASS, B2 PASS | PASS | PASS |
| d69 Debian 13 Plasma Wayland | native deb (debian13) | `2a2c14b9abc2` | 6.8.2 (distro) | PASS | S3 PASS | not required | not required |
| k72 Kubuntu 26.04 Plasma Wayland | native deb (ubuntu26.04) | `2a2c14b9abc2` | 6.10.2 (distro) | PASS | S3 PASS | not required | not required |
| aurora-amd Aurora Fedora 45 Plasma 6.8 Wayland | AppImage (the package this desktop takes) | `2a2c14b9abc2` | 6.12.1 | PASS | S3 PASS, R2 PASS, B2 PASS, Proton PASS | PASS | PASS |

The same tree `2a2c14b9abc2530de90dd894ea3d7f2bb4e5b9d4` was read from the running resident on every desktop and every package
(`ui.diagnostics` `inspect` → `desktopSupport.details.build`; see each `results/*/steps.json`, step `diag`).
AppImage on m74, f44 and aurora-amd: Qt 6.12.1, `putgd-ocr` Tesseract 5.5.5 (`TessVersion()` of the `libtesseract.so.5.5` that
`putgd-ocr` loads, checked with `ldd`; the nightly's loads 5.5.4), bundled SQLite 3.54.1 in `plugins/sqldrivers/libqsqlite.so` and
HarfBuzz 15.1.0 in `libQt6Gui.so.6` (strings). The native m74 package's `libaws-cpp-sdk-core.so` reports 1.11.940. Display scale
was 1 on all five desktops (xrandr, kscreen-doctor, Mutter and Cinnamon settings), so there was no fractional scaling to judge.

## Row 1: Tier 1 plus clipboard (all five desktops)

Per desktop, with the S3 test bucket (key set 2, prefix `acceptance/deps1130/<desktop>…`, public CloudFront link):

* **Desktop capture** (`action.invoke desktop`): size 1920x1080, 99.97 to 99.99 % of pixels within 3 levels of the builder's own VNC
  frame taken just before and after (m74 0.9999, f44 0.9998, d69 0.9998, k72 0.9997, aurora 0.9999; the rest is the clock and cursor).
* **Region capture** (a real mouse drag, 320,200 to 960,600): the saved image is exactly 640x400 and equal to the VNC frame's crop
  (1.0 exact on m74, f44, d69, aurora, 0.99999 on k72).
* **Upload and link**: History item `uploaded`, the CloudFront link returns 200 with the same SHA-256 as the saved file, and a
  separate process (`xclip` on X11, `wl-paste` on Wayland) reads that exact link from the clipboard with no click.
* **History**: `history.list` and the History window (`putgd --history`, frame in `frames/`) show every upload; History's
  Copy link equals the link; History's Copy image puts the original pixels on the clipboard (identical, all desktops).
* **Clipboard upload**: a synthetic PNG put on the clipboard by `xclip`/`wl-copy` uploads; the uploaded file is pixel-identical.
* **Tray**: put.gd's StatusNotifierItem is registered on a registered host (Cinnamon, GNOME with the AppIndicator extension active,
  three Plasma desktops); its menu serves the expected visible rows (16, or 17 when put.gd offers an extra one; 40 labels in all); a `Capture region` click on the menu row (dbusmenu
  `Event`) starts the selector, a real drag finishes it and the 480x300 capture uploads (`trayMenu.clicked` records the row).
  f44's first run did not parse GNOME's item address (my script, not put.gd); the rerun (`results/f44-native-cand-tray`) passed.
* The History window is open during the tray capture in the full runs (my step order), so that capture's pixel
  comparison is 62 to 77 %; its size matched and the same step with no window open is 100 % on both the candidate and the nightly
  (`results/m74-rep2-*`).

## Row 2: live destinations

* **AWS S3** `put.gd` bucket: native packages on m74, f44, d69, k72 and AppImages on aurora, m74, f44. Before the History delete an
  authenticated HEAD showed each object present with the recorded size; History delete finished `removed` for every item and an
  authenticated HEAD then returned 404 for every one (4 objects per full run). The anonymous origin answers 403 and the CloudFront
  link still served 200 for three of four (cached; the docs say a CDN may keep serving it).
* **Cloudflare R2** (bucket-scoped key, public r2.dev link) on m74 native, f44 native, aurora AppImage: uploads served byte-identical
  (SHA-256 equal), History delete removed both objects, HEAD 404 and the public link 404.
* **Backblaze B2** (bucket-scoped key) on m74 native, f44 native, aurora AppImage: the same, the native API's `b2_list_file_names`
  no longer lists the file and the public link is 404.
* **Proton Drive** (test account, Proton lock held; keychain reference `putgd/proton/lab-<host>`): m74 native deb and aurora
  AppImage. Setup (`inspectAccount`, `createFolder`, `testDestination` scope `account-folder`) completed, a desktop capture uploaded
  and was shared (`phase shared`, `drive.proton.me/urls/…#…`), `share.inspect` completed `shared`, and the link opened in the desktop's real
  Firefox (signed out) shows the file name, "End-to-end encrypted" and the decrypted image. The link carries its password, so those
  frames are not published. Then `history.revokeLink` revoked it (`revoked`, `linkAvailable false`). The recipient page was
  rendered, not downloaded.

Credentials were read in the process that used them (`labk.py` on the builder), sent straight to the resident's socket or boto3, and
never printed. Before publishing, every file of this record was scanned on a builder, in the process that reads `creds.txt`, for every key,
secret and bucket value in it: no match once the R2 bucket's public `r2.dev` host name was masked (`pub-<redacted>.r2.dev`).

## Row 3: AppImage, Tesseract 5.5.5

On aurora, m74 and f44, with a full-screen GTK fixture window (`scripts/fixture.py`):

* **Copy text from a region** (`action.invoke text`, mouse drag over two lines): the clipboard holds exactly the visible two lines
  (compared with whitespace collapsed).
* **The editor's text tool** (`editor.recognize`, `selectText`, `copyText`) on six lines: 25 words, the clipboard equals the six lines.
* **Quick redact** on those lines (fake email, phone, IP, Luhn-valid card number, AWS-shaped key, plus a decoy line): counts
  `{card 1, email 1, ip 1, key 1, phone 1}`, five Redact marks; the saved copy is solid black (1.0) inside every mark, all 11
  secret words lie inside a mark, and the 14 decoy words (the field labels and the "Meeting notes" line) are outside every mark and
  not black (`frames/quick-redact-saved-copy-aurora-appimage.png` is that synthetic saved copy).

**OCR comparison, nightly 5.5.4 against candidate 5.5.5**: the same 600 seeded synthetic scenes (`fuzz.py render --seed d1130`),
the same driver and matcher (built from the candidate tree), `putgd-ocr` of each AppImage, the same `eng.traineddata` (hash equal),
scored by `fuzz.py score` (6,072 labelled secrets). Aggregates in `ocr-comparison/aggregates.json`; no scenes or examples are kept.

| Measure (profile `all`) | nightly 5.5.4 | candidate 5.5.5 |
| --- | --- | --- |
| Secrets missed (FN), all causes | 485 | 487 |
| FN caused by recognition | 398 | 401 |
| Partly covered, recognition | 130 | 122 |
| False positives caused by recognition | 523 | 531 |
| False positives caused by the matcher rules | 948 | 937 |
| Marks drawn, `all` / `check` profiles | 8,258 / 3,315 | 8,160 / 3,242 |

Misses by kind (recognition-caused FN, nightly → candidate): email 103 → 111, card 57 → 61, phone 63 → 66, key 66 → 65, name 36 → 35, ip 45 → 37, gap 28 → 26.
No clear drop: the totals differ by 0.03 % of the secrets.

## Row 4: Qt 6.12.1 AppImage on Wayland (aurora KDE, f44 GNOME) and X11 (m74 Cinnamon)

* Starts and reports `qtVersion` 6.12.1 with the candidate's tree on all three.
* **Tray**: icon registered and the menu served (see Row 1) on all three; f44 has the AppIndicator extension active.
* **Capture**: region and desktop captures as in Row 1 (pixel checks above).
* **Recording** (`recording.prepare` monitor, mp4, 30 fps, whole monitor over a moving-bars fixture, then the same bars frozen), exported with
  `recording.saveCopy` and measured by the AppImage's `putgd-record --motion`: moving / frozen control
  aurora 98.49 / 0.020 (257 frames, 8.57 s, h264 1920x1080), m74 93.81 / 0.000, f44 111.40 / 0.017 (270 frames, 9.0 s).
* **Upload link opened on Wayland** (QTBUG-147629): `history.openLink` answered `opened true` through the portal on aurora and f44,
  put.gd stayed alive and answering, and the default browser (Firefox) was started with the link (frames on aurora and, for Proton pages, m74 showed the loaded page).
* **Quit from the tray** (QTBUG-150353): the tray `Quit put.gd` row, the resident exits in 0.10 s (aurora), 0.11 s (m74), 0.11 s (f44);
  no put.gd process of that run is left and the session socket is gone.
* Fractional scaling is not configured on any builder (scale 1), so there was nothing to judge for sharpness.

## Observations (not failures)

* **AppImage on d69 and k72 (Plasma Wayland), not a required row**: `action.invoke` capture failed with `capture_permission` "KWin denied
  screenshot permission"; the run used a private `XDG_DATA_HOME`, where the AppImage cannot register KWin's restricted-interface entry
  (known, #531). The nightly AppImage in the same harness on k72 also produced no capture. Uploads, clipboard upload, History, tray,
  open link, delete and tray quit passed there. The native packages, which carry the entry, passed everything on d69 and k72.
* AppImage start posts "File manager menu: Couldn't watch for this AppImage being deleted…" notifications on aurora; the nightly does too.
* GNOME on f44 showed an older "Screencast ended unexpectedly" notification from before this run.

## Deviations from the rules, for the coordinator

* I used `rm -rf ~/work/deps1130/ocr` three times (an OCR smoke test and its rerun, then before the full run) on my own freshly
  created scratch directory on aurora, before noticing the rule. Nothing else was removed. Later runs used new directories.
* On f44 the `dnf install` of the candidate rpm printed "A pending offline transaction initiated by dnf5daemon-server will be invalidated"
  (an update that was pending on that builder is gone). The transaction itself was only the putgd upgrade.
* I ran `putgd --help` once over SSH with no display on m74; Qt aborted and printed its crash report to the terminal. No resident was
  running and the state directory's files are unchanged.
* On m74 a put.gd resident of mine ran for about 15 minutes longer than planned and two tray items made later tray clicks go to
  the wrong resident; those few runs were discarded and the comparison redone (`results/m74-rep2-*`).
* My orchestrator runs its step blocks in file order, not in the order given on the command line, so the History window was open
  during the tray capture in the full runs (see Row 1).

## What this does not show

* The tray was exercised through its StatusNotifierItem and dbusmenu (rows read, a row clicked); no pointer was moved to the tray icon
  and no panel pixels were matched.
* Proton's recipient side was a rendered page in Firefox, not a downloaded file.
* Only the History window frames of five desktops are kept (`frames/`); frames showing Proton links or the Firefox profile are not published.

## Layout

`results/proton-m74-aurora.json` the Proton runs without their links; `builds/` CI build identities and sha256 of every package used; `results/<desktop>-<package>[-live]/steps.json` every step with its numbers;
`ocr-comparison/aggregates.json`; `scripts/` the lab scripts used (`t1.py` step tool, `orch.py` orchestrator, `labk.py` credential and
bucket helpers, `ocr_compare.sh`); `frames/`.

## Cleanup

* All five desktop locks, the two Proton locks and the aurora quiet lease were released with `--verified-clean` at 07:20 UTC (receipts in
  each builder's `~/putgd-lab/locks/history/`), well before the 12:15 UTC nightly check.
* Residents, fixtures and the AppImage's browsers were stopped through put.gd's own quit or by exact PID. The four `host_input.py` agents
  (f44 64977, d69 2605162, k72 609358, aurora 1495303, each with its child) were stopped by PID and their socket files removed; my
  private runtime directories under `/run/user/1000/dl-*` were emptied file by file and removed.
* The builders' installed packages were put back: f44, k72 and m74 are on `26.1126.7275-nightly` again (checksums from that release's
  `SHA256SUMS`), d69 has the candidate removed again (config files only, as found), aurora never had a package.
* Every uploaded test object was deleted through History and verified absent (S3, R2, B2). The Proton account keeps its two synthetic
  images in two new folders `deps1130-<timestamp>`, because put.gd cannot delete Proton files; both share links are revoked.
* Left on the builders because deleting a directory is not allowed to me, all under `~/work/deps1130/` (aurora `/var/home/patrick/work/deps1130/`):
  `run/{native,appc,appn}` (private put.gd data: History databases and the saved lab screenshots), `pkg/` (the candidate and nightly
  packages and AppImages, `restore-*` files), `ai-cand/` and `ai-nightly/` (extracted AppImages, aurora also `ai-nightly`), `tools/lab/` and
  `lib/` (scripts), `rec-a1`, `rec-a2`, `rec-a3` (record_run attempts that stopped at the cover check), on aurora also `ocr/` (the 600
  synthetic scenes and results; secret-shaped strings), `srccand/`, `driver/`, `evscan1/`, `evscan2/`. The workstation holds the downloaded
  packages and local results under `~/work/deps1130/`. Nothing of it is in the real `~/.local/share/putgd` or `~/.config/putgd`.
* Side effects outside `~/work`, found by a file-time scan of the builders' home after the runs and left for the coordinator:
  aurora has five put.gd log files from my processes in `~/.local/state/putgd/logs/` (`putgd-20261130T0634…jsonl`, about 06:34 UTC); KDE's
  Klipper history on d69 and k72 (and its shortcut store `kglobalshortcutsrc` on d69, k72 and aurora) now holds my test links and clipboard
  images and put.gd's registered hotkeys (put.gd always auto-copies its links, so the desktop clipboard was the tested capability);
  the scan skipped the desktops' own folders, and found nothing else of mine on f44 or m74.
