# Refusals before sending are not failures (#2427-#2430)

Real-desktop check on aurora-amd (Aurora Fedora 45, Plasma Wayland), 2026-12-08 15:27-15:41 UTC, under the
aurora-amd desktop lock. A private resident of a dev build of branch fix/refusals-not-failures ran in the
desktop session with its own XDG folders; its only destination was an imported custom uploader posting to a
loopback receiver on 127.0.0.1 (synthetic files only). Frames are full-screen Spectacle captures.

Build: frames 1, 3 and 4 from put.gd-desktop 2ee292ea02413241f59b00e237ddd45fca338a41; frame 7 from 503ffe0aa0d8342e046e3526bb9794177b9c9a01 (the reworded missing-file message).

- 2429-clipboard-missing.png (frames/1): Upload clipboard of a copied file deleted since it was copied. Notice
  "Upload didn't start" in normal urgency (no critical bar, no Save diagnostics); History row "Copied file ·
  Didn't start" with the reason and next step.
- 2430-selection-history.png (frames/7): upload.files with the file manager's installation for a file that's
  gone. The resident posts the same calm notice, and History keeps a "Selected file · Didn't start" row; its
  details say why and what to do, with no Retry and no Save diagnostics. Failed uploads stays empty.
- 2428-partial.png (frames/3, frames/4): Largest file limit set to 1 MB. Three selected files with one of 3 MB:
  "2 of 3 files uploaded", the left-out file named once. A copied list of two: "1 of 2 files uploaded".

Result: pass.
