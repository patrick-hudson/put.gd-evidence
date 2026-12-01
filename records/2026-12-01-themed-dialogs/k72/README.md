# k72: Kubuntu 26.04 Plasma Wayland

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
| 1 | Image editor discard confirm ("Discard edits and close?") | dark | [before](before/k72-before-dark-1-editor-discard.png) | [after](after/k72-after-dark-1-editor-discard.png) | [annotated](annotated/k72-after-dark-1-editor-discard-annotated.png) | [pair](pairs/k72-dark-1-editor-discard-before-after.png) |
| 1 | Image editor discard confirm ("Discard edits and close?") | light | [before](before/k72-before-light-1-editor-discard.png) | [after](after/k72-after-light-1-editor-discard.png) | [annotated](annotated/k72-after-light-1-editor-discard-annotated.png) | [pair](pairs/k72-light-1-editor-discard-before-after.png) |
| 2 | Recording review exit confirm ("Discard this recording and its edits?") | dark | [before](before/k72-before-dark-2-recording-discard.png) | [after](after/k72-after-dark-2-recording-discard.png) | [annotated](annotated/k72-after-dark-2-recording-discard-annotated.png) | [pair](pairs/k72-dark-2-recording-discard-before-after.png) |
| 2 | Recording review exit confirm ("Discard this recording and its edits?") | light | [before](before/k72-before-light-2-recording-discard.png) | [after](after/k72-after-light-2-recording-discard.png) | [annotated](annotated/k72-after-light-2-recording-discard-annotated.png) | [pair](pairs/k72-light-2-recording-discard-before-after.png) |
| 3 | History Forget key confirm | dark | [before](before/k72-before-dark-3-forget-key.png) | [after](after/k72-after-dark-3-forget-key.png) | [annotated](annotated/k72-after-dark-3-forget-key-annotated.png) | [pair](pairs/k72-dark-3-forget-key-before-after.png) |
| 3 | History Forget key confirm | light | [before](before/k72-before-light-3-forget-key.png) | [after](after/k72-after-light-3-forget-key.png) | [annotated](annotated/k72-after-light-3-forget-key-annotated.png) | [pair](pairs/k72-light-3-forget-key-before-after.png) |
| 4 | Error notice ("Error — put.gd") | dark | [before](before/k72-before-dark-4-error.png) | [after](after/k72-after-dark-4-error.png) | [annotated](annotated/k72-after-dark-4-error-annotated.png) | [pair](pairs/k72-dark-4-error-before-after.png) |
| 4 | Error notice ("Error — put.gd") | light | [before](before/k72-before-light-4-error.png) | [after](after/k72-after-light-4-error.png) | [annotated](annotated/k72-after-light-4-error-annotated.png) | [pair](pairs/k72-light-4-error-before-after.png) |
| 5 | Help dialog "How capture actions work" | dark | [before](before/k72-before-dark-5-help.png) | [after](after/k72-after-dark-5-help.png) | [annotated](annotated/k72-after-dark-5-help-annotated.png) | [pair](pairs/k72-dark-5-help-before-after.png) |
| 5 | Help dialog "How capture actions work" | light | [before](before/k72-before-light-5-help.png) | [after](after/k72-after-light-5-help.png) | [annotated](annotated/k72-after-light-5-help-annotated.png) | [pair](pairs/k72-light-5-help-before-after.png) |

All 10 after pictures were checked by eye for credentials, links and other windows before keeping. They show only the synthetic fixture (`PUTG…` is the fixture's fake key hint, `dummy` is typed test text), Konsole's synthetic moving-counter window and put.gd's own windows. The fresh profile has exactly one History row (the encrypted fixture upload).

## Checks on the after build

Centring offsets are dialog centre minus parent centre in pixels, from KWin's own window geometry (a KWin script reads `frameGeometry`).

| # | Check | Result on k72 (Plasma Wayland) |
| --- | --- | --- |
| 1 | Drag by the body, pressing on the message text | **Works.** On the Forget key dialog presses on the first text line, the second text line, the heading and the first line again each moved it by exactly +120,+80 (KWin geometry); on the error notice a press on the message moved it by -150,+60. No text was selected (`behaviour/k72-after-dark-3-forget-key-after-text-drag.png`, `behaviour/k72-after-dark-4-error-moved.png`). |
| 2 | Centring on the parent | **Yes, centred.** Offsets (dx, dy): Forget key 468x174 at 726,426 against the main window 240,73 1440x880: **(0, 0)**; error notice 468x130 at 726,448: **(0, 0)**; editor discard 275x136 at 822,445 against the editor window 478,158 964x710: **(-0.5, 0)**; recording discard 468x155 at 726,435 against the review window 240,63 1440x900: **(0, -0.5)**; help 568x858 at 676,84 against the main window: **(0, 0)**. Same as proof2. |
| 3 | Escape takes the safe choice | **Yes.** Escape closes the Forget key dialog; `keyForgotten` stays `None`; same on a second open. |
| 4 | Initial focus | **Cancel (the safe button).** Space right after the dialog opened closed it and `keyForgotten` stayed `None`. A first Tab then moved the focus ring to Forget key (`behaviour/k72-after-dark-3-forget-key-first-tab.png`); on open no focus ring is drawn (`behaviour/k72-after-dark-3-forget-key-focus-initial.png`). |
| 5 | Ctrl+C copies the message | **Yes.** After Ctrl+C `wl-paste` returned the whole Forget key heading and body, and for the error notice "Save or clear unfinished credentials in Destinations before taking a screen capture." (a sentinel put on the clipboard first was replaced). |
| 6 | Error notice shows the full message, wrapped | **Yes.** Two lines, nothing cut (`after/k72-after-dark-4-error.png`); no separate "Error" heading word, the heading is the message. |
| - | GNOME attaches the dialog to its parent | n/a (Plasma) |

## Parent dimming behind a modal dialog (asked about)

**The dimming is not new: the before build shows it too, and it is the same amount.** On the editor window with the discard confirm open, the mean brightness of a 40x200 px strip of the editor's own area, away from the dialog, is **58.8 with no dialog, 43.9 with the dialog open (-25 %) on the before build (nightly 26.1201.7650-nightly), and 58.8 and 43.9 again on the after build**; it returns to 58.8 after Keep editing on both. The before dialog is a Qt dialog in a KDE title bar, the after one is put.gd's card; the parent dims identically under either. KWin's `dialogparent` effect (Dim Parent Window of Dialogs) reports loaded (`org.kde.kwin.Effects.isEffectLoaded` returns true). Pictures: `behaviour/k72-before-dim-behind-dialog.png` (before build) and `behaviour/k72-after-dim-behind-dialog.png` (after build).

## Defects and notes

- No defect found on k72 on this build in the six checks.
- Dialog 2: a real window recording of a Konsole I opened (`putgd-proof-mover`), chosen in KDE's window picker (thumbnail clicked at 1137,352); the picker listed another Konsole (a btop window) that I did not choose, and no frame of it is kept. The review window's filmstrip shows the moving frames.
- A first attempt at dialog 2 hit the picker with a stale click position and left a recording preparing; I closed the picker, ended my test Konsole by PID and re-ran. A later wrapper run did not set the scheme name for its light pass, so I deleted all its shots and re-ran dark and light with the scheme named per pass. The pictures here are from that last clean run.

Cleanup: private resident stopped (`ui.quit`), fixture process killed by its PID, my test Konsole ended by PID, my runtime directory `/run/user/1000/dpafter3` removed, lease released with `--verified-clean` (the btop Konsole and the installed package were there before). Scratch stays on the builder under `~/work/dp3`.
