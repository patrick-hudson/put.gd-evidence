# GNOME check (f44)

- **Host:** f44, Fedora 44, GNOME Wayland at scale 1, with the AppIndicator tray extension
  ACTIVE (the put.gd tray icon is in the top bar of both frames).
- **Before:** the installed RPM `26.1126.7275~nightly`.
- **After:** the PR's CI RPM `putgd-26.1129.7407~dev+ge94f670f5f35-1.fc44` (gitCommit
  `e94f670f5f35`, the CI merge commit of PR head `c8be349068dd`). The RPM was unpacked with
  `rpm2cpio` into a scratch folder and run from there, not installed.
- **Run:** each build ran as a private resident on the real session, Settings → General was
  opened with `putgd-cli ui.show`, and the frame came from the host's wall VNC (port 5901) using
  `capture-gnome.sh`. `diagnostics` reported the two versions above.
- **Files:** `gnome-corners-light.png` holds 18 logical px crops of the card, button, combo box
  and checkbox corners, before and after, scaled with nearest neighbour.
- **Scheme:** the switch to `prefer-dark` did not reach the app during this short run, so both
  frames are light. The dark scheme is covered by the k72 frames in this record.
