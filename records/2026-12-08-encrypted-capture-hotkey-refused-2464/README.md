# Encrypted capture hotkey refused before capturing on Catbox (#2464)

What was tested: with Catbox as the capture destination (it can never make encrypted links) and **Capture region (encrypted)** bound to Ctrl+Alt+Shift+Y, the key was pressed through the host's own VNC server, so KWin delivered it to put.gd's KGlobalAccel binding like a real key press.

Host: aurora-amd, Aurora (Fedora 45), Plasma 6.8.2 on Wayland, 1920x1080. A private dev resident (its own XDG config, data, state and cache folders) ran from a scratch build in the putgd-build toolbox, with a temporary KWin ScreenShot2 desktop entry for that executable so the "before" capture could run. The entry was removed afterwards.

Builds (version reads 0.0.0-dev.unknown because the scratch tree has no .git):
- Before: put.gd-desktop nightly `ac785af31` source for `src/app/OperationService.cpp`, every other file from the fix branch. Resident sha256 `4a691e4514a5d98b…`.
- After: branch `fix/encrypted-capture-refused-before-capture` at `db1fc089d` (the fix; the later commit there changes only a test). Resident sha256 `438928a993e5aef3…`.

Results:
- `before-hotkey-captures-then-fails.png`: the region selector opens ("Drag to select · Esc to cancel"). After a region is dragged, the log shows "Upload not encrypted, so not sent" (encrypt_unavailable), the notice is "Finished with errors" with Save diagnostics, and History has one failed row (history.list total 0 → 1).
- `after-hotkey-refused-before-capture.png`: no selector. The resident logs "Action rejected: encrypt_unavailable", then "Upload refused by a destination rule". The notice is "Upload didn't start" at normal urgency: "Catbox serves HTML files as plain text, so an encrypted page can't open there. Or upload it without encryption." History stays empty (total 0 → 0), and no operation ran.

Branch head when published: `9d444cb9334c900914ff18df56c090f0b0bf91ee`.
