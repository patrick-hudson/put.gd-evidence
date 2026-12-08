# PR #2399 Catbox and Litterbox desktop acceptance

Native Linux Mint 22.3 (Zena), Cinnamon 6.6.9, X11, m74. 2026-12-08 UTC. Tested PR source head `25ec9961ba11e9887268bcc624f42dfeaf4f3da6` using the successful CI run 48027250605's ubuntu24.04 DEB. The clean artifact records GitHub's merge commit `247b8adaddec721905a3645544480efb9e69a9ca` (parent `25ec9961`); the only tree difference from the head is tests/integration/test_dropbox_integration.cpp, not production source. Resident `ui.snapshot` confirmed that build. This is one desktop acceptance exercise, not a full release matrix.

| Row | Result | Witness |
| --- | --- | --- |
| 1 — real Litterbox | PASS | Once only, 64 KiB synthetic lab-2399.bin, 1 hour, https://litter.catbox.moe/gnsm6a.bin. Download compared identical; both SHA-256 `30287196e79a2a99102e87ff7544fb2ca8174e02bc97566aee4b155a8113815a`. History showed expiry at 10:38:44.841Z and explicit no-early-delete note. |
| 2 — fixture Catbox | PASS | Loopback POST /user/api.php, 65536 bytes, same SHA-256; mock state and History link http://127.0.0.1:46639/kz3avg.bin. |
| 3 — over-limit editor | N/A | 10000×8000 RGB PNG, 240077817 bytes (over 200 MiB), rejected before editor with edit_input_too_large; editor admits at most 24 million pixels, so this exact warning cannot be reached in a normal PNG edit. The ordinary 1000×800 image did open; choosing the otherwise eligible Mock Litterbox through editor.destination closed the helper, twice, returning editor_closed and terminal editor_exit. No upload. This is a FAIL of the ordinary editor destination choice on the original head. |
| 4 — recording switcher | PASS | Actual scrolling bars region, 9.366s capture / 9.333s GIF, 140 frames, mean sampled RGB absolute difference 144.3857 versus identical-frame control 0. GIF selection reported 20 MiB Catbox limit; both mock destinations eligible; recording.review destination made the switcher visible, open popup showed both options. recording.upload to mock-lit landed at fixture fr9vx6.gif, 4990998 bytes, 1h. |
| 5 — file refusal | PASS | CLI and actual Upload files picker each refused x.exe and 210000000-byte big.bin; no further POST to mock. See exact text below. |
| 6 — albums | PASS | Catbox/Litterbox only: capability false/page_unavailable, grey tray rows and main Make an album, main tooltip and two bound hotkey command notes gave reason. Added loopback custom HTTP file receiver, made default album destination, capability true, both rows and main enabled, hotkey notes cleared. No album publication. Hotkeys temporarily bound only to check note (unset keys intentionally show no note), cleared after. Cinnamon tray itself only greyed the rows; no inline reason shown; main tooltip and hotkey notes explain why. |

Exact file refusal messages, both CLI and visible picker dialogs:

- `destination_type_unsupported`: "Upload didn't start. x.exe: Mock Catbox doesn't accept .exe files." Neither saved destination accepts .exe, so no alternatives.
- `destination_object_too_large`: "Upload didn't start. big.bin: This file is 200.27 MB. Mock Catbox accepts files up to 200 MB. You can upload it to Mock Litterbox instead." Details alternatives included `mock-lit`, label Mock Litterbox.

No real Catbox request or upload. Real Litterbox was used only for the one 64 KiB upload and its verification GET, then the live profile was removed. Everything else used loopback fixtures. The installed original `26.1207.8148~nightly` was restored from its exact cached DEB (no longer indexed by configured apt repository). Private resident quit, exact fixture/motion process PIDs stopped, private scratch including large synthetic input files removed, no new process/package residue. Desktop release confirmed free at 09:46:46Z by desktop_lock.py status; receipt 2026-12-08T09-46-46Z-release.json.

## Picture captions

All pictures below show PR head 25ec9961 via the CI merge build identified above. The marked images were annotated and cropped through put.gd's own offscreen editor (red #D7263D rectangles, arrows and text).

- [History: expiry and no early delete](row1-history.png) — 25ec9961.
- [Editor admission failure and admitted small image](row3-small-editor.png) — 25ec9961.
- [Annotated editor admission failure](row3-small-editor-annotated.png) — 25ec9961.
- [Review GIF open destination switcher](row4-switcher.png) — 25ec9961.
- [Refusal: .exe](row5-exe.png) — 25ec9961.
- [Refusal: 200.27 MB](row5-big.png) — 25ec9961.
- [Main tooltip: album unavailable](row6-main-disabled.png) — 25ec9961.
- [Hotkeys: disabled command notes](row6-hotkeys-disabled.png) — 25ec9961.
- [Hotkeys: enabled notes cleared](row6-hotkeys-enabled.png) — 25ec9961.
- [Tray: disabled](row6-tray-disabled.png) and [annotated disabled](row6-tray-disabled-annotated.png) — 25ec9961.
- [Tray: enabled](row6-tray-enabled.png) and [annotated enabled](row6-tray-enabled-annotated.png) — 25ec9961.

## Follow-up: editor destination switcher regression fixed

**PASS** on source head `da9f4bbc988f9cbee232b67d5fd8e47bb9e4de8d`. Same native m74 desktop. PR CI run 48032712280 succeeded, ubuntu24.04 DEB, runtime gitCommit `5993d43dd73da8a6fd8a48767ca445728f268bed` (merge parent da9f4bbc; only tree difference from head is the unrelated Dropbox integration test). This retest supersedes the ordinary editor destination-choice failure in row 3; >200 MB PNG admission remains N/A.

Opened a synthetic 1000×800 PNG with Mock Catbox selected. `editor.destination` chose Mock Litterbox and returned success; subsequent inspect confirmed the same editor open with the switcher shown. For a genuine selection change via the physical combo box, a second eligible mock Litterbox (12h) was saved. Clicked that option, observed `mock-lit-alt`, then clicked Mock Litterbox (1h), observed `mock-lit`, and pressed the physical Upload button. The fixture recorded exactly one POST, to /resources/internals/api.php, file hb63p7.png, 21498 bytes, expiry 1h, SHA-256 `b5e0b0453e396c7688ad7aa789a6aa0f7bf5d047288f1b0fc45dffb3a24f456b`. History stored uploaded, profile mock-lit, link http://127.0.0.1:38553/hb63p7.png. Download SHA-256 matched the receipt and decoded RGB pixels matched source exactly. All destinations loopback; no public uploads. No new defect observed.

Pictures (head da9f4bbc, CI merge build as above):
- [Editor after CLI choice](editor-retest/editor-cli-selected.png) — da9f4bbc.
- [Open dropdown](editor-retest/editor-combo-open.png) — da9f4bbc.
- [Editor after actual combo selection](editor-retest/editor-click-selected.png) — da9f4bbc.
- [Annotated editor switcher](editor-retest/editor-click-selected-annotated.png) — da9f4bbc; red #D7263D rectangle, arrow and caption applied through put.gd's headless editor.
- [History with Mock Litterbox link](editor-retest/history.png) — da9f4bbc.

Private native and offscreen residents quit, fixture stopped, private scratch removed, original DEB `26.1207.8148~nightly` restored. Desktop lock released and confirmed free at 10:03:30Z (receipt 2026-12-08T10-03-30Z-release.json).
