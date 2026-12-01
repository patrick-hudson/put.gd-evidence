# f44: Fedora 44 GNOME Wayland

Final re-shoot of the PR #2221 themed dialogs on head e3ba03ba39463418a99d14038e52c1095ca4d98d. Nothing here is published to put.gd-evidence.

- **Before build** (kept from the first proof run, unchanged): nightly AppImage `v26.1201.7650-nightly`, `putgd-cli 26.1201.7650-nightly`.
- **After build:** `release-appimage` of CI run 46673775720 (workflow `CI`, branch `fix/themed-dialogs`, head e3ba03ba39463418a99d14038e52c1095ca4d98d, conclusion success), `putgd-cli 26.1201.7668-dev+g487403e652a7` (build commit 487403e652a7 is GitHub's merge of the PR head e3ba03b with base 5d8be87), AppImage sha256 `2b152929c9bf5c090504741d805f8d55774732dcafaf6f9d15a88fa39d4b9a83`.
- Run as a private resident with a fresh profile (own XDG dirs under `~/work/dp3/after`, runtime dir `/run/user/1000/dpafter3`), driven with the resident socket plus input through the wall VNC; the scheme is set with `settings.patch preferences.appearance.theme`.
- S3 destination: the local fixture `tests/fixtures/s3_server.py`, Encrypted links on, upload with `encrypt` true. No cloud credentials used.
- Captions read: "AFTER: PR #2221 AppImage, putgd-cli 26.1201.7668-dev+g487403e652a7 (PR head e3ba03b)".

## Pictures

`before/` and `after/` are raw crops, `annotated/` are the after pictures marked with put.gd's own editor (red box + label), `pairs/` put before and annotated-after side by side with the caption (desktop, scheme, both versions) printed on top, `behaviour/` holds the evidence pictures for the checks.

| # | Dialog | Scheme | Before | After | Annotated after | Pair |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Image editor discard confirm ("Discard edits and close?") | dark | [before](before/f44-before-dark-1-editor-discard.png) | [after](after/f44-after-dark-1-editor-discard.png) | [annotated](annotated/f44-after-dark-1-editor-discard-annotated.png) | [pair](pairs/f44-dark-1-editor-discard-before-after.png) |
| 1 | Image editor discard confirm ("Discard edits and close?") | light | [before](before/f44-before-light-1-editor-discard.png) | [after](after/f44-after-light-1-editor-discard.png) | [annotated](annotated/f44-after-light-1-editor-discard-annotated.png) | [pair](pairs/f44-light-1-editor-discard-before-after.png) |
| 2 | Recording review exit confirm ("Discard this recording and its edits?") | dark | [before](before/f44-before-dark-2-recording-discard.png) | [after](after/f44-after-dark-2-recording-discard.png) | [annotated](annotated/f44-after-dark-2-recording-discard-annotated.png) | [pair](pairs/f44-dark-2-recording-discard-before-after.png) |
| 2 | Recording review exit confirm ("Discard this recording and its edits?") | light | [before](before/f44-before-light-2-recording-discard.png) | [after](after/f44-after-light-2-recording-discard.png) | [annotated](annotated/f44-after-light-2-recording-discard-annotated.png) | [pair](pairs/f44-light-2-recording-discard-before-after.png) |
| 3 | History Forget key confirm | dark | [before](before/f44-before-dark-3-forget-key.png) | [after](after/f44-after-dark-3-forget-key.png) | [annotated](annotated/f44-after-dark-3-forget-key-annotated.png) | [pair](pairs/f44-dark-3-forget-key-before-after.png) |
| 3 | History Forget key confirm | light | [before](before/f44-before-light-3-forget-key.png) | [after](after/f44-after-light-3-forget-key.png) | [annotated](annotated/f44-after-light-3-forget-key-annotated.png) | [pair](pairs/f44-light-3-forget-key-before-after.png) |
| 4 | Error notice ("Error — put.gd") | dark | [before](before/f44-before-dark-4-error.png) | [after](after/f44-after-dark-4-error.png) | [annotated](annotated/f44-after-dark-4-error-annotated.png) | [pair](pairs/f44-dark-4-error-before-after.png) |
| 4 | Error notice ("Error — put.gd") | light | [before](before/f44-before-light-4-error.png) | [after](after/f44-after-light-4-error.png) | [annotated](annotated/f44-after-light-4-error-annotated.png) | [pair](pairs/f44-light-4-error-before-after.png) |
| 5 | Help dialog "How capture actions work" | dark | [before](before/f44-before-dark-5-help.png) | [after](after/f44-after-dark-5-help.png) | [annotated](annotated/f44-after-dark-5-help-annotated.png) | [pair](pairs/f44-dark-5-help-before-after.png) |
| 5 | Help dialog "How capture actions work" | light | [before](before/f44-before-light-5-help.png) | [after](after/f44-after-light-5-help.png) | [annotated](annotated/f44-after-light-5-help-annotated.png) | [pair](pairs/f44-light-5-help-before-after.png) |

All 10 after pictures were checked by eye for credentials, links and other windows before keeping. They show only the synthetic fixture (`PUTG…` is the fixture's fake key hint, `dummy` is typed test text), the desktop wallpaper and put.gd's own windows. The fresh profile has exactly one History row (the encrypted fixture upload); no failed capture row was created.

## Checks on the after build

Centring offsets are dialog centre minus parent centre, in pixels (positive = right/down), measured from the screen the same way as proof2 (frame difference over the loopback VNC, card rectangle only).

| # | Check | Result on f44 (GNOME Wayland) |
| --- | --- | --- |
| 1 | Drag by the body, pressing on the message text | **Works.** On the Forget key dialog a press on the first text line, the second text line, the heading and the first line again each moved the card by exactly +120,+80 (four presses, measured from the screen). On the error notice a press on the message moved it by -150,+60 (`behaviour/f44-after-dark-4-error-moved.png`). No text was selected (`behaviour/f44-after-dark-3-forget-key-after-text-drag.png`). |
| 2 | Centring on the parent | **Horizontally yes, vertically NO. The fix did not change GNOME.** Offsets (dx, dy): Forget key card 468x174 at screen 726,351 against the main window 240,116 1440x880: **(0, -118)**; error notice **(0, -125)** (card 468x130 at 726,366); editor discard 275x136 at 823,392 against the editor window 478,201 964x710: **(+0.5, -96)**; recording discard 468x155 at 726,354 against the review window 240,106 1440x900: **(0, -124.5)**; help 568x858 at 676,123 against the main window: **(0, -4)** (it is nearly as tall as the window). proof2 on c5d9369 measured (0,-118), about (+6,-125), (+0.5,-98), (0,-124.5), (0,-4): the same positions to within 2 px. |
| 3 | Escape takes the safe choice | **Yes.** Escape closes the Forget key dialog; `keyForgotten` stays `None`. |
| 4 | Initial focus | **Cancel (the safe button).** Space right after the dialog opened closed it and `keyForgotten` stayed `None`. A first Tab then put the focus ring on Forget key (`behaviour/f44-after-dark-3-forget-key-first-tab.png`). On open no focus ring is drawn on Cancel (`behaviour/f44-after-dark-3-forget-key-focus-initial.png`). |
| 5 | Ctrl+C copies the message | **Yes.** After Ctrl+C `wl-paste` returned the whole message: Forget key heading plus body, error notice "Save or clear unfinished credentials in Destinations before taking a screen capture." (a sentinel put on the clipboard first was replaced both times). |
| 6 | Error notice shows the full message, wrapped | **Yes.** Two lines, nothing cut (`after/f44-after-dark-4-error.png`). The card has no separate "Error" heading word; the heading is the message. |
| - | GNOME attaches the dialog to its parent | **No.** Dragging the dialog changed only the dialog's own rectangle; the main window did not move. |

## Defects and notes

- **Defect (still present on e3ba03b): on GNOME Wayland every dialog opens above the parent's centre**, by 96 to 125 px for the four small dialogs (check 2). Horizontally it is centred. Pictures: every `after/f44-after-*` of dialogs 1 to 4; `behaviour/f44-after-dark-3-forget-key-focus-initial.png` shows the Forget key card in the upper half of the History window. The compositor places the window on Wayland, and the app's own re-centre runs only on X11. The numbers do not fit a single size at placement: the card's top edge sits 205 px (Forget key), 190 (error), 164 (editor) and 202 (recording) above the parent's vertical centre, i.e. each looks centred as though it were roughly 410, 380, 328 and 404 px tall when placed (174, 130, 136, 155 final), which suggests GNOME placed it before its final size; I did not test that further.
- **Dialog 2 is a monitor recording, not a window recording.** The window target is still refused (`helper_outdated`: loaded GNOME Shell extension 25, packaged 27; a re-login would load the installed version again). I recorded the whole monitor with a large `xterm` (24 pt, counter, growing bar and clock changing every 0.1 s) in front; the review preview shows it (frame 000077 / clock in the pictures) and the filmstrip shows the bar at different lengths. The xterm needed the Xwayland auth file from the running Xwayland, no change to the desktop.
- An installed put.gd UI window (the package's own, version 26.1126.7275-nightly, started by gnome-shell, not mine) was open on screen when I started and showed through behind my windows; I closed that window with its close button before shooting. Its resident `/usr/bin/putgd` (pid 387858) was left alone; the lock release names it `--not-mine`.

Cleanup: private resident stopped (`ui.quit`), fixture process killed by its PID (390508), my runtime directory `/run/user/1000/dpafter3` removed, the offscreen annotation resident's own session `dpann` left (a private dbus session scratch under /run/user, quit with `ui.quit`). Lease released with `--verified-clean`. Scratch stays on the builder under `~/work/dp3` (profile, fixture log, frames).
