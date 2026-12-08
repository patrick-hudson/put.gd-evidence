# Remove destination dialog names Destinations, not Settings (#2420)

PR #2421 rewords put.gd messages that sent people to "Settings → Destinations". The main window has separate History, Destinations and Settings tabs, and destinations live on the Destinations tab.

`remove-destination-dialog.png` puts the two renders of the `confirm-remove-destination` UI catalog state side by side:

- **Before:** nightly `ffea9ac18`, from that commit's CI `ui-catalog` artifact (run 48060817872, Ubuntu 26.04, offscreen, dark). The title reads 'Remove "Project archive" from Settings?'.
- **After:** PR #2421 at `b24407d54`, built with the dev preset on aurora-amd (putgd-build toolbox, Qt 6.11.2) and rendered with `QT_QPA_PLATFORM=offscreen putgd-ui-catalog`. The title reads 'Remove "Project archive" from Destinations?'. Later commits on the PR leave this dialog unchanged.

The dialog's second line counts History items from the catalog's synthetic data. It differs between the sharded CI render and this single run, and the PR doesn't touch it.

The same build passed 14 ctest suites, including `encrypted_uploads_integration`, which checks the reworded encrypted-page messages ("Select Test upload and link in Destinations → <destination name>").
