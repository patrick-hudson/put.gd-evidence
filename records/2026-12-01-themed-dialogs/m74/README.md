# m74: Linux Mint 22.3 Cinnamon X11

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
| 1 | Image editor discard confirm ("Discard edits and close?") | dark | [before](before/m74-before-dark-1-editor-discard.png) | [after](after/m74-after-dark-1-editor-discard.png) | [annotated](annotated/m74-after-dark-1-editor-discard-annotated.png) | [pair](pairs/m74-dark-1-editor-discard-before-after.png) |
| 1 | Image editor discard confirm ("Discard edits and close?") | light | [before](before/m74-before-light-1-editor-discard.png) | [after](after/m74-after-light-1-editor-discard.png) | [annotated](annotated/m74-after-light-1-editor-discard-annotated.png) | [pair](pairs/m74-light-1-editor-discard-before-after.png) |
| 2 | Recording review exit confirm ("Discard this recording and its edits?") | dark | [before](before/m74-before-dark-2-recording-discard.png) | [after](after/m74-after-dark-2-recording-discard.png) | [annotated](annotated/m74-after-dark-2-recording-discard-annotated.png) | [pair](pairs/m74-dark-2-recording-discard-before-after.png) |
| 2 | Recording review exit confirm ("Discard this recording and its edits?") | light | [before](before/m74-before-light-2-recording-discard.png) | [after](after/m74-after-light-2-recording-discard.png) | [annotated](annotated/m74-after-light-2-recording-discard-annotated.png) | [pair](pairs/m74-light-2-recording-discard-before-after.png) |
| 3 | History Forget key confirm | dark | [before](before/m74-before-dark-3-forget-key.png) | [after](after/m74-after-dark-3-forget-key.png) | [annotated](annotated/m74-after-dark-3-forget-key-annotated.png) | [pair](pairs/m74-dark-3-forget-key-before-after.png) |
| 3 | History Forget key confirm | light | [before](before/m74-before-light-3-forget-key.png) | [after](after/m74-after-light-3-forget-key.png) | [annotated](annotated/m74-after-light-3-forget-key-annotated.png) | [pair](pairs/m74-light-3-forget-key-before-after.png) |
| 4 | Error notice ("Error — put.gd") | dark | [before](before/m74-before-dark-4-error.png) | [after](after/m74-after-dark-4-error.png) | [annotated](annotated/m74-after-dark-4-error-annotated.png) | [pair](pairs/m74-dark-4-error-before-after.png) |
| 4 | Error notice ("Error — put.gd") | light | [before](before/m74-before-light-4-error.png) | [after](after/m74-after-light-4-error.png) | [annotated](annotated/m74-after-light-4-error-annotated.png) | [pair](pairs/m74-light-4-error-before-after.png) |
| 5 | Help dialog "How capture actions work" | dark | [before](before/m74-before-dark-5-help.png) | [after](after/m74-after-dark-5-help.png) | [annotated](annotated/m74-after-dark-5-help-annotated.png) | [pair](pairs/m74-dark-5-help-before-after.png) |
| 5 | Help dialog "How capture actions work" | light | [before](before/m74-before-light-5-help.png) | [after](after/m74-after-light-5-help.png) | [annotated](annotated/m74-after-light-5-help-annotated.png) | [pair](pairs/m74-light-5-help-before-after.png) |

All 10 after pictures were checked by eye for credentials, links and other windows before keeping. They show only the synthetic fixture (`PUTG…` is the fixture's fake key hint, `dummy` is typed test text), the xterm's synthetic counter and put.gd's own windows. The fresh profile has exactly one History row (the encrypted fixture upload). The before pictures (kept from the first run) still show that run's extra "Region & edit capture / Edit failed" row in dialog 3; it is not part of the after set.

## Checks on the after build

Centring offsets are dialog centre minus parent centre in pixels, from `xwininfo` window rectangles (the dialog has no frame: `_MOTIF_WM_HINTS` decorations off, so its window is the card).

| # | Check | Result on m74 (Cinnamon X11) |
| --- | --- | --- |
| 1 | Drag by the body, pressing on the message text | **Works.** On the Forget key dialog presses on the first text line, the second text line, the heading and the first line again each moved it by exactly +120,+80; on the error notice a press on the message moved it by -150,+60. The main window did not move (still at 239,53). No text was selected (`behaviour/m74-after-dark-3-forget-key-after-text-drag.png`, `behaviour/m74-after-dark-4-error-moved.png`). |
| 2 | Centring on the parent | **Yes, within 1 px. The X11 defect from proof2 is fixed.** Offsets (dx, dy): Forget key 468x174 at 724,405 against the main window 239,53 1440x880: **(-1, -1)**; error notice 468x130 at 724,427: **(-1, -1)**; editor discard 275x136 at 821,395 against the editor window 477,109 964x710: **(-0.5, -1)**; recording discard 468x155 at 535,422 against the review window 50,50 1440x900: **(-1, -0.5)**; help 568x858 at 674,63 against the main window: **(-1, -1)**. proof2 on c5d9369 had (+56,+6), (-17,+10), (+12.5,+6), (+54,+6.5), (-55,+44). |
| 3 | Escape takes the safe choice | **Yes.** Escape closes the Forget key dialog; the history item's `keyForgotten` stays `None`. |
| 4 | Initial focus | **Cancel (the safe button).** Space right after the dialog opened closed it and `keyForgotten` stayed `None`. A first Tab then moved the focus ring to Forget key (`behaviour/m74-after-dark-3-forget-key-first-tab.png`). On open no focus ring is drawn on Cancel (`behaviour/m74-after-dark-3-forget-key-focus-initial.png`); the focus is there but not drawn. |
| 5 | Ctrl+C copies the message | **Yes.** After Ctrl+C `xclip -o -selection clipboard` returned the whole Forget key heading plus body, and for the error notice "Save or clear unfinished credentials in Destinations before taking a screen capture." (a sentinel put on the clipboard first was replaced both times). |
| 6 | Error notice shows the full message, wrapped | **Yes.** Two lines, nothing cut (`after/m74-after-dark-4-error.png`). The card has no separate "Error" heading word; the heading is the message. |
| - | GNOME attaches the dialog to its parent | n/a (X11) |

## Defects and notes

- No defect found on m74 on this build in the six checks. The 1 px offset above is the same on every dialog, so it is rounding in the rectangle readout rather than placement.
- Dialog 2 is a real MP4 window recording of an xterm I opened (window target, counter and clock change; frames 000030/000031 show in the pictures); the review window's filmstrip shows the changing frames.
- Dialog 3's crop shows the put.gd main window; dialogs 4 and 5 show Destinations behind the dialog.

Cleanup: private resident stopped (`ui.quit`), fixture process killed by its PID, my runtime directory `/run/user/1000/dpafter3` removed (including a `dconf/user` file inside it), the test xterm ended by the script, lease released with `--verified-clean`. Scratch stays on the builder under `~/work/dp3`. The lease had to wait for the automatic Tier 1 nightly check on m74 (about 30 minutes in the queue).
