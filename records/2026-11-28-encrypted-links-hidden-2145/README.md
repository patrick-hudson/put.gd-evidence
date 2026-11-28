# Encrypted links hidden where the destination can't encrypt (#2145)

What was tested: Settings → Destinations of a put.gd dev build from put.gd-desktop commit
`413f22de3` (branch `fix/2145-hide-encrypted-links-unsupported`; the tree was synced without
`.git`, so the window reads `0.0.0-dev.unknown`). A private resident ran on Aurora (aurora-amd,
Fedora 45 Toolbx `putgd-build`) on its own Xvfb display with private XDG folders, holding two
destinations: the development S3 profile (labelled "Team bucket") and a Proton Drive destination.
Both views were opened with `putgd-cli` (`ui.show destinations`, `ui.encryptedLinks`).

Results:

- `s3-encrypted-links-card.png`: the S3 destination, scrolled by `ui.encryptedLinks show` to its
  Encrypted links card, which is shown as before with Test upload and link.
- `proton-drive-no-encrypted-links-card.png`: the Proton Drive destination. The page ends after
  Links; there is no Encrypted links card.
- `s3-card.inspect.json` and `proton-no-card.inspect.json`: `ui.encryptedLinks inspect` for each.
  Proton Drive answers `shown: false`, `available: false` and the reason "Proton Drive already
  encrypts files end to end."; S3 answers `shown: true`.
- `proton-show.json`: `ui.encryptedLinks show` for the Proton Drive destination answers
  `encrypt_unavailable` with that reason and opens nothing.

The offscreen suites (`gui_settings_*`, editor, review, tray, `encrypted_uploads_integration`,
`recording_service_integration`) passed on the same host for the same tree.
