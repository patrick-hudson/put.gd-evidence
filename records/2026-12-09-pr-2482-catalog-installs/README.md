# PR 2482 catalog install acceptance

Candidate: https://github.com/patrick-hudson/put.gd-desktop/pull/2482 at 2b11fe746ef9935cd7ded760b73ce324257ba9b8. Tested CI run 48234640474 artifacts release-appimage and release-native-fedora44. Test-only work; no source changes, PR pushes or merges.

## Exact build identity

Both installed Fedora RPM and Aurora extracted AppImage CLI report version 26.1209.8506-dev+g785d705be3bf, gitCommit 785d705be3bfa1d83fff6778f0c06ce2c7aa90a8, gitTree 626d2bcee31a3223604405718cfcc426a007d6d9, dirty false. The requested PR commit has exactly that tree. Commit difference is CI's build merge identity; tree identity satisfies the brief. CLI diagnostics are included for Aurora (truncate-r1/diagnostics.json) and Fedora (native/diagnostics.json, AppImage first/refresh diagnostics).

Aurora physical Plasma Wayland: KWin 6.8.2-2.fc45, plasma-workspace 6.8.2-1.fc45, Aurora testing-45.20261101.2. Fedora physical GNOME Wayland: GNOME Shell 50.6, Nautilus 50.4-1.fc44. AppIndicator enabled/ACTIVE and StatusNotifierWatcher registered, checked by desktop_lock and gnome_tray_host.probe_source(enable=True).

## Results

| Item | Result | Observation | Nightly comparison |
| --- | --- | --- | --- |
| 1a Normal catalog, Aurora | PASS (extracted AppImage runtime) | Settings text readable; no fallback warning in resident or helper/CLI logs. | Not needed. |
| 1b Missing catalog | BLOCKED for complete visual acceptance | Empty PUTGD_STRINGS_DIR: correct CLI help, successful UI show, no crash, exactly one warning per resident/UI/CLI process. RFB screenshots of this mode captured desktop rather than app, including focus attempt; missing-mode UI text was not visually established. | No product failure established; visual limit not compared. |
| 1c Corrupt catalog | BLOCKED for complete visual acceptance | Byte-flipped checksum and truncated-to-20-bytes catalog both fall back without crash; correct CLI help; exactly one warning per resident/UI/CLI process. Truncated-mode Settings text visibly normal. Checksum-mode UI visual remains unestablished. | No product failure established. Another-build catalog skipped: no readily available catalog from a different build; nightly predates catalogs. |
| 2 GNOME extension | PASS | Candidate system extension 28 active after RPM install and GNOME re-login. Region recording ran, bar placed below region/outside recording (900x500 at 300,250); reviewing retained 7.3 seconds. Shell hint reads “Drag to select · Esc to cancel”; countdown reads “Capturing in 10 · Click to cancel”. No JS ERROR, SyntaxError, ReferenceError or putgd@put.gd errors in user journal during the test window. | Bar outside region matches expected nightly placement; no separate nightly recording run. |
| 3 Real file manager plugin | PASS | Candidate /usr/lib64/nautilus/extensions-4/libputgd-nautilus.so loaded in newly started Nautilus. Right-click menu shows exactly “Upload with put.gd” and “Upload encrypted with put.gd”. Plain menu uploaded synthetic 41-byte catalog-test.txt to isolated loopback HTTP fixture; History phase uploaded, matching SHA-256 a2c8d262ef4a47ca05930bb58ee0eeab0137580a9293ec990a41d3050ec49a44. No external storage used. | Not needed. |
| 4 AppImage bundled catalog-only refresh | PASS | Original managed copy has strings.js ef473e5c…; extracted AppImage changes only bundled strings.js to 178f1111… . Next AppRun start refreshes installed strings.js to 178f1111… and updates ownership marker. extension.js and metadata.json unchanged. --remove-gnome-extension succeeds (exit 0). Full hashes in f44/appimage-bundle/refresh-proof.json. | Not needed; no failure. |
| 5 Generated installer | PASS | --help and --dry-run --appimage output byte-identical against nightly 31e5acb59. Installer did no installation. | Help SHA-256 e5a2452d8045861d876072c863d0686fdabf484a556150b07cad65231789ce0f; dry-run 1483cd18fcb61ef3859f427afe7091dca3362902ebdc81eae20ac1ccd7c6e737 for both versions. |

## Attempts and interpretation

Aurora initial extraction raced an in-progress scp and returned Text file busy; retried only after transfer finished. Initial AppRun with private XDG data/runtime refused KDE permission registration (known lab private-profile setup constraint); preserved normal/resident.log. Actual fallback runs then directly launched the extracted installed AppImage usr/bin/putgd with bundled libraries, native Wayland/session bus and private profiles. These establish installed binary/catalog and UI behavior, not AppRun/KWin capture acceptance. Every private socket path was checked before launch (58–69 UTF-8 bytes, below 107); exact paths appear in run scripts.

A malformed recording test request supplied rect as an object, rejected invalid_request before capture; corrected to documented [x,y,width,height]. A start sent before accepting the portal prompt was rejected while preparing; shared screen then started that same recording. These are driver errors, not product failures. Initial wall frames after GNOME re-login showed the overview; Esc returned to desktop. Countdown starts after selecting a region; the retained evidence includes earlier hint-only frames and the successful selected countdown.

The first item-4 experiment edited installed strings.js directly. put.gd deliberately treated that copy as user-edited, preserved it, and refused removal. This is intended ownership protection (also present in nightly source), not a product failure. Restored its original bytes, then used the coordinator-approved bundled-change retry described above. First AppImage start while the removed system extension was still loaded created no user copy: re-login unloaded the system copy before the proper first-start experiment. All attempts retained separately.

## Cleanup and limits

No quiet leases were taken. No compositor/desktop packages were changed. Fedora's original putgd 26.1208.8361~nightly-1.fc44 RPM was saved before replacement. No package existed on Aurora; none was added. Private profiles and synthetic evidence stay under each host's owned work/p2482 directory. No credentials, private keys, personal payloads or environment dumps are included in this record.

Cleanup receipt and restoration result are recorded alongside this README. Overall acceptance remains BLOCKED because missing/checksum fallback UI visual proof is incomplete, despite passing process/logging/CLI checks. No candidate product regression was established by these tests.

Aurora released verified-clean at 2026-12-09T05:49:03Z, with no installed package (same as acquire). Fedora released verified-clean at 2026-12-09T05:57:41Z after restoring exactly the original RPM. The pre-existing ~/.local/share/putgd and package remain; no new desktop processes or per-user extension remain. Release receipts in cleanup/.

Final restore found that removing the AppImage extension had disabled its UUID in GNOME settings. Took a new desktop lock, re-enabled putgd@put.gd to match acquire-time state, confirmed Enabled Yes / ACTIVE, and released verified-clean at 05:58:10Z. The final restoration receipt and refreshed state are included.
