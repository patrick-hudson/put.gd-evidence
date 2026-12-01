# Copy image from region: physical-desktop clipboard persistence (#2178)

Tested on 2026-12-01 UTC (November 30 local time) for PR #2185, requested head `f5caa96422cecb749259c7e6d790b03bd039a5e4`. GitHub CI [run 46560550639](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46560550639) identifies that head. Its PR merge-ref artifacts actually report clean build commit `bcf9289c749291b19752dfddbf8374aea5ccbb96`, tree `a6d970af3cb71f801d896b965ddd1a7c4b4a1885`. Git verified that merge commit has parents `d9a09a070e623d5c6c902571c101bd91607a7a5a` and the exact requested head. The native package jobs succeeded; no nightly workflow was dispatched.

## Procedure

- Lease each physical desktop under owner `copyimage-2185`, session `codex-copyimage-2185`. Install the CI-native package from its checked artifact; start the installed resident on the live desktop with isolated configuration/data/cache/state and the desktop session bus. Check the runtime session and input sockets (33 and 39 UTF-8 bytes).
- Fresh profile, no destination, Keep a local copy off, notifications on. Set the archive root to a new empty directory. No credentials, configured upload destinations or actual uploads. Use a synthetic four-color chart in an independent maximized Firefox profile; source fills the desktop behind the app so screenshots contain only test content and lab chrome.
- Select the actual tray row with hardware-equivalent input via `host_input.py`, or press the real bound global hotkey. Drag the specified rectangle. Get the operation ID from the isolated resident's accepted-operation log, then wait for `operation.inspect` to return `completed` and `copied`. Wait at least another 10.5 seconds, switch away from the source to a second Firefox tab with an empty contenteditable field, click it, and press Ctrl+V. Firefox's normal paste implementation inserts the image; the page only reports its natural dimensions (does not manufacture image data). Screenshots visibly show the chart inserted.
- An independent `wl-paste` or `xclip` client lists clipboard targets and reads `image/png`. Compare IHDR width/height and bytes against the operation reply; compare the PNG pixels against the exact synthetic source screenshot crop. History list before and after and archive directory inventory prove no new records/files. Test artifacts written by the witness are separate from the archive. Record success notifications. Test normal Capture region's `output_required` refusal as a contrast.
- Annotations are made through the packaged put.gd editor (`editor.open`, `editor.apply`, `editor.saveCopy`, `editor.cancel`) in a headless private resident. The annotation runtime socket path was 59 bytes. Raw images preserved unchanged.

## Package identity

| Host/profile | CI artifact and installed package | SHA-256 |
|---|---|---|
| k72 · Kubuntu 26.04.1 LTS, Plasma 6.6.6 Wayland | release-native-ubuntu26.04 / `putgd_26.1201.7515~dev+gbcf9289c7492_amd64.deb` | `0968a1b412a5d071aa778d9d79a306ab405548b951fda1180ac56d111a787e5b` |
| f44 · Fedora Linux 44, GNOME Shell 50.6 Wayland | release-native-fedora44 / `putgd-26.1201.7515~dev+gbcf9289c7492-1.fc44.x86_64.rpm` | `81254a0d8f1cb76ef02434dcf6d1afd94831fc24fb3def7a625141fa03404522` |
| m74 · Linux Mint 22.3, Cinnamon 6.6.9 X11 | release-native-ubuntu24.04 / `putgd_26.1201.7515~dev+gbcf9289c7492_amd64.deb` | `d8fb80e0ec3d72bdf05a42f3da260beec28c1f4ff4923e9b91acaf2d2955316e` |

Installed build version on all three hosts: `26.1201.7515-dev+gbcf9289c7492` (package `26.1201.7515~dev+gbcf9289c7492`). See per-host build receipts.

## Results

| Desktop | Entry point | Pasted after end? | Notes |
|---|---|---|---|
| Plasma Wayland k72 | Actual tray row | PASS | Ctrl+V 12.50 seconds after completion; Firefox visible 650×360, independently read PNG 650×360 / 12,487 bytes, all 234,000 pixels identical to source. |
| Plasma Wayland k72 | Main Capture region ▾ | Operation and PNG PASS; paste not independently distinguishable | Real row click; completed/copied 650×360, PNG after 12.5 s identical to source. Paste tab still contained the preceding tray image so visual witness is not independent; do not count this as a standalone paste pass. |
| GNOME Wayland f44 | Actual tray row | PASS | Independently read PNG 650×360 / 11,145 bytes after 12.44 s; first scripted Ctrl+2 did not switch Firefox tabs. Clicked second tab and pressed Ctrl+V later, visible chart 650×360. |
| GNOME Wayland f44 | Ctrl+Alt+Shift+I hotkey | PASS | Actual binding reported active; Ctrl+V after 12.49 s, fresh paste target, PNG 650×360 / 11,145 bytes. Both GNOME PNGs match 234,000 source pixels exactly. |
| Cinnamon X11 m74 | Actual tray row | PASS | Ctrl+V after 12.51 seconds, Firefox visible 650×360. xclip offered TARGETS, TIMESTAMP and image/png; PNG 650×360 / 11,239 bytes, all 234,000 pixels identical to source. |

Every completed copy operation measured on all three desktops had zero History entries and no archive file. A real success notification appeared on all three desktops, including GNOME’s notification center expanded to show the full wording and Cinnamon’s toast. On f44, after exact package installation and one GDM re-login, Shell extension `putgd@put.gd` v26 was Enabled/ACTIVE and the AppIndicator tray host `appindicatorsupport@rgcjonas.gmail.com` was Enabled/ACTIVE.

## Visual evidence

- Contrast: [ordinary Capture region refusal](annotated/before-no-output.png) and [CLI output_required](k72/region-refusal.json).
- The [tray row](annotated/plasma-tray.png) and [main menu entry](annotated/main-menu.png); the latter also shows 0 History items.
- [Plasma Firefox paste](annotated/plasma-paste.png), [GNOME hotkey Firefox paste](annotated/gnome-hotkey-paste.png), [GNOME tray](annotated/gnome-tray.png), [GNOME success notification](annotated/gnome-notification.png), [Cinnamon tray](annotated/cinnamon-tray.png), [Cinnamon paste](annotated/cinnamon-paste.png), [Cinnamon main menu](annotated/cinnamon-main-menu.png), and [Cinnamon success notification](annotated/cinnamon-notification.png).

## Harness corrections and cleanup

The initial browser window was not maximized; those frames were kept on the builder and never exported. Focused the synthetic browser then used desktop maximize shortcuts. The first GNOME tray click was actually accepted, but the harness incorrectly used `operation.recent` (route-free operations are not added to normal activity). Looked up the accepted operation ID from the private resident log and resumed that exact selector; no second operation was used. The first Ctrl+2 tab-switch did not select the paste tab, so the unchanged source frame is preserved and the later direct tab click + Ctrl+V is the valid witness. The hotkey selector frame had zero exact-color token pixels (dimmed); it was not exported. No product defect was observed in either case.

All three desktops had nightly 26.1126.7275 installed before acquire; restored it by downgrade after quitting the resident and terminating only owned processes. DNF warned that an existing pending offline transaction would be invalidated; the read transaction installed/downgraded only putgd. f44 re-logged in after restoration and verified the previous GNOME extension v25 and AppIndicator ACTIVE. Cleanup receipts show no new items, and the locks released cleanly. No other sessions' projects were changed.

The Cinnamon run waited until the preceding live lease was released; no override or break was used. The required tray and Wayland hotkey routes have all passed. The CLI copyimage invocation was not a separate graphical route in this campaign; operation.inspect and history.list were exercised for each copy. The main menu was visually inspected on both Plasma and Cinnamon and invoked on Plasma.
