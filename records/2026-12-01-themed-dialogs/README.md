# Themed dialogs: desktop proof for put.gd PR #2221

What was tested: put.gd's confirmations, error notice and help dialog drawn as put.gd's own frameless card instead of stock desktop-framed Qt dialogs (patrick-hudson/put.gd-desktop#2221). Five dialogs were photographed in dark and light on three physical desktops, before and after:

1. the image editor's Discard edits confirmation;
2. the recording review's Discard recording confirmation, which appears when the review window closes without uploading;
3. History's Forget key confirmation, on an encrypted upload to a local S3 fixture;
4. the error notice;
5. the "How capture actions work" help.

Builds:
- **Before:** nightly AppImage `26.1201.7650-nightly`, checked against SHA256SUMS.
- **After:** the `release-appimage` artifact of CI run 46673775720 for PR head `e3ba03ba39463418a99d14038e52c1095ca4d98d`. It reports `26.1201.7668-dev+g487403e652a7`, which is GitHub's merge commit of that head. Its sha256 is `2b152929c9bf5c090504741d805f8d55774732dcafaf6f9d15a88fa39d4b9a83`.

Each run used a fresh private profile on f44 (Fedora 44 GNOME Wayland), k72 (Kubuntu 26.04 Plasma Wayland) and m74 (Linux Mint 22.3 Cinnamon X11), each under its desktop lock.

Folders per desktop:
- `pairs/`: before beside annotated after, with a caption.
- `annotated/`: the after pictures, marked up with put.gd's own editor.
- `behaviour/`: focus and dimming checks.
- `README.md`: the desktop's checks.

Results on the after build:
- **Dragging:** the card moves by its body, text included, on all three desktops.
- **Keyboard:** Escape takes the safe choice, the safe button has the initial focus, and Ctrl+C copies the whole message.
- **Error notice:** the full message wraps.
- **Centring:** on k72 and m74 each dialog opens centred on its parent, within 1 px. On f44, GNOME places four of the five dialogs 96–125 px above centre while centring them horizontally. That is the compositor's placement, left as a follow-up.
- **GNOME attachment:** dialogs are not attached to their parent, as put.gd intends (#1241).
