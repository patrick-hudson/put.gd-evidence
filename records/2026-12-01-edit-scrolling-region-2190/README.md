# PR #2190 — Edit scrolling region, native desktop acceptance

**Acceptance: fail at the tested build** — the capture, editing, publishing and cancellation paths work, but after Save a copy the Too large to edit prompt clips its warning text on GNOME/Wayland and Plasma/Wayland. Cinnamon/X11 expands correctly. This is a new-panel defect: nightly does not have that panel.

Test run on 2026-12-01 UTC, desktop lease owner `pr2190-accept`, session `t3-a69d4003-c913de9054904e7a`. Product code untouched. Test checkout detached at `85c7b88b17fd92ef364d44bf3a08a29556125cf0` (UI catalog only relative to the product under test). CI run [46566553252](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46566553252) head `139923cfb1155384fd6eefe6a38e2881e2478af7`. GitHub's CI merge commit is `a5259f069f764ec996836f290e6230de77802957`; diagnostics on every tested resident report this actual gitCommit, gitTree `e91eb2e337a4717549bff5d85a98c56c8ba38494` (identical to the PR head's tree), clean source. This CI-merge identity was explicitly accepted by the requesting coordinator.

## Package and session identities

| Host | Physical desktop | Package artifact from the CI run | SHA-256 |
| --- | --- | --- | --- |
| m74 | Linux Mint 22.3, Cinnamon 6.6.9 / Muffin 6.6.3, X11, seat0 c89 | release-native-ubuntu24.04 / putgd_26.1201.7524~dev+ga5259f069f76_amd64.deb | `e242559b7d46d96e6b643562c21e3cb7b7828816ee740f7dac5f756674ff5fbb` |
| f44 | Fedora 44, GNOME Shell and Mutter 50.6, Wayland, seat0 30892; AppIndicator active, Shell integration v26 loaded after a fresh autologin | release-native-fedora44 / putgd-26.1201.7524~dev+ga5259f069f76-1.fc44.x86_64.rpm | `b5ef97114a50b01b575575c4a713a9eeb42476e877ae624c0022ecf99e30dcc0` |
| k72 | Kubuntu 26.04.1, Plasma/KWin 6.6.6, Wayland, seat0 509 (coordinator-approved Plasma substitution) | release-native-ubuntu26.04 / putgd_26.1201.7524~dev+ga5259f069f76_amd64.deb | `3685bcb17382c7c2c15fa372c8a737ce2027b93d6851df509e1aa98c44ffc8d7` |

Before pictures: the installed published nightly `26.1126.7275-nightly`, gitCommit `2763822436b89f53c47de6d303f8968e33c98e51`, gitTree `1ceab554f2694c8eed2a4184fd73c9baf6550f98`, on each row. After pictures: candidate version `26.1201.7524-dev+ga5259f069f76`, gitCommit and gitTree above. All pictures are cropped from live 1920×1080 wall frames; the margins, red rectangles/arrows (4 px, #D7263D) and caption text are rendered by the candidate's own editor through an isolated headless resident on m74 (`editor.open`, `editor.apply`, `editor.saveCopy`; no upload). The short editor witnesses show all 30 numbered rows before redaction. The long-panel witnesses show the actual dimensions, before saving; the saved-panel witnesses show the post-save state.

Aurora Plasma Wayland was originally acquired at 03:28:36Z. There was **no system putgd package on acquire**. Candidate Fedora 45 RPM was extracted, with verified build identity, SHA-256 `5d62dda270002f887ff63d667b1e56ae3ed64750ef50b7f1834bafa627dc0947`. The published 26.1130.7495-nightly AppImage (gitCommit `85d02d936d083cf811fd95c9aeb87c8519cad402`, gitTree `3235b5babec246f408bc817a76e300c6e6424a25`, SHA-256 `cb4edc9a4854ef044979143d5ca3ef565a5ec755a4d55669eb2132b686ca3336`) was used as its baseline. Both builds selected the region but reported `Nothing scrolled here` at 881 px; manual wheel input also did not move the separate Flatpak Firefox window even outside capture. This was a lab/input baseline, not a PR regression; k72 was accepted as the physical Plasma row. Aurora returned to its original no-package state and cleanup released at 03:41:49Z.

## Test method

Each host used a unique private XDG config/data/state/cache, the native desktop's session socket (length 33 bytes), a newly opened test Firefox profile, a local HTTP server providing 3,000 and 40,000 px high HTML pages of deterministic numbered, coloured synthetic rows, and the repository's synthetic S3 fixture on loopback with session-only fixture credentials. No cloud account or pre-existing objects were accessed. The maximum capture height was 60,000 and Start with auto-scroll enabled; capture areas were 1,160 px wide (Wayland) or 1,240 px (X11), within the real browser viewport. End-of-page auto-scroll completed the full captures. Assigning Ctrl+Shift+F9 and invoking again during the short capture proved Done before the natural end. During ordinary capture Ctrl+Shift+F9 left it running; CLI independently returned `scroll_active`. No product source was edited. The actual uploader was checked using independent HTTP GET, PNG decode, SHA-256/byte comparison and History/operation inspection.

## Results (one row per desktop × check)

| Desktop | Check | Result | Observation |
| --- | --- | --- | --- |
| Cinnamon X11 | 1 Menus / default | PASS | Tray row between Capture region & edit and Edit image, first main dropdown row, Hotkeys unassigned. |
| Cinnamon X11 | 2 Short | PASS | 1,240×2,996; rows 0–29; GUI redaction; GET bytes match archive, pixel inside redaction black, outside pink. |
| Cinnamon X11 | 3 Long / discard | PASS | 1,240×39,996 (49.6 MP); no editor; Save a copy kept panel open, Saved long-copy.png, Discard→Close, original descriptions intact. Explicit Upload without editing immediately sent bytes identical to the saved copy. Operation note exact. Separate full long Discard left History, S3 keys and PUT events at 4 each. |
| Cinnamon X11 | 4 Hotkey | PASS | Ctrl+Shift+F9 recorded in Settings; first press selected, second opened editor 1,240×1,083 while scrolling. |
| Cinnamon X11 | 5 Ordinary | PASS | Tray ordinary scrolling remained active after hotkey; CLI scroll_active, reached browser row 399, uploaded exact same bytes as long edit route. |
| Cinnamon X11 | 6 Agent | PASS | action.invoke scrolledit; selection and end_of_content; editor.inspect too_large; editor.saveCopy 7,399,615 bytes; inspect saved path; editor.submit submitted withoutEditing; independent GET equals saved file. |
| GNOME Wayland | 1 Menus / default | PASS | Tray row, first main dropdown row, Hotkeys Not set. |
| GNOME Wayland | 2 Short | PASS | 1,160×2,992, rows 0–29; GUI redaction; local archive and GET match with black pixel inside, pink pixel outside. |
| GNOME Wayland | 3 Long / discard | **FAIL (visual)** | 1,160×39,992 (46.4 MP), correct initial panel. Saved copy and upload match exactly; panel showed Saved and Close but both warning paragraphs visibly clipped after save, including after settling. Operation note exact; History detail shows beginning of note. Separate full long Discard leaves History, keys, PUT count 3 each. |
| GNOME Wayland | 4 Hotkey | PASS | v26 integration active; Ctrl+Shift+F9 assigned through Settings, started capture, second press opened 1,160×1,011 editor. |
| GNOME Wayland | 5 Ordinary | PASS | Hotkey ignored by active ordinary tray scroll; independent CLI scroll_active; scroll.inspect end_of_content, state done, 39,992 px, zero skips; uploaded same SHA as long edit. |
| GNOME Wayland | 6 Agent | N/A | Required once; completed on Cinnamon, not repeated here. |
| Plasma Wayland (k72) | 1 Menus / default | PASS | Tray row first after region edit, first main dropdown row, Hotkeys Not set. |
| Plasma Wayland (k72) | 2 Short | PASS | 1,160×2,995, rows 0–29; GUI redaction; actual GET matches local archive, sampled redaction black and other pixel pink. |
| Plasma Wayland (k72) | 3 Long / discard | **FAIL (visual)** | 1,160×39,995 (46.4 MP), correct original panel. Save and byte-identical upload succeeded; Saved long-copy.png and Close displayed but both warning paragraphs clipped as on GNOME. Exact operation note. Separate full long Discard left History, S3 keys and PUT events at 3 each. |
| Plasma Wayland (k72) | 4 Hotkey | PASS | Ctrl+Shift+F9 recorded, second press after selection opened 1,160×1,089 editor. |
| Plasma Wayland (k72) | 5 Ordinary | PASS | Hotkey ignored by ordinary tray long scroll; CLI scroll_active; reached end_of_content, state done, 39,995 px, zero skips; uploaded same SHA as long edit. |
| Plasma Wayland (k72) | 6 Agent | N/A | Required once; completed on Cinnamon. |

## Independent byte checks

| Desktop | Short upload SHA-256 (redacted) | Long Save a copy and GET SHA-256 |
| --- | --- | --- |
| GNOME | `723aeab9bbf5b706571d918c04516ef5915bdfa79044ce9648188a40fb827bd1` | `47963524580c60fea36dbe31f64954bc6abebac7f593762b6dfc677905b81425` |
| Cinnamon | `9ab0c8f8c05e5fce03155c18e9c1a8824bc84b618e0949e077ce9ab256a9f135` | `2519673dbf68832c7e0c7bc25cd86afa73309787fd625298cf515aac95274a5c` |
| Plasma | `c2cf098a6020c8a8fa894915015046189656a2f62fdfc1255b4ef4da14197fab` | `b50414d47a917e19c216013275941a2a2af8b0a75caa94345dcf4c92b8d86fae` |

The logs included here record the exact too-large operation note and outcome; raw local run evidence and screenshots are private. GNOME and Plasma post-save label clipping is visible in the screenshots, not an exception or crash in the upload log. The previous nightly has no Too large to edit panel, so that defect is new, not a baseline. A wrong environment at Mint startup (stale systemd environment pointing at a nested display) was corrected by deriving the native Cinnamon display `:0`; the first attempt was preserved privately. GNOME's native save chooser takes a directory in the location field, not an absolute file path in its name field; navigated to the private scratch directory and saved with default filename.

## Pictures

| Desktop (before = nightly 2763822436b8 / tree 1ceab554f269; after = a5259f069f76 / tree e91eb2e337a4) | Before tray | After tray | Main dropdown | Too large panel | Short editor | Saved panel |
| --- | --- | --- | --- | --- | --- | --- |
| GNOME Wayland | [before](f44-tray-before.png) | [after](f44-tray-after.png) | [menu](f44-main-menu.png) | [panel](f44-too-large.png) | [editor](f44-short-editor.png) | [clipping](f44-saved-clipping.png) |
| Cinnamon X11 | [before](m74-tray-before.png) | [after](m74-tray-after.png) | [menu](m74-main-menu.png) | [panel](m74-too-large.png) | [editor](m74-short-editor.png) | [correct expansion](m74-saved-panel.png) |
| Plasma Wayland (k72) | [before](k72-tray-before.png) | [after](k72-tray-after.png) | [menu](k72-main-menu.png) | [panel](k72-too-large.png) | [editor](k72-short-editor.png) | [clipping](k72-saved-clipping.png) |

Additional default hotkeys witnesses: [GNOME](f44-hotkeys.png), [Cinnamon](m74-hotkeys.png).

## Cleanup

Original nightly package was reinstalled on f44 and m74 after previewing transactions (only putgd changed). f44 logged out/relogged via GDM autologin to load package extension v26 for the test and v25 for restoration; AppIndicator ACTIVE. Each lock cleanup check passed:
- aurora-amd: 03:41:49Z release (no installed package, matches acquire).
- f44: 03:56:15Z release (original RPM 26.1126.7275~nightly-1.fc44).
- m74: 03:56:18Z release (original DEB 26.1126.7275~nightly).
- k72: 04:01:38Z release (original DEB 26.1126.7275~nightly).

