# PR #2451 / issue #2449: withheld-link and deletion wording

Real-desktop check on physical m74: Linux Mint 22.3, Cinnamon 6.6.9, native X11, 2026-12-08. Candidate CI [run 48112630151](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48112630151), branch candidate/fix-2449, exact running commit `5d72a91b8c45828ac8bf532c5a78f98ad4154df5`. Package `putgd_26.1208.8326~dev+g5d72a91b8c45_amd64.deb`, from release-native-ubuntu24.04. No local build. The app's diagnostics confirmed the full commit and clean tree. All five native package jobs, Arch and AppImage jobs were successful before installation (receipt ci-jobs-before-install.json). AppImage source/SBOM follow-up jobs and non-package jobs were still running; this is not overall CI acceptance.

| Row | Result | Observed text and evidence |
| --- | --- | --- |
| Withheld link | PASS for corrected wording, with display caveat below | History row: `Link not given out (plain http)`. Details headline: `Uploaded · Link not given out (plain http)`. No `No share link requested` text appeared. [Annotated picture](withheld-link-annotated.png), [original](withheld-link.png). |
| Deletion message | PASS | Explicit reason for the skipped check; no blank parentheses or `the link returned ,`. [Annotated picture](deletion-message-annotated.png), [original](deletion-message.png), [exact CLI/history.detail text](history-detail-messages.json). |

## Exact deletion text

The server answered the deletion request (HTTP 200), and put.gd didn't check the link (it uses plain HTTP, which this destination does not allow), so put.gd can't confirm whether the file was deleted. Select Retry deletion, or check the file on the server.

This text is identical in delete.inspect's item error, history.detail's remoteError, and the visible History details. Deletion state completed, item status unknown, deletion request HTTP 200, link check blocked because plain HTTP is disallowed. The receiver marked all three files deleted (connection-test file, encrypted-link-test page, actual encrypted upload). Independent loopback GET for the actual uploaded ciphertext returned 404. put.gd correctly did not claim remote verification.

## Fixture and procedure

Reused the approach in [the #2436 proof](https://github.com/patrick-hudson/put.gd-evidence/tree/3f612abc9db888343a8c0891948a8453225ea692/records/2026-12-08-encrypted-link-https-2436): tests/fixtures/http_uploader_server.py on literal loopback, with a small wrapper switching only the returned file URL to `http://files.example.invalid/f/<synthetic-id>/synthetic.html`. No public host, account, or real payload. The imported custom uploader used multipart POST, responseUrl `{json:files[0].url}`, deletionUrl `{json:files[0].delete}`, session credential mode with no credentials, allowInsecureHttp false, Encrypted links on. Test first passed against loopback HTTP (including encrypted-link check and cleanup), then the wrapper switched the upload response. Explicit upload.files encryption produced a 73525-byte HTML encrypted file from 2880 synthetic bytes. Link was empty, key forgotten. Only the exact prepared History ID `6ff8f27f-46f5-40e9-9d8d-dc145ac4e431` was acknowledged for deletion.

The desktop remained visible on the m74 wall tile. A private profile under /tmp/w2449 isolated config/history/cache/runtime. The session socket /tmp/w2449/r/putgd/session.sock was checked before launch: 31 UTF-8 bytes, below 107. Desktop resource lock wording-2449 held 17:08:27Z–17:11:52Z; no quiet lease. Both annotations were drawn using this CI package's own editor through editor.open, editor.apply (red rectangle/text/arrow), editor.saveCopy, editor.cancel. They were visually inspected after export.

## Display caveat and incidental attempts

The task requested a literal separate `Link: Not given out (plain http)` row. This layout suppresses the duplicate Link label/value because its details headline already says `Uploaded · Link not given out (plain http)`. The picture calls out that visible headline; it is not evidence of a separately rendered `Link:` label. This wording check passes, but a strict requirement for that separate label is not demonstrated. No source or stored History state was changed to force it.

An initial settings.patch copied captureDefaults from the earlier proof's setup record; this build rejected it with config_invalid at /captureDefaults. Retried without that unsupported optional field; explicit profileId and encrypt were passed to upload.files. Two optional AT-SPI inspections failed to connect to m74's accessibility bus; neither is counted as evidence. Visible pictures and production CLI replies are the witnesses. An unrelated Imgur catalog process appeared during preparation and exited before acquisition; no unrelated process was stopped.

## Cleanup

Original package `26.1207.8148~nightly` restored from its exact cached DEB. Resident quit, editor operations cancelled after Save a copy, fixture stopped, both recorded PIDs verified gone, /tmp/w2449 removed. The lock cleanup inventory passed and released the desktop, preserving pre-existing shared SSH work. See cleanup.txt and lock-release.txt. No put.gd source edits or push to put.gd-desktop.
