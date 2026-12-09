# Council review: put.gd English string catalog (round 2)

## Misses

Format: `file:line — "text" — what it is — category`

### Misses (human-readable text filed as `ident`/`name`/`log` or absent)

**1. `src/storage/**`**

- `src/storage/http/HttpTemplate.cpp:387` — `"The placeholder {%1} requires interactive input while uploading, which put.gd doesn't support."` — template validation error filed `ident` (`css` rule triggered by `{%1}`) — `message`
- `src/storage/http/HttpTemplate.cpp:390` — `"The placeholder {%1} reads the reply and cannot be used in the request."` — template validation error filed `ident` (`css`) — `message`
- `src/storage/http/HttpTemplate.cpp:391` — `"The placeholder {input} cannot be used when reading the reply."` — template validation error filed `ident` (`css`) — `message`
- `src/storage/http/HttpTemplate.cpp:392` — `"The placeholder {%1} is not supported."` — template validation error filed `ident` (`css`) — `message`
- `src/storage/dav/DavWorkerMain.cpp:468` — `" left"`, `" quota"` — quota-refusal sentence fragments filed `ident` (`no whitespace`) — `message`
- `src/storage/b2/B2WorkerMain.cpp:289` — `"unclassified"` — fallback word interpolated into `"Backblaze B2 refused the request (HTTP %1, %2)."` (filed `ident`) — `message`
- `src/storage/gcs/GcsWorkerMain.cpp:453` — `"unclassified"` — fallback word interpolated into `"Google Cloud Storage refused the request (HTTP %1, %2)."` (filed `ident`) — `message`
- `src/storage/http/HttpWorkerMain.cpp:528` — `"images"` (and raw JSON enum values `"text"`, `"files"` from `s["accepts"]`) — interpolated into `"This uploader only accepts ..."` (filed `ident`) — `message`
- `src/storage/sftp/SftpCommon.cpp:268` — `"password"` — paired with `"key passphrase"` (`message`) and inserted into `"The " + label + " is too long"` / `" has a line break in it"` (filed `ident`) — `message`
- `src/storage/sftp/SftpSsh.cpp:168` — `" (agent)"` — suffix appended to `resolvedLine` status text (filed `ident`) — `message`
- `src/storage/sftp/SftpWire.cpp:104,109,114,120,126,132,139,158,161` — `"packet"`, `"version"`, `"status"`, `"handle"`, `"data"`, `"attributes"`, `"reply"` — nouns passed to `bad(...)` for `"The server sent a malformed SFTP %1"` (filed `ident`, whereas `"name list"` at `:144,150` is `message`) — `message`
- `src/storage/sftp/SftpWorkerMain.cpp:129` — `"failure"` — fallback of `statusName()` interpolated into `"The server refused to ... (%1)."` (filed `ident`, whereas `:124–128` are `message`) — `message`
- `src/storage/sftp/SftpWorkerMain.cpp:373` — `" free)."` — tail of disk-full error `"The server has no room for this file in ... (%1 free)."` (filed `ident`) — `message`
- `src/storage/sftp/SftpWorkerMain.cpp:388,399,483,585,621,632,644,715,744,790,818,894,917,920,928` — `"open"`, `"check"`, `"create"`, `"write"`, `"save"`, `"delete"` — verbs passed as `action` into `refusal()` (`"The server denied permission to " + action + ...` / `"The server refused to " + action + ...`, filed `ident`, whereas `"create the folder"` at `:820` is `message`) — `message`
- `src/storage/sftp/SftpWorkerMain.cpp:691` — `" (port "` — fragment inside `"This file was uploaded to ... (port N) as ..."` (filed `ident`) — `message`

**2. `src/platform/**`**

- `src/platform/budgie/LabwcBridgeBackend.cpp:374` — `"put.gd: "` — visible prefix prepended to shortcut labels written into Budgie/labwc keyboard settings (filed `ident`) — `user`
- `src/platform/hyprland/HyprlandShortcuts.cpp:17` — `"put.gd: "` — visible prefix prepended to Hyprland shortcut descriptions (filed `ident`; also see Self-parse) — `user`

**3. Headers (`**/*.h`)**

- `src/record/FormatBox.h:91` — `"H.265"` — compact codec label in combo box (filed `ident`, while `"H.264"` at `:90`, `"WebM"` and `"WebP"` at `:92` are `name`) — `name`
- `src/ui/RegionSelection.h:68` — `"%1 × %2 %3 · "` — selected-region size readout fragment (filed `ident` as `format-only`, while its else-branch `"Entire display · %1 × %2 %3 · "` is `user`) — `user`

**4. `src/cli/**`**

- Nothing new missed in the 866 `ident` rows: `putgd-cli` emits JSON lines only, and all `QCommandLineParser` descriptions, usage lines, and CLI error prose are already filed `cli`.

**5. `src/ui/Tray*.cpp`, `src/ui/NativeTray.cpp`**

- `src/ui/TrayController.cpp:95-96` — synthesized phase labels (`text = phase; text.replace('_', ' '); text.left(1).toUpper() + text.mid(1)`) — raw internal phase codes (`"uploading"`, `"finalizing"`, `"queued"`, `"acquiring"`, `"capturing"`, `"encoding"`) have no English catalog entries and are turned into visible tray tooltip text mechanically — `user`
- `src/ui/TrayController.cpp:503` — `"links"` — noun interpolated into `"%1 of %2 %3 copied to clipboard%4. Copy the rest from History."` (filed `ident`, whereas `"encrypted links"` on the same line is `user`) — `user`
- `src/ui/TrayController.cpp:637` — `"file"`, `"files"` — manual plural nouns interpolated into `"Uploading %1 %2…"` (filed `ident`) — `user`
- `src/ui/TrayController.cpp:1166` — `"PCManFM"` — file-manager display name in `fileManagerName()` shown in `"Restart %1..."` notification (filed `ident`, whereas `"Nautilus"`, `"Dolphin"`, `"Nemo"`, `"Caja"`, `"Thunar"`, `"Peony"` are `name`) — `name`
- `src/ui/TrayCalendar.cpp`, `src/ui/TrayMenuSettle.cpp` — nothing new missed (no user-facing strings).

**6. `extension.js`, `server.py`, `src/app/*.sh`, `AppRun`**

- `integrations/gnome/extension.js:621` — `` `Display ${index + 1}` `` — visible display label in selection overlay (filed `ident` because `{index + 1}` tripped the CSS regex) — `user`
- `packaging/appimage/AppRun:188` — `'put.gd screen recorder'` — desktop-entry `Name=` for `putgd-record.desktop` (filed `name` instead of `user`, unlike `:198`/`:206` flagged in round 1) — `user`
- `tools/mcp/share_mcp/server.py` — nothing new missed in agent-returned error texts or docstrings (all `failure(...)`, `ValueError`, `argparse`, and `FastMCP` instructions are already `agent`; note `:383-392` adjacent Python literals are split into 10 rows instead of joined).
- `src/app/*.sh` — nothing new missed beyond round 1 (`file-manager-script.sh:71`); `appimage-login-start.sh` and `file-manager-launcher.sh` only emit `say ... >&2` resident logs.

---

### Fragments (glued sentences and manual plurals not flagged in round 1)

- `src/storage/dav/DavWorkerMain.cpp:468,471` — `"Nextcloud refused the file because this account has " + size(free) + " left" + (total > 0 ? " of its " + size(total) + " quota" : "") + ". Free some space..."` and `"has used " + size(used) + " of its " + size(total) + " quota..."` — multi-piece glued quota errors (`" left"` / `" quota"` also `ident`) — `message`
- `src/storage/http/HttpWorkerMain.cpp:806-808` — `"The server accepted the upload (HTTP %1), but " + (why.isEmpty() ? "no usable link was found in its reply." : "no usable link was found in its reply (" + why + ").") + " The file may already be on the server..."` — 3-part glued error (`:807` has `concat=False`) — `message`
- `src/storage/proton/ProtonProvider.cpp:384-397,405` — `deadlineMessage`, `effect`, `deadlineAdvice`, and cancellation prefixes glued via `+` + `"."` — multi-clause glued messages (`:384-397` all have `concat=False`) — `message`
- `src/storage/sftp/SftpCommon.cpp:269,271` — `"The " + label + " is too long"`, `"The " + label + " has a line break in it"` — noun-slot glued errors (`"password"` / `"key passphrase"`) — `message`
- `src/storage/sftp/SftpSsh.cpp:524-530` — `"The server refused to sign in " + user + " with the key " + ... + ("Check the Key passphrase..." / "Check the user name...") + "that the key's public half..."` and `:529-530` `"The server refused to sign in " + user + (" with the password..." / " with the keys...")` — mid-sentence glued clauses (`:529` has `concat=False`) — `message`
- `src/storage/sftp/SftpWire.cpp:101` — `"The server sent a malformed SFTP %1"` — noun-slot template with 8 inserted English nouns (`:104-161`) — `message`
- `src/storage/sftp/SftpWorkerMain.cpp:364-375` — `refusal()` glues verb `action` + `path` + `statusName()` into `"The server denied permission to " + action + " " + path + ...` and `"The server refused to " + action + " " + path + " (" + statusName(status.code) + ")."` — untranslatable verb-slot composition — `message`
- `src/storage/worker/ProviderExchange.cpp:24-31,55,90,102,110,121-122` — `startFailureMessage()` (`subject + " right now. Try again."`), `unconfirmedEnding()` (`", so the file may already be deleted. Check " + place + ...`, `". Try again."` with `concat=False`), and `"The " + policy.name + " helper..."` / `"put.gd quit while the " + policy.name + " helper was running" + unconfirmedEnding(...)` — cross-provider glued sentence tails — `message`
- `src/app/HelperSupervisor.h:109` — `QStringLiteral("The ") + policy_.noun` — glued article + noun helper used across supervisor errors — `message`
- `src/record/MaskNames.h:12-13` — `QStringLiteral("%1 %2").arg(kind).arg(number)` with `"Redaction"` / `"Blur"` — should be two whole templates `"Redaction %{n}"` / `"Blur %{n}"` — `user`
- `src/ui/RegionSelection.h:67-81` — `regionInstructions()` and `regionDescription()` glue 10+ fragments (`context + accept + " · Esc to cancel\n" + help + ...`), C++ twin of `extension.js:443-446` (most rows have `concat=False`) — `user`
- `src/cli/UpdateInstall.cpp:102,105,115,141,228,246,249,260,287` — glued update errors (`"There's no " + channel + " release yet"`, `channel + " " + latest + " is older..."`, `"This AppImage doesn't follow put.gd's " + channel + " update permalink..."`, `"The release's SHA256SUMS signature isn't valid (" + ... + "). ..."`, `"Cannot download the new version: " + lastFailure` where `:246` `"larger than the release says"` / `"HTTP %1"` and `:249` have `concat=False`) — `cli`
- `src/ui/TrayController.cpp:566-569` — `"%1 files uploaded, but " + link`, `"%1 of %2 files uploaded. " + "%1 failed" + ...`, `text += savedLocally == 1 ? " A local copy was saved." : " %1 local copies were saved."` — multi-clause glued notifications + manual plurals (`concat=False`, `plural=False`) — `user`
- `src/ui/TrayController.cpp:637` — `QString("Uploading %1 %2…").arg(files).arg(files==1?"file":"files")` — manual plural via noun slot (`plural=False`, `concat=False`) — `user`
- `src/ui/TrayController.cpp:1159-1162` — `" Uploaded to " + label + (linkCopied ? ". Link copied." : ".")` appended to `file.fileName() + " (" + size + ") in " + dir + uploaded` (`concat=False` on `:1159`/`:1162`) — `user`

---

### Self-parse (code testing, splitting, or mutating its own English text)

- `src/storage/http/HttpWorkerMain.cpp:509` — `problem.contains("{input}") ? "http_text_only" : "http_value_invalid"` — classifies the error code by inspecting rendered error prose from `renderRequest()` instead of a typed error enum/flag — `selfparse`
- `src/platform/hyprland/HyprlandShortcuts.cpp:17,236-237,279` — `ownDescription()` checks `text.startsWith("put.gd: ")` and reconciles binds by matching full rendered `description` (`"put.gd: Region capture"`, etc.) — translating labels or prefix breaks bind ownership detection — `selfparse`
- `src/record/FormatBox.h:25,34,94` — `FormatDelegate` splits displayed item text on `" · "` (`section(" · ", 0, 0)`) and `FormatBox::purpose()` splits on `" — "` (`section(" — ", 0, 0)`) to compute popup titles and closed-box truncation — breaks if separator changes in translation — `selfparse`
- `src/cli/UpdateInstall.cpp:141` — `failed.message.toLower()` — case-folds a minisign error message to embed inside parentheses (breaks languages with capitalized nouns or acronyms) — `selfparse`
- `src/ui/TrayController.cpp:451` — `message.left(1).toLower() + message.mid(1)` — lowercases the first character of `error["message"]` (beside `:449` period-stripping found in round 1) to glue it mid-sentence — `selfparse`
- `src/ui/TrayController.cpp:736` — `!activity.contains(recordingStatus)` — deduplicates tray tooltip lines by substring-matching two user-facing strings — `selfparse`
- `src/ui/TrayMenu.cpp:109` — `else if (recording.size() <= 7) shortPhase = recording.toLower()` — checks character length and lowercases a displayed recording-phase string — `selfparse`
- `src/app/file-manager-launcher.sh:17,57` — `case $description in 'put.gd file manager integration '*)` — identifies its own systemd user units by matching `Description=` prefix; must stay frozen (`ident`), never translated — `selfparse`

---

### False positives (non-catalog text wrongly filed as `user`/`message`/`cli`/`agent`)

**1. `src/storage/**`**

- `src/storage/dav/DavWorkerMain.cpp:293,636,637,1341` and `src/storage/http/HttpWorkerMain.cpp:358,676,809,995` — `"location"`, `"etag"`, `"oc-etag"`, `"oc-fileid"`, `"content-type"` — HTTP header lookup keys filed `user` because `header` is in `UI_SINKS` — `ident`
- `src/storage/catbox/CatboxWorkerMain.cpp:194,197,201`, `src/storage/http/HttpWorkerMain.cpp:588,590,591,594`, `src/storage/uguu/UguuWorkerMain.cpp:191,194`, `src/storage/gcs/GcsWorkerMain.cpp:746,747,756,910,1369`, `src/storage/gdrive/GDriveWorkerMain.cpp:807,1256,1317,1341,1458,1910,2229,2231,2242,2270,2403`, `src/storage/dropbox/DropboxWorkerMain.cpp:839`, `src/storage/dav/DavWorkerMain.cpp:544` — HTTP MIME/multipart wire headers (`Content-Disposition: form-data; name="`, `"; filename="`, `Content-Type: ...`, `multipart/form-data; boundary=`, `multipart/related; boundary=`, `application/json; charset=UTF-8`, `application/xml; charset=utf-8`) filed `message` — `ident`
- `src/storage/dav/DavWorkerMain.cpp:1149` — `"put.gd ("` — HTTP `User-Agent` header prefix filed `message` — `ident`
- `src/storage/gdrive/GDriveWorkerMain.cpp:598` — `"mimeType = '%1' and trashed = false"` — Google Drive API `q` query parameter filed `message` — `ident`
- `src/storage/catbox/CatboxWorkerMain.cpp:414` (`"Files successfully deleted."`), `src/storage/dav/DavWorkerMain.cpp:1130` (`"not allowed"`), `src/storage/gcs/GcsWorkerMain.cpp:633` (`"bucket does not exist"`), `src/storage/s3/S3Driver.cpp:210,211,234,457` (`"region must be set"`, `"invalid region"`, `"region was not a valid"`, `"legal hold"`, `"header you provided"`), `src/storage/sftp/SftpSsh.cpp:473,490,491,493,495,498,499,510,532` (`"Host key verification failed"`, `"Could not resolve hostname"`, `"Name or service not known"`, `"Temporary failure in name resolution"`, `"Connection refused"`, `"timed out"`, `"Permissions 0[0-7]+ for '(.+)' are too open"`, `"Permission denied"`, `"Too many authentication failures"`, `"subsystem request failed"`), `src/storage/uguu/UguuCommon.cpp:169` (`"No input file"`), `src/storage/uguu/UguuWorkerMain.cpp:237` (`"Rate limit"`) — external server/SDK/OpenSSH stderr wire-match strings inside `compare`/`contains`/`startsWith`/`QRegularExpression` filed `message` — `ident`
- `src/storage/b2/B2WorkerMain.cpp:887`, `src/storage/dav/DavWorkerMain.cpp:1268`, `src/storage/dropbox/DropboxWorkerMain.cpp:2315`, `src/storage/gcs/GcsWorkerMain.cpp:1259`, `src/storage/gdrive/GDriveWorkerMain.cpp:2205`, `src/storage/http/HttpWorkerMain.cpp:1035`, `src/storage/s3/S3Driver.cpp:2046`, `src/storage/sftp/SftpWorkerMain.cpp:878` — `"put.gd connection test "` / `"put.gd ... destination test "` — synthetic upload probe file contents (`QByteArray`), filed `message` — `ident` (or `dev`)
- `src/storage/dav/DavWorkerMain.cpp:139-142` — `"sudo cp server-ca.crt ... && sudo update-ca-trust"` etc. — literal shell commands in `trustCommand()`, filed `message` (must not be translated) — `ident`

**2. `src/platform/**`**

- `src/platform/budgie/BudgieClicks.cpp:115,165,170,185` — labwc XML config snippets (`<mousebind ...>`, `<action name="Focus" /><action name="Raise" />`, `<context name="%1" putgd="%2">`, `<mouse putgd="%1">`, `<default />`) filed `user` — `ident`
- `src/platform/budgie/BudgieClicks.cpp:120`, `src/platform/budgie/BudgieShortcuts.cpp:17` — `"D-Bus Interface"` inside `Q_CLASSINFO("D-Bus Interface", ...)` filed `user` — `ident`
- `src/platform/budgie/BudgieClicks.cpp:258` — `"watching"` — structured log field key inside `logging::warning(...)`, filed `user` because `warning` is in `UI_SINKS` — `log` / `ident`
- `src/platform/budgie/LabwcBridgeBackend.cpp:51` — `"@as []"` — GVariant empty string-array literal for `gsettings`, filed `user` — `ident`
- `src/platform/hyprland/HyprlandClicks.cpp:61,133`, `src/platform/hyprland/HyprlandShortcuts.cpp:239,244`, `src/platform/hyprland/HyprlandSourceAdapter.cpp:84` — embedded Hyprland Lua IPC/config code (`"; hl.bind(...)"`, `"eval hl.unbind("`, `"hl.bind(...)"`, `"hl.layer_rule(...)"`, `"hl.permission(...)"`) filed `user` — `ident`
- `src/platform/kde/KWinCapture.cpp:30` — `"[Desktop Entry]"` — `.desktop` INI section header filed `user` — `ident`
- `src/platform/wayland/CursorOutputProbe.cpp:78,79,84,104,107,110,126` — `"ext-image-copy-capture-v1 is not offered"`, `"no seat"`, `"the seat has no pointer"`, `"no output reported the cursor"`, `"connection lost"`, `"cannot connect to the compositor"` — internal diagnostic `details["reason"]` strings (never `Error.message`), filed `user` while `:61` `"timeout"` is `ident` — `ident`
- `src/platform/wayland/LayerShellRegionOverlay.cpp:220` — `"wayland region"` — prefix passed to `regionDebugLog(stats_.summary(...))`, filed `user` — `log`

**3. Headers (`**/*.h`)**

- `src/core/ImageFormat.h:13` — `"\x89PNG\r\n\x1a\n"` — PNG binary signature bytes filed `message` — `ident`
- `src/platform/kde/KWinWindows.h:22` — `"D-Bus Interface"` inside `Q_CLASSINFO` filed `user` — `ident`
- `src/platform/wayland/PlasmaDesktopFont.h:40` — `"Noto Sans"` — fallback `QFont` family name filed `user` — `ident`
- `src/record/SourceDescription.h:18,19,24,28`, `src/record/WaylandAcquisition.h:70` — GStreamer pipeline/caps strings (`"ximagesrc ..."`, `"appsrc ..."`, `" ! videocrop ..."`, `" ! video/x-raw,max-framerate=0/1"`) filed `user` — `ident`
- `src/ui/RegionSelection.h:250` — `"%1: %2 moves, %3 paints, paint %4/%5 ms (avg/max)"` — debug perf log format for `regionDebugLog`, filed `user` — `log`
- `src/ui/Ui.h:160` — `"body"` — default `const char* role = "body"` token on `Ui::label()` declaration, filed `user` because `label` is in `UI_SINKS` — `ident`

**4. `src/cli/**`**

- `src/cli/Minisign.cpp:18,62,74` — `"untrusted comment:"`, `"trusted comment:"`, `"trusted comment: "` — minisign signature format prefixes filed `cli` — `ident`
- `src/cli/UpdateInstall.cpp:142` — `"put.gd "` — minisign trusted-comment verification prefix (`trusted != "put.gd " + tag + " " + channel`), filed `name` — `ident`
- `src/cli/Zsync.cpp:296,300,303,308` — `"bytes after the range"`, `"no part boundary"`, `"bad part boundary"`, `"part headers too long"` — internal `details["reason"]` diagnostic values in `request.fail("range_invalid", ...)`, filed `cli` — `ident`

**5. `src/ui/Tray*.cpp`, `src/ui/NativeTray.cpp`**

- `src/ui/NativeTray.cpp:163` — `"\x89PNG\r\n\x1a\n"` — PNG binary signature bytes filed `user` — `ident`
- `src/ui/TrayController.cpp:1178,1200` — `"File manager menu"`, `"Review before uploading"` inside `logging::info(logUi(), "Notification shown", {{"title", ...}})` — log fields filed `user` because `statement_bounds()` stopped at an earlier `}` and missed `logging::info` — `log`

**6. `extension.js`, `server.py`, `src/app/*.sh`, `AppRun`**

- `integrations/gnome/extension.js:1035` — `'Error'` inside `['TypeError', 'ReferenceError', 'Error'].includes(error.name)` — JS error-class name filed `user` — `ident`
- `tools/mcp/share_mcp/server.py:129` — `'General'`, `'Capture'`, `'Output'`, `'Text'`, `'Shortcuts'`, `'Advanced'`, `'Errors'` in `SETTINGS_PAGES` — stable `ui.settingsPage` API page keys filed `agent` — `ident`
- `tools/mcp/share_mcp/server.py:1384,1730,1735` — `'logs.clear'`, `'dialog'`, `'ui.fileDialog'` — IPC method/key identifiers wrongly flipped from `ident` to `agent` by `fold.py` substring-matching Opus's round-1 `'log'` note — `ident`

## How I searched

1. Loaded `work/strings/findings.json` and `work/strings/map_r2.json` and programmatically verified zero overlap between my round-2 sites and round-1 findings.
2. **Area 1 (`src/storage/**`, 50 `.cpp`/`.c` files, 12,887 rows):** Scanned all `ident`/`log`/`name` rows for whitespace, capitalized words, CSS/regex misclassifications (`HttpTemplate.cpp`), `concat=True` fragments, and single-word arguments to error/message builders (`refusal`, `bad`, `statusName`, `arg`); scanned source for ternaries (`== 1 ?`, `!= 1 ?`, `> 1 ?`), `.join(`, unflagged `+`/`+=` concats, `.toLower()`/mutators, and `.contains`/`.startsWith`/`.compare` calls; audited `message`/`user` rows in HTTP/XML/SSH/API-matching and synthetic test-payload contexts.
3. **Area 2 (`src/platform/**`, 56 `.cpp`/`.c` files, 4,319 rows):** Audited `ident`/`log`/`name` rows for prefixes/labels/single words, checked all `user`/`message` rows against `Q_CLASSINFO`, XML/Lua/shell/INI/`UI_SINKS` (`warning`), and searched all `.cpp` files for self-parse, joins, plurals, and concats.
4. **Area 3 (Headers `**/*.h`, 266 files excluding `fm-api.h`, 1,176 rows):** Inspected every `user`/`message`/`name` row in headers plus `ident` rows with spaces/units/caps/concats, and grepped all headers for `.section`/`.replace`/`.startsWith`/`.contains` self-parse.
5. **Area 4 (`src/cli/**`, 8 `.cpp` files, 1,049 rows):** Audited all 866 `ident` rows (including `QCommandLineOption`/`addPositionalArgument`, stdout/stderr, and concats), inspected all 182 `cli` rows and read `src/cli/main.cpp`, `UpdateInstall.cpp`, `UpdateCheck.cpp`, and `Zsync.cpp` directly.
6. **Area 5 (`src/ui/Tray*.cpp`, `src/ui/NativeTray.cpp`, 5 files, 1,553 rows):** Audited `ident` rows in UI/arg/notification lines, read `TrayCalendar.cpp`, `TrayMenu.cpp`, and key sections of `TrayController.cpp` (`phaseLabel`, `completionMessage`, `failureReason`, notifications) directly.
7. **Area 6 (`extension.js`, `server.py`, `src/app/*.sh`, `AppRun`):** Read all four `src/app/*.sh` scripts and `packaging/appimage/AppRun` in full; audited all template literals, `ident`, and `user` rows in `integrations/gnome/extension.js`; audited all `failure()`, `raise`, `argparse`, `SETTINGS_PAGES`, and non-docstring `agent`/`ident` rows in `tools/mcp/share_mcp/server.py`.

## Objections

1. **agree.** `en.toml` with stable IDs, `%{name}`, CLDR `one`/`other`, `context`, and `translate = false` fits stdlib `tomllib` (Python 3.11+ on every supported distro) and keeps one clean source of truth.
2. **object: use dense integer indices instead of sorted ID hashes, split generated headers, and align the filename.** Since generator and binary share a build (guarded by the catalog hash), a dense `0..N-1` `enum` + `uint32_t offsets[]` table gives O(1) lookup, smaller `.cat` size, and zero collision/binary-search logic (`UINT32_MAX` = fallback for future partial translations). Also emit per-area headers (`strings/storage.h`, etc.) so editing one string doesn't recompile every `.cpp`, and reconcile `putgd-en.cat` (#2) vs `en.cat` (#3).
3. **agree** (with two implementation details): plain-C executables/plugins (`SftpAskpass.c`, `clipboard_keeper_main.c`, file-manager `.so` plugins) have no `QCoreApplication` and don't call `putgd::strings::load()`, and the mmap loader must validate file length and every table offset before dereferencing so a truncated/corrupt `.cat` never triggers `SIGBUS`.
4. **agree.** Ensure the shared list helper handles both `"and"` and `"or"` conjunctions (`FileUploads.cpp`, `HttpWorkerMain.cpp`, `TrayController.cpp`) and 2-item vs 3+-item forms.
5. **object: cover shell notifications and C file-manager plugins explicitly.** `packaging/appimage/AppRun` (`:34,188,194,198,206`) and `src/app/file-manager-script.sh:71` show user-visible desktop notifications/names but cannot call `putgd::strings::load()`, and the C file-manager plugins load into Nautilus/Nemo/Caja without Qt. Generate small build-time `strings.sh` / `strings.h` fragments from `en.toml` (just like GNOME's `strings.js`) or explicitly list the shell notices as out-of-catalog and inventoried.
6. **agree.** Keeping `Error.message` canonical English from the catalog avoids premature IPC/SQLite churn while keeping one catalog source of truth.
7. **agree.** Add round-2 self-parse sites (`HyprlandShortcuts.cpp:237`, `FormatBox.h:25,34,94`, `HttpWorkerMain.cpp:509`, `UpdateInstall.cpp:141`, `TrayController.cpp:451,736`, `TrayMenu.cpp:109`) to that prerequisite PR.
8. **object: tighten scanner rules before seeding `allow.tsv`, and drop exact `count` matching.** Round 2 showed large false-positive classes (`header`/`warning`/`label` in `UI_SINKS`, `Q_CLASSINFO`, HTTP/XML/GStreamer/Lua literals, external-error `contains`/`startsWith` matchers, `statement_bounds` stopping at `}` inside `logging::info`) that would bloat `allow.tsv`. Fix those heuristics first, and key `allow.tsv` by `(path, sha1(text), reason)` (failing only when an entry hits 0 = stale) so adding/removing an identifier occurrence doesn't break unrelated PRs.
9. **agree.** Make `migrate.py --rebase` idempotent and fail loud on ambiguous or unmatched occurrences.
