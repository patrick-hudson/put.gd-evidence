# Council Review (Round 1 — Gemini)

## Misses

### 1. Human-readable text misclassified as `ident`, `log`, `dev`, `name`, or absent from `map.json`

#### Completely absent from `map.json` (scanner skips or misses)
- `src/filemanager/fm-api.h:14` — `"Upload with put.gd"` — Nautilus/Caja right-click menu item label (`PUTGD_FM_LABEL`, file skipped by `SKIP_FILES` in `scan.py`) — `user`
- `src/filemanager/fm-api.h:15` — `"Upload encrypted with put.gd"` — Nautilus/Caja right-click menu item label (`PUTGD_FM_ENCRYPTED_LABEL`, file skipped by `SKIP_FILES`) — `user`
- `packaging/appimage/AppRun:34` — `"Dismiss"` — unquoted `busctl` desktop notification action button label (absent because `lex_simple` only scans quoted strings) — `user`
- `packaging/linux/gd.put.Putgd.metainfo.xml.in:9` — `"Capture and share screen regions and clipboard content"` — AppStream `<summary>` swallowed into a corrupted `<p>` match because `<p` in `scan.py:298` matched `<project_license>` — `user`
- `packaging/linux/gd.put.Putgd.metainfo.xml.in:14-18` — `"A native Linux sharing app. Hit a hotkey and grab a region, a window, the desktop, the clipboard or a screen recording. The public link is on your clipboard as soon as the upload finishes."` — AppStream first `<p>` paragraph, corrupted/swallowed by the same `<project_license>` regex bug — `user`

#### Misclassified as `log` or `ident` due to scanner bugs (MCP, shell, HTML, `open()`/`value()`/`insert()`/`setData()` sinks)
- `tools/mcp/share_mcp/server.py:1383` — `"Delete every persistent log file in put.gd's state folder and start a new one, and every false-alarm report (#2134) beside them..."` — MCP tool docstring misclassified `log` because prose contains `diagnostics.logging.` — `agent`
- `tools/mcp/share_mcp/server.py:1788` — `"Take one of an error log entry's nextSteps through the session method its Settings button uses (errors.act)..."` — MCP tool docstring misclassified `log` because prose matches `log.` — `agent`
- `src/app/file-manager-script.sh:71` — `"These items have no local path"` — desktop notification sent via `notify-send`/`gdbus`; `lex_simple` miscounted lines across `IFS='\n'` (logged at line 67) and review marked it `ident` ("code comment text") — `user`
- `src/ui/EditorWindow.cpp:844` — `"PNG image"` — save-dialog file filter name inside `chooser_->open(...)` (misclassified `ident` via `IDENT_SINKS` `open`) — `user`
- `src/ui/QrCodeWindow.cpp:79` — `"PNG image"` — save-dialog file filter name inside `chooser_->open(...)` — `user`
- `src/ui/TooLargePrompt.cpp:129` — `"PNG image"` — save-dialog file filter name inside `chooser_->open(...)` — `user`
- `src/ui/GDrivePanel.cpp:402` — `"JSON files"` — open-dialog file filter name inside `chooser_->open(...)` — `user`
- `src/ui/GcsPanel.cpp:83` — `"JSON files"` — open-dialog file filter name inside `chooser_->open(...)` — `user`
- `src/ui/MainWindow.cpp:551` — `"Images"` — open-dialog file filter name inside `chooser_->open(...)` — `user`
- `src/ui/MainWindow.cpp:568` — `"Images"` — open-dialog file filter name inside `albumChooser_->open(...)` — `user`
- `src/ui/SettingsWindow.cpp:2436` — `"Images"` — open-dialog file filter name inside `pictureChooser_->open(...)` — `user`
- `src/ui/EditorWindow.cpp:762` — `"Mark"` — fallback shape title in `QHash::value(..., "Mark")` (misclassified `ident` via `IDENT_SINKS` `value`) — `user`
- `src/ui/SettingsWindow.cpp:4649` — `"Working…"` — fallback setup-action status in `QHash::value(..., "Working…")` — `user`
- `src/ui/SettingsWindow.cpp:5101` — `"Done."` — fallback setup-result feedback in `QHash::value(..., "Done.")` — `user`
- `src/ui/SettingsWindow.cpp:1041` — `"%1 open"` — unresolved-error badge stored via `setData` — `user`
- `src/ui/ErrorLogPage.cpp:236` — `"Resolved: "` and `"Open"` — `Qt::AccessibleTextRole` status text passed to `item->setData(...)` — `user`
- `src/ui/HistoryModel.cpp:409` — `"1 item"` and `"%1 items"` — album item-count chip passed to `parts.insert(1, ...)` (`IDENT_SINKS` `insert`) — `user`
- `src/ui/SettingsWindow.cpp:1995` — `"Amazon S3 / S3-compatible"` — provider display label in table (misclassified `ident` as `identifier list`) — `user`
- `src/ui/SettingsWindow.cpp:1644` — `"KB/s"` — spinbox/input unit label (misclassified `ident` as `mime-or-path`) — `user`
- `src/ui/SettingsWindow.cpp:1176` — `"HTML"` — Link format dropdown option label (`addItem("HTML", "html")`) — `user`
- `src/ui/SettingsWindow.cpp:1408` — `"UUID"` — Random filename style dropdown option label (`addItem("UUID", "uuid")`) — `user`
- `src/ui/SettingsWindow.cpp:1579` — `"EU"` and `"FedRAMP"` — R2 jurisdiction dropdown option labels — `user`
- `src/ui/TrayMenu.cpp:101-108` — `"setup"`, `"ready"`, `"live"`, `"paused"`, `"ending"`, `"review"`, `"saving"`, `"encode"` — 8 lowercase recording phase words displayed in `"Show recording (%1)"` (all 8 classified `ident`) — `user`
- `src/ui/HistoryWindow.cpp:177` — `"recording"`, `"image"`, `"file"` — lowercase noun words interpolated into missing-local-copy hint sentences — `user`
- `src/ui/HistoryWindow.cpp:182` — `"pending"` — lowercase word interpolated into `"Deletion is pending at its destination."` — `user`
- `src/ui/CustomUploaderPanel.cpp:303` — `" seconds"` — `QSpinBox::setSuffix` (stripped to 1 token → `ident`) — `user`
- `src/ui/SettingsWindow.cpp:1619` — `" days"` — `QSpinBox::setSuffix` — `user`
- `src/ui/SettingsWindow.cpp:1809` — `" days"` and `" seconds"` — `QSpinBox::setSuffix` — `user`
- `src/ui/EditorWindow.cpp:251` — `" px"` — `QSpinBox::setSuffix` — `user`
- `src/ui/EditorWindow.cpp:333` — `" px"` — `QSpinBox::setSuffix` — `user`
- `src/ui/BlurRadius.h:41` — `"px"` — `QLabel("px", field)` unit label in header — `user`
- `src/ui/RegionSelection.h:64` — `"px"` — unit paired with `"logical px"` in region readout header — `user`
- `src/record/ScrollBar.cpp:85` — `" px"` — height readout unit — `user`
- `src/ui/ErrorLogPage.cpp:45` — `" s"` — elapsed-seconds unit suffix — `user`
- `src/core/ByteSize.h:66,97,111-113,116` — `"KB"`, `"MB"`, `"GB"`, `"TB"`, `"PB"`, `"EB"` (and `" KB"`, `" MB"`, `" GB"`, `" TB"`) — user-visible byte-size unit labels in header — `user`
- `src/record/ReviewPanel.cpp:650` — `"<span style=\"font-family:'%1'\">%2 – %3</span>%4"` — rich-text label format classified `ident` (`css`) — `user`
- `src/app/LocalServer.cpp:136` — `"Request schemaVersion must be 1"` — IPC error message (classified `ident` as `identifier list`) — `message`
- `src/editor/EditorCommands.cpp:211` — `"remove needs shapeId"` — editor command error message (classified `ident` as `identifier list`) — `message`
- `src/record/ReviewWindow.cpp:3596` — `"editPoint takes delta 1 or -1"` — review command error message (`identifier list`) — `message`
- `src/record/ReviewWindow.cpp:3648` — `"frameStep takes delta 1 or -1"` — review command error message (`identifier list`) — `message`
- `src/ui/EditorWindow.cpp:1416,1424,1429` — `"redactText takes categories: 1 to %1 of %2 and %3"`, `"redactText %1 are 1 to %2 %3"`, `"redactText %1 entry %2: %3"` — editor validation error messages (`identifier list`) — `message`
- `src/filemanager/menu-provider.c:56-57` — `"Upload the selected items as encrypted links with put.gd"`, `"Upload the selected items with put.gd"` — file-manager menu item descriptions misclassified `message` — `user`
- `src/filemanager/peony-menu.cpp:37-38,53-54` — `"put.gd Upload Menu Extension"`, `"Upload the selected items with put.gd"`, `"Upload with put.gd"`, `"Upload encrypted with put.gd"` — Peony menu labels/descriptions misclassified `message` — `user`
- `integrations/gnome/extension.js:443` — `"Display 1"` — fallback display label in selection overlay (nested template literal broke `lex_simple`, marked `ident`) — `user`
- `src/encrypt/viewer.html:247` — `" item · "` and `" items · "` — album item-count fragments marked `ident` (`no words`) — `user`
- `src/encrypt/viewer.html:268-269` — `", item "` and `" of "` — item index / accessibility fragments marked `ident` — `user`
- `src/encrypt/viewer.html:292,294` — `"0 KB"`, `"<0.1 KB"`, `" KB"`, `" GB"`, `" MB"` — viewer file-size unit strings marked `ident` — `user`

### 2. Glued fragments and manual plurals that must become single catalog entries

*(Also note a systemic `lex_cpp` gap: C++ adjacent multi-line string literals `"line 1 "\n"line 2"` are split into separate rows with `concat=False` in `map.json` across at least 25 `user`/`message` sites, e.g., `src/record/EncoderCheck.cpp:147-148,154-155`, `src/storage/b2/B2Provider.cpp:45-46`, `src/storage/dropbox/DropboxProvider.cpp:255-256`, `src/storage/gcs/GcsProvider.cpp:56-57`, `src/storage/gdrive/GDriveProvider.cpp:175-177`, `src/storage/http/HttpCommon.cpp:1030-1031,1043-1044,1065-1066`, `src/storage/http/HttpWorkerMain.cpp:671-672,802-803,820-822,1009-1010,1015-1016`, `src/storage/s3/S3Driver.cpp:1587-1588`, `src/storage/sftp/SftpProvider.cpp:115-116`, `src/storage/sftp/SftpSsh.cpp:77-78,480-481,485-486,507-508,514-515,534-535`, `src/ui/CustomUploaderPanel.cpp:313-314`, `src/ui/SettingsDropbox.cpp:83-84`, `src/ui/SettingsGDrive.cpp:83-84`, `src/ui/UguuPanel.cpp:141-142`.)*

- `src/storage/http/HttpTemplate.cpp:407` — `"{%1} takes at most %2 parameter%3."` with ternary `"" : "s"` — manual plural suffix — `message`
- `src/ui/CustomUploaderPanel.cpp:490` — `" %1 secret value%2 held in this window until you store %3: %4."` with `" is"`/`"s are"` and `"it"`/`"them"` — manual plural + pronoun agreement (`" is"` marked `ident`) — `user`
- `src/core/SensitiveText.cpp:11-23` — `"a "`/`"an "` + `"card number"`/`"email address"`/… and `parts.join(", ") + " and " + last` — English article + list-sentence builder (`"a "`, `"an "`, `" and "` marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:1807-1808` — `" character"`/`" characters"`, `" code"`/`" codes"`, `"Copied " + parts.join(" and ")` — manual plural + list glue (all 5 fragments marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:177-185` — `"The uploaded " + kind + " was deleted..."` / `"Deletion is " + ("pending"|"in progress") + ...` — noun/state glue across 6 sentences — `user`
- `src/ui/HistoryWindow.cpp:1292` — `"Nothing in " + category` (`" in "` fragment marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:1523` — `entry.label + " filter"` — accessible-name suffix (`" filter"` marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:1727` — `... + " capture"` — active-operation label glue (`" capture"` marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:1916` — `... + " image"` / `" recording"` — type label glue (`" image"`, `" recording"` marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:2267,2268,2284` — `"Deleting " + name + " from " + where + "…"`, `"Couldn't delete " + name + " from " + where`, `"Deleted " + removedName + " from " + removedWhere + "."` (`" from "` marked `ident`) — `user`
- `src/ui/HistoryWindow.cpp:2580,2590,2614,2615` — `onlyItem + " is"` / `"It's"` + `" down."` + `" from "` — album-deletion explanation stitched from fragments (`" is"`, `"It's"`, `" down."`, `" from "` marked `ident`) — `user`
- `src/ui/HistoryModel.cpp:346,461` — `... + " transferred"`, `... + " upload"` / `" capture"` — status/group label glue — `user`
- `src/ui/TrayController.cpp:113-114,132,137` — `": " + sent + " of " + total`, `": " + sent + " transferred"`, `" file %1/%2"`, `" of " + total` — tray progress line glue (all marked `ident`) — `user`
- `src/ui/TrayController.cpp:497-503,517,524,557-563` — `oneAtATime` (`" one at a time"`), `"Saved locally" + (...)`, `"Saved to " + place + "."`, `subject + outcome + ... + actions.join(" or ")` — completion/failure notification sentence assembly — `user`
- `src/ui/EditorWindow.cpp:763,1347,1389` — `title + " selected"` / `" tool"`, `words + (" word"|" words")`, `characters + (" character"|" characters")` — accessible name + manual plurals (all marked `ident`) — `user`
- `src/ui/CustomUploaderPanel.cpp:132-134` — `noun + " name"`, `noun + " value"`, `"Value of " + noun_ + " " + name`, `"Keep " + noun_ + " " + name + " secret"` — accessible-name glue — `user`
- `src/ui/ErrorLogPage.cpp:236` — `"Resolved: " + entry["resolution"]` — accessible text glue (`"Resolved: "` marked `ident`) — `user`
- `src/ui/PageComposer.cpp:59,1318` — `list.join(", ") + " and " + list.last()` — English list conjunction (`" and "` marked `ident`) — `user`
- `src/ui/SettingsWindow.cpp:1198,1405,3575,5139` — `... + " exception"`, `... + " folder"`, `actionLabel + " destination"`, `actionLabel + " sharing"`, `... + " output"` — accessible/breadcrumb suffixes (marked `ident`) — `user`
- `src/ui/SettingsWindow.cpp:2561,2565,2884,2890,2898,2935,2957-2958,2991,4277,5079,5095` — `" free"`, `" release."`, `" repository. "`, `" version."`, `" of "`, `" to "`, `" on "`, `" started "`, `" and "`, `"Folder "`, `" answers."` — stitched update/disk/credential/unclean-exit sentences (all short glue tokens marked `ident`) — `user`
- `src/ui/ShortcutEditor.cpp:699` — `"Clear " + labelText + " hotkey"` (`" hotkey"` marked `ident`) — `user`
- `src/record/ReviewPanel.cpp:182,700,863` — `replace("–", " to ")`, `g.keys.join(" or ")`, `edge + " time"` — screen-reader accessible text glue (all marked `ident`) — `user`
- `src/record/ReviewWindow.cpp:961` — `"with "` audio summary prefix (marked `ident`) — `user`
- `src/core/DestinationRules.h:60,80` — `"." + ext + " files"` / `"." + ext + " files "` / `"files "` — file-limit sentence fragments in header (marked `ident`) — `message`
- `src/core/StorageProvider.cpp:70,77` — `"." + extension + " files"` / `"files "` — refusal sentence fragments (marked `ident`) — `message`
- `src/app/FileUploads.cpp:153` — `names.join(", ") + " or " + last` — eligible-destinations list joiner (`" or "` marked `ident`) — `message`
- `src/app/HelperSupervisor.cpp:178,255` — `"No " + policy_.noun + " owns..."`, `"Unexpected " + policy_.noun + " frame"` — glued helper-error sentences (`"No "`, `" frame"` marked `ident`) — `message`
- `src/platform/budgie/LabwcBridgeBackend.cpp:145` — `"gsettings did not answer within " + ... + " s"` (`" s"` marked `ident`) — `message`
- `src/platform/wayland/PortalGlobalShortcuts.cpp:77` — `method + " failed: " + ...` (`" failed: "` marked `ident`) — `message`
- `src/storage/catbox/CatboxCommon.cpp:58` — `serviceName + " uploads go to " + expected + " only."` (`" only."` marked `ident`) — `message`
- `src/storage/dav/DavCommon.cpp:88` — `"Invalid " + label + " settings: " + what` (`" settings: "` marked `ident`) — `message`
- `src/storage/dav/DavProvider.cpp:90` — `"The destination is not a " + label_ + " destination"` (`" destination"` marked `ident`) — `message`
- `src/storage/http/HttpCommon.cpp:542,543,548,828,1088` — `"each " + singular`, `"a " + singular`, `"the " + singular`, `"A " + ...`, `parts.join(" and ")` — glued validation errors (all marked `ident`) — `message`
- `src/storage/http/HttpWorkerMain.cpp:529` — `"This uploader only accepts " + kinds.join(" and ") + ...` (`" and "` marked `ident`) — `message`
- `src/storage/sftp/SftpSsh.cpp:166` — `"Connects to " + host + ... + " as " + user` (`" as "` marked `ident`) — `message`
- `src/storage/uguu/UguuWorkerMain.cpp:360` — `" to https://"` interpolated into HTTP redirect error (`identifier list`) — `message`
- `src/storage/worker/ProviderExchange.cpp:71,76` — `"Invalid ... from the " + policy.noun + " helper"` (`" helper"` marked `ident`) — `message`
- `src/encrypt/viewer.html:247,264,266,268,269` — `n + (n===1?" item · ":" items · ")`, `"Download "+s`, `"Zoomed to "+p`, `"Item "+i+" of "+n`, `act+", item "+n` — viewer sentence glue — `user`

### 3. Code that parses or compares its own English text (beyond `TrayController.cpp:511` and existing `selfparse` flags)

- `src/ui/TrayController.cpp:505,507,509,513` — `copied.replace("copied to clipboard", ...)`, `copied.replace("Copy the rest from History.", ...)`, `copied.replace("one at a time.", ...)` — rewrites already-built English notification strings — `selfparse`
- `src/ui/TrayController.cpp:401,630` — `attentionLabel_ == "Failed uploads"` — branches on displayed tray attention label — `selfparse`
- `src/ui/TrayMenu.cpp:101-102,104-108` — `recording == "Setting up the recording"` / `"Ready to record"` / `"Recording paused"` / `"Stopping the recording"` / `"Reviewing the recording"` / `"Saving a copy of the recording"` / `"Encoding the recording"` — maps displayed recording-status prose to short phase (`map.json` only flagged line 103 `"Recording"`) — `selfparse`
- `src/ui/HistoryWindow.cpp:1767` — `action == "Cancel upload"` / `action.startsWith("Finish share link")` / `action == "Retry local save"` / `action == "Edit album"` / `action == "Retry deletion"` / `action == "Copy link"` — **dispatches the row's primary click action by comparing its displayed button text** — `selfparse`
- `src/ui/HistoryWindow.cpp:106,113-114,168-169,189,463` — splits `text` on `" · "` and checks `== "Saved locally"`, `== "Shared link"`, `== "Copied to clipboard"`, `== "Couldn't copy result"`, `== "Couldn't copy link"`, `== "Result not copied"`, `== "Link not copied"`, `== "Deletion failed"`, `== "Sharing failed"`, `.startsWith("Couldn't copy")`, `outcome.remove(" · Saved previously · Local file unavailable")`, `outcome.remove(" · Saved locally")`, `.endsWith(" files")`, `.endsWith(" items")`, `== "1 item"` — parses/styles displayed status strings — `selfparse`
- `src/ui/HistoryWindow.cpp:126` — `text.lastIndexOf(" Select " + action + " ")` and `action == "Edit album"` — searches error prose for embedded button instruction — `selfparse`
- `src/ui/HistoryWindow.cpp:606,660,662,726,786,790,1286,1681,1869-1870` — compares `PrimaryActionRole` / `pageRecovery` against `"Copy link"`, `.startsWith("Retry ")`, `.startsWith("Finish share link")`, `== "Edit album"`, `== "Retry upload"` — `selfparse`
- `src/ui/HistoryWindow.cpp:1290,1385` — `status_->text() == "Select an item to inspect its files and share link."` — compares status bar text to hide/keep empty instruction — `selfparse`
- `src/ui/HistoryWindow.cpp:1941,1944,2194,2277` — `failureLabel(data) == "Album not shared"`, `.contains("Saved locally")`, `.contains("Upload failed")`, `label != "Destination" && label != "Effect"`, `status_->text().startsWith("Deleting ")` — `selfparse`
- `src/ui/HistoryModel.cpp:170-171` — `name.startsWith("Page · ")` / `startsWith("Album · ")` — detects untitled albums by displayed English prefix — `selfparse`
- `src/ui/HistoryModel.cpp:262,283` — `label == "Retry upload"` / `QRegularExpression("^Retry [0-9]+ uploads$")`, `label == "Copy result"` / `QRegularExpression("^Copy [0-9]+ results$")` — regexes displayed action labels — `selfparse`
- `src/ui/HistoryModel.cpp:363` — `message.replace(" Try again.", "").replace(" Try again", "")` — strips English retry suffix from error messages — `selfparse`
- `src/ui/HistoryModel.cpp:403` — `label == "Upload failed"`, `!= "This device"`, `.replace(" failed", ...)` — mutates displayed failure label — `selfparse`
- `src/ui/SettingsWindow.cpp:4312` — `state.contains("Needs credentials")`, `.contains("Needs ")`, `.contains(" failed")`, `.contains("Signed out")`, `.contains("Choose a folder")` — controls button visibility and text tone by substring-matching displayed destination state — `selfparse`
- `src/ui/SettingsWindow.cpp:2169` — `replace("choose a device in Settings", "choose a device above")` — rewrites microphone error prose inline — `selfparse`
- `src/ui/SettingsWindow.cpp:1654,1799` — `label->text().startsWith("Credentials never")` (only `"Credentials"` was flagged), `profileLabel_->text() == "Custom uploader"` — `selfparse`
- `src/ui/EditorWindow.cpp:571-575` — `summary.startsWith("Private upload to ")`, `startsWith("Upload to ")`, `endsWith(" · Shared link")`, `mode == "Private upload"`, `mode == "Upload only"` — parses destination summary prose — `selfparse`
- `src/ui/ImageEditor.cpp:749` — `destination.startsWith("Upload to ") || destination.startsWith("Private upload to ")` — decides whether editor uploads by parsing English summary prefix — `selfparse`
- `src/ui/ErrorLogPage.cpp:288` — `label.endsWith("ID") || label == "Error code"` — selects monospace font by displayed label text — `selfparse`
- `src/ui/ShortcutEditor.cpp:2124` — `err.message.startsWith("That key")` — branches on English error text — `selfparse`
- `src/ui/Dialog.cpp:461-462` — `button->text() == "&Pick Screen Color"` / `"&Add to Custom Colors"` — matches Qt's English `QColorDialog` button text (will break once `qtbase_<lang>.qm` loads) — `selfparse`
- `src/ui/CustomUploaderPanel.cpp:492` — `note == http::plainHttpNote()` — compares displayed import note prose — `selfparse`
- `src/core/CommandText.cpp:15,69` — `name.startsWith("Private upload unavailable")` — tests destination usability by English prefix — `selfparse`
- `src/core/ByteSize.h:116` — `text.replace(" KiB", " KB").replace(" MiB", " MB")...` — rewrites `QLocale::formattedDataSize` English units (fails on non-English `QLocale`) — `selfparse`
- `src/app/ScrollCaptureService.cpp:182,185` — `r["note"].toString().startsWith("nobody scrolled")`, `.startsWith("auto-scroll stopped where the page showed nothing")` — parses helper English notes — `selfparse`
- `src/platform/budgie/BudgieSourceAdapter.cpp:61` — `error.message.startsWith("No window")` — remaps error code `capture_target` → `target_unavailable` by English prefix — `selfparse`
- `src/record/ReviewWindow.cpp:3841-3843` — `message.startsWith("Cannot open")`, `"Cannot read"`, `"Reading"`, `"The working clip has no video"`, `"No frame"` — remaps probe/decode errors by English prefix — `selfparse`
- `src/storage/http/HttpWorkerMain.cpp:1090` — `fetched.blocked.contains("plain HTTP")` — chooses hint text by matching its own English message — `selfparse`

### 4. Clear false positives in `map.json` (wrongly classified `user`/`message`)

- `src/record/*.cpp` (124 rows across 14 files: `ScrollCapture.cpp` 36, `RecordingPipeline.cpp` 27, `RecordSession.cpp` 16, `ClipExporter.cpp` 10, `MutterScreenCast.cpp` 8, `FrameTap.cpp` 5, `KdeScreencast.cpp` 5, `PortalScreenCast.cpp` 5, `ImageCopySource.cpp` 3, `main.cpp` 3, `Microphones.cpp` 2, `ReviewWindow.cpp` 2, `KdeFakeInput.cpp` 1, `X11ScrollInjector.cpp` 1) — `debugLog(...)` diagnostic lines missed by `LOG_RE` — `log`
- `src/filemanager/menu-provider.c:36` — `"put.gd: cannot start "` — `g_message(...)` GLib log line missed by `LOG_RE` — `log`
- `src/core/Log.cpp:56` — `"\\1 <redacted>"` — log-redaction regex replacement — `ident`
- `src/editor/QuickRedact.cpp:1795` — `"passphrase|psk|pre-?shared|\\bwpa|..."` — `QRegularExpression` pattern — `ident`
- `src/ui/NativeTray.cpp:655-678` — `<interface name="org.freedesktop.DBus.Properties">...` (9 rows) — D-Bus introspection XML — `ident`
- `src/app/FileManagerIntegration.cpp:1079-1082` — `a=$(tr '\0' '\n' </proc/$p/cmdline)...` (4 rows) — embedded `/bin/sh` restart script — `ident`
- `src/app/UpdateService.cpp:43` — `i=0; while kill -0 "$1" 2>/dev/null; ...` — embedded `/bin/sh` wait script — `ident`
- `src/storage/dav/DavWorkerMain.cpp:310` — `<?xml version="1.0"?><d:propfind...` — WebDAV XML request body — `ident`
- `src/platform/budgie/BudgieClicks.cpp:129` and `src/platform/budgie/LabwcBridgeBackend.cpp:43` — `"dbus-send --session --type=method_call ..."` — shell command templates — `ident`
- `src/encrypt/viewer.html:243` — `"use strict"` — JavaScript directive — `ident`
- `integrations/gnome/extension.js:39,353,467,469,747,769,785,828,1227,1239,1936,1980` — D-Bus XML (`<node>...`), inline CSS (`background-color:...`, `border:...`), and D-Bus property/signal names (`'Get'`, `'Id'`, `'Title'`, `'Action'`, `'Click'`, `'Pointer'`) — `ident`
- `packaging/linux/icons/render.cpp:17,30` — `"Invalid application icon SVG\n"`, `"Could not write application icon at "` — build-time icon generator tool, not shipped — `dev`

### How I searched

Read `work/strings/scan.py` and `merge.py` first to locate exact heuristic blind spots, then ran targeted Python queries over `work/strings/map.json` joined against source lines: (1) enumerated all files under `src/`, `integrations/`, `tools/mcp/`, `packaging/` absent from `map.json`; (2) audited all `dev` rows, all `log` rows lacking a log call on the same/preceding line, and all `ident` rows with reasons `css`, `mime-or-path`, `identifier list`, `identifier sink` (`open`, `value`, `insert`, `setData`, `startsWith`, `endsWith`, `contains`), and `HTTP_WORDS`; (3) scanned every spaced single-word `ident` literal (`text != text.strip()`), capitalized single-word `ident` literal, header-file literal (`.h`/`.hpp`), and lowercase UI word; (4) ran regex sweeps across `src/` for ternary plurals, `+`/`+=`/`.join(...)` glue, adjacent multi-line C++ literals, and self-parsing calls (`.replace(`, `.startsWith(`, `.endsWith(`, `.contains(`, `QRegularExpression`, `==`/`!=`), cross-checked against existing `selfparse` flags; (5) directly read `src/filemanager/*`, `src/encrypt/viewer.html`, `src/app/file-manager-script.sh`, `packaging/appimage/AppRun`, `packaging/linux/gd.put.Putgd.metainfo.xml.in`, and key UI files (`TrayController.cpp`, `TrayMenu.cpp`, `HistoryWindow.cpp`, `SettingsWindow.cpp`, `Dialog.cpp`, `CustomUploaderPanel.cpp`).

**Not deeply covered here** (good targets for Round 2): exhaustive line-by-line review of all ~1,900 `storage` `message` rows for subtle wording/concatenation patterns, `src/cli/` output formatting, and `src/platform/` desktop-specific setup errors.

---

## Design

### 1. Mechanism
Use **Qt's `QTranslator` + `.ts`/`.qm` runtime with source-text keys** via a tiny non-`QObject` helper in `src/core/I18n.h`:
- `i18n::t("Context", "Source text")` and `i18n::tn("Context", "Singular %n", "Plural %n", n)` wrapping `QCoreApplication::translate(...)`, plus `I18N_NOOP` for static tables.

Why this beats a custom JSON catalog or bare `QObject::tr()`:
- **Memory & multi-process fit (`docs/design/memory-strategy.md`)**: `QTranslator` is already in `Qt6::Core` (linked by all ~18 executables) and loads a single read-only `.qm` file whose clean pages are shared across `putgd`, `putgd-ui`, `putgd-record`, and all workers and reclaimed by `ImagePages`/kernel pressure with near-zero private heap. Parsing a ~250 KB JSON catalog into a `QHash` in every process wastes private RSS in the 40 MiB resident budget and adds startup latency to short-lived storage workers.
- **Zero breakage for 183+ tests and non-`QObject` code**: Most strings live in free functions, core, and workers. `QCoreApplication::translate` works without `QObject`, avoids coupling translation context to C++ class names, and falls back directly to English when no `.qm` is loaded—so all existing unit/integration tests pass unchanged.
- **Build dependency**: Only `lrelease` (from `qt6-l10n-tools`/`qt6-linguist`/`qt6-tools`) is needed at **build time** to compile checked-in `translations/putgd_en.ts` → `putgd_en.qm`—zero new runtime dependencies, and AUR `putgd-bin` is untouched. We do not need `lupdate` in builds; a Python contract script extracts and verifies `putgd_en.ts`.

### 2. Loading
Install `putgd_en.qm` to `${CMAKE_INSTALL_DATADIR}/putgd/translations/putgd_en.qm` (`/usr/share/putgd/translations/` in DEB/RPM/pacman/AUR, `$APPDIR/usr/share/putgd/translations/` in AppImage—matching existing manifests under `${CMAKE_INSTALL_DATADIR}/putgd`). Do **not** embed `.qm` via `.qrc` in 18 binaries (duplicates bytes on disk and breaks cross-process shared page-cache mappings).

Call one `putgd::i18n::install(QCoreApplication&)` helper immediately after app construction in every executable. Search order: (1) `PUTGD_TRANSLATIONS_DIR` env override (for CTest and sentinel-load verification), (2) `<appDir>/../share/putgd/translations` (covers `/usr/bin`, AppImage, and staged installs), (3) `<appDir>/translations` (dev build tree), (4) `QStandardPaths::locateAll(GenericDataLocation, "putgd/translations")`. If missing or corrupt, log one `qWarning` and continue: `i18n::t` returns source English, and `i18n::tn` falls back to `n == 1 ? singular : plural`. Add a CTest sentinel `.qm` test proving every executable actually loads and applies the external `.qm`.

### 3. Placeholders and plurals
Keep Qt positional `%1`, `%2` (matches `docs/design/voice.md` rule 5 and `QString::arg`) and `%n` for counts. `i18n::tn(ctx, singular, plural, n)` calls `QCoreApplication::translate(ctx, singular, disambig, n)` when a translator is installed (so `putgd_en.ts` carries `<numerusform>` entries for English singular/plural) and falls back cleanly when absent. Rewrite every glued fragment (Section 2 above) into full whole-sentence entries before or during migration—no mid-sentence noun interpolation (`"The uploaded " + kind`) and no manual `"s"` suffixes.

### 4. What stays out
- **Out of `.qm` permanently**: `Error.code`, log calls (`qInfo`/`qWarning`/`debugLog`/`g_message`), JSON/IPC keys, SQL, CSS, regexes, D-Bus names, CLI flags, test fixtures, build-time tools (`render.cpp`), brand names (`put.gd`, provider names).
- **`src/encrypt/viewer.html`**: Leave out. It is SHA-256 pinned in `src/encrypt/viewers/` and opened by recipients in browsers under strict CSP. It already centralizes strings in `const WORDS = {...}`; future localization belongs in a self-contained embedded dictionary in a new pinned viewer version.
- **GNOME extension (`integrations/gnome/`)**: Keep out of Qt `.qm`; use GNOME Shell's standard gettext (`Extension.gettext` / `po/*.po`) when translations begin.
- **MCP (`tools/mcp/share_mcp/`)**: Keep English in Python docstrings; read by LLM agents, not end users.
- **`.desktop`, `.nemo_action`, `.contract`, AppStream `.metainfo.xml.in`, `putgd-kio.json`, C file-manager plugins**: Use native XDG `Name[xx]=` / AppStream `xml:lang` (and `dgettext` later for `menu-provider.c`/KIO/Peony, which cannot link `putgd` or load Qt `.qm` into Nautilus/Caja).

### 5. Agent-facing messages
Today (English-only), workers and resident produce `Error.message` through `i18n::t` so all user-visible error prose lives in the English catalog with zero IPC or SQLite churn. Enforce `Error.code` + `Error.details` as the sole machine contract (eliminating all self-parsers). When non-English locales ship, keep `putgd-cli` and MCP in English (`en` catalog / optional `locale` field in IPC requests defaulting to `en` for CLI/MCP and desktop locale for GUI/tray/notifications), rather than building a 3,800-key consumer-side message serializer across 10 worker protocols.

### 6. CI contract check
Add `tests/ci/test_i18n_strings.py` (automatically picked up by `tools/ci/contracts.py release`, matching `test_rounded_corners.py`'s `RealTree` + `Detection` layout):
1. **Catalog parity**: Every `i18n::t`/`i18n::tn`/`I18N_NOOP` call in `src/` exists in `translations/putgd_en.ts` with matching placeholders (`%1`, `%n`) and no orphaned entries.
2. **Bypass guard**: Flags unwrapped string literals in high-confidence UI sinks (`setText`, `setToolTip`, `setWindowTitle`, `addAction`, `addItem` label, `setSuffix`, `setAccessibleName`, `AccessibleTextRole`, `FileDialog` filters/titles, `Ui::feedback`/`success`, `QMessageBox`) and `Error{code, "..."}` constructors, skipping logs (`debugLog`/`g_message` included) and `IDENT_SINKS`. Opt-out uses an inline `// i18n-ignore: <reason>` comment (exact convention of `// rounded-box:`).

### 7. Landing
No half-migrated state on `nightly`:
1. **PR 1 (Infra + self-parse refactors, low conflict)**: Add `src/core/I18n.h/.cpp`, CMake/packaging/AppImage `.qm` rules, startup `i18n::install()` hooks, and replace the ~25 self-parsing English checks (Section 3) with enums/codes.
2. **Drain active high-overlap PRs** (#2417 Imgur, #2413 routing, #2443 refusals) onto `nightly` first.
3. **PR 2 (Single atomic migration + CI gate)**: Land an idempotent script `tools/i18n/migrate_strings.py`, the full mechanical rewrite + glued-fragment rewrites, complete `translations/putgd_en.ts`, and `tests/ci/test_i18n_strings.py` in one PR. Remaining open branches rebase onto `nightly` and run `migrate_strings.py --update-ts` on their new hunks.
4. **PR 3 (Docs PR alongside PR 2)**: Document `i18n::t`/`tn`, `.ts` workflow, and `// i18n-ignore:`.

---

## Dissent

1. **Against a custom JSON catalog (or stable IDs)**: Other reviewers may favor JSON + stable IDs (`history.upload_failed`) to avoid adding `qt6-tools`/`lrelease` as a build dependency. For put.gd that is the wrong trade: parsing JSON into a heap map in ~18 processes fights `docs/design/memory-strategy.md` and slows transient storage workers, whereas `QTranslator` mmaps one shared read-only `.qm` with zero private heap. Stable IDs also force duplicating all ~10k English strings for fallback and make `voice.md` diffs unreadable in PR review.
2. **Against translating `Error.message` at the consumer (via structured error-template IDs over IPC)**: Tempting in theory so GUI and MCP get different languages from one worker, but with ~3,865 worker/core messages across 10 worker protocols and SQLite history/error logs, retrofitting `(key, args[])` across every wire boundary is huge churn for negligible gain. Fixing self-parsing now and adding an optional `locale` field later is far simpler and safer.
3. **Against using bare `QObject::tr()`**: Most cataloged text lives outside `QObject` subclasses; binding translation contexts to C++ class names makes refactors silently orphan translations. A free-function `i18n::t("Area", ...)` wrapper over `QCoreApplication::translate` gives the full Qt runtime without `QObject` coupling.
