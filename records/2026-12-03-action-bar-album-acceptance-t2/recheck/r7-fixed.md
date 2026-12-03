# R7 fixed-head retest — 2026-12-03 UTC

**PASS** on physical Mint 22.3 Cinnamon 6.6.9 X11 (m74) using exact CI artifact from run 47032405962, whose CI summary passed.

- Commit c91406584b61786715e1a5d18f3a823dc67996d2; tree 2ae2dc33b4de00379818afcce207e2b0540468a4.
- DEB putgd_26.1203.8001~dev+gc91406584b61_amd64.deb, SHA-256 cf811fc21bdfce9ab379d40d26ba0cb2ae5d9165bb008d8ff84c8364ad6bdc4a (download and host copy both match).
- Running `putgd-cli diagnostics` build reports the exact commit and tree above, dirty:false, version 26.1203.8001-dev+gc91406584b61.
- Native XApp tray opened with repo tray_pixels match score .9647, runner-up .4784. [Idle frame](r7-fixed-idle.png) shows matching upload glyph for Upload files…, stacked pages for Make an album and picture glyph for Make an album from images….
- Same no-credentials presentation fixture as failed recheck: isolated S3 profile with default encryption on and a region route, no check or upload. CLI diagnostics.capabilities.encryptedRegion returned {checkRequired:true,profileId:"t2-tray-test",shown:true}. [Encrypted row frame](r7-fixed-encrypted.png) shows the lock next to Capture region (encrypted) and Upload encrypted files….
- [Prior failed frame](r7-idle.png) had blank glyph positions, establishing the fix visually. The earlier failure README and frames are retained unchanged.

[Fresh annotated after tray](after-tray-annotated-c91406584.png) was made from the actual idle frame with the same fixed-head put.gd headless editor using rectangle #D7263D width 4. This is the replacement picture for the PR, superseding the earlier failed-head annotation; both remain separately named and retained in the record.

No product changes, cloud publication, credential use, or guest needed.
m74 desktop lease released at 04:24:33 UTC; status --check confirmed free, original published nightly 26.1202.7925 restored.
