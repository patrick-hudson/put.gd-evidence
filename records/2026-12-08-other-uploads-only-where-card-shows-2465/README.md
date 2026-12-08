# Other uploads followed only where the card shows (#2465)

What was tested: the new FileUploadsContract::otherUploadsOnlyWhereTheCardShows case. A Catbox-like destination that takes every file type, with an otherUploads link written into its settings, must not route encrypted uploads or albums to the link, must not report the link, and must refuse an encrypted request with its own reason. A destination that took only images and was then switched to take any file (a custom uploader's Accepts) follows its link before the switch and not after.

Host: f44 (Fedora 44), scratch dev build of put.gd-desktop branch fix/other-uploads-only-where-card-shows at 14bab843a.

Results (test-before-after.png):
- With the new rule in FileUploads::otherUploads disabled (a mutation of the branch), the test fails at test_file_uploads.cpp:657: the hidden link is still returned.
- With the branch as pushed, the test passes, and encrypted_uploads_integration, file_uploads and operations_contract pass (3 of 3). All six CI contract groups also passed there.
