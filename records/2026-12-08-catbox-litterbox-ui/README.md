# Catbox and Litterbox destinations and upload limits before Upload (put.gd-desktop #2399)

Offscreen renders of the real windows in Dark and Light, with synthetic data only (no real
userhash, no requests to catbox.moe or litterbox.catbox.moe).

- `add-destination-menu-*`: Add destination with the new **Public file hosts** group after the user's own storage.
- `settings-catbox-*`: a new Catbox destination, anonymous, with its disclosure and the connection test in the Uploads card.
- `settings-catbox-userhash-*`: uploads with a userhash; Credentials shows the masked Userhash row.
- `settings-litterbox-*`: Litterbox with its disclosure and the Delete after choice (24 hours default).
- `review-upload-limit-*`: the recording review when the clip may be over Catbox's 200 MB limit, offering Upload to Litterbox instead.
- `review-upload-limit-none-*`: an exact size over the limit with no destination that takes it; Upload is off.

Sources: the Settings shots come from a temporary grab in `test_gui_settings_destinations` on builder k72
(Kubuntu 26.04, Qt offscreen) at put.gd-desktop branch `feat/catbox-litterbox` (46f42240e plus
the panel fix); the review shots are `putgd-ui-catalog` captures `43-review-upload-limit` and
`43b-review-upload-limit-none` from the same branch on k72.
