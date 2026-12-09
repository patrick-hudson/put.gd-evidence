# Council round 2 — Opus

Everything below is new against `findings.json` (all 208 round-1 entries). I checked each
`file:line` against it before listing.

## Misses

### 1. `src/storage/**`

**Misfiled prose (filed `ident`, should be `message`)**

- `src/storage/http/HttpTemplate.cpp:387` — "The placeholder {%1} requires interactive input while uploading, which put.gd doesn't support." — custom-uploader template check shown in Settings and stored in Error.message — **message** (filed `ident/css` because of `{…}`)
- `src/storage/http/HttpTemplate.cpp:390` — "The placeholder {%1} reads the reply and cannot be used in the request." — same — **message**
- `src/storage/http/HttpTemplate.cpp:391` — "The placeholder {input} cannot be used when reading the reply." — same — **message**
- `src/storage/http/HttpTemplate.cpp:392` — "The placeholder {%1} is not supported." — same — **message**
  (The scanner's `css` rule treats any `{…}` as CSS, so every other `{placeholder}` message could fall into the same trap. Lines 395–419 made it into `message` only because of the "prose in storage" rule.)

**Single words filed `ident` that end up in a sentence**

- `src/storage/http/HttpWorkerMain.cpp:141`, `catbox/CatboxWorkerMain.cpp:109`, `dav/DavWorkerMain.cpp:122`, `uguu/UguuWorkerMain.cpp:105` — "stopped" — the `transportReason()` result for `OperationCanceledError`, placed inside "Couldn't reach X (%1)" — **message**
- `src/storage/sftp/SftpWorkerMain.cpp:129` — "failure" — `statusName()` default, shown in "The server refused to … (%1)." — **message**
- `src/storage/sftp/SftpWorkerMain.cpp:388, 399, 483, 585, 621, 632, 644, 715, 744, 790, 818, 820, 894, 917, 920, 928` — "open", "check", "create", "write", "save", "delete", "create the folder" — verbs passed as `action` to `refusal()`, which builds "The server denied permission to " + action + " " + path (`:367`) and "The server refused to " + action + … (`:375`) — **message**. Each verb needs its own whole sentence, because the verb's position and inflection change from one language to another.
- `src/storage/http/HttpCommon.cpp:43` — "header", "parameter", "argument" (and "secret value") — `singular()`, glued into "each %1 has a name…", "a %1 name is empty…", "the %1 %2 appears twice" (`:542, :543, :548`, and `:829`/`:834` in the .sxcu import) and into `secretLabel()` (`:113`), whose output appears in Destinations lists (`src/ui/CustomUploaderPanel.cpp:473, 486, 614`) and in worker messages (`HttpWorkerMain.cpp:503, 509, 822, 902`, `HttpImport.cpp:44`) — **message**, plus a noun table with articles
- `src/storage/http/HttpCommon.cpp:111` — "request body" — `secretLabel()` for the data key; glued in the same way — **message**
- `src/storage/dav/DavWorkerMain.cpp:1388` — `removed["status"].toString("unknown")` — a raw status ident ("changed", "unknown") is placed in "The test file X was left on the server (%1). Delete it there." — an **ident leaking into a message**. It needs a status→words map.
- `src/cli/UpdateInstall.cpp:102` — "There's no " + options.channel + " release yet" — the raw channel id (`nightly`/`stable`) is glued in as a word — ident leak plus **fragment**

**Glued pieces filed `ident` on lines the map already marks as concat**

- `src/storage/dav/DavWorkerMain.cpp:468` — " left", " quota" — "Nextcloud refused the file because this account has %1 left[ of its %2 quota]." — **message fragment**
- `src/storage/sftp/SftpWorkerMain.cpp:373` — " free)." — "…no room for this file in %1 (%2 free)." — **message fragment**
- `src/storage/sftp/SftpWorkerMain.cpp:691` — " (port " — "This file was uploaded to %1 (port %2) as %3, but…" — **message fragment**
- `src/storage/sftp/SftpWorkerMain.cpp:959` — "HTTP " — "…didn't open (HTTP %1)" — **message fragment**
- `src/storage/sftp/SftpSsh.cpp:167–170` — " with key ", " (agent)", " with the agent's keys", " with a password" — the rest of `resolvedLine()`, a five-piece sentence. Round 1 listed only `:166`. " (agent)" is filed `ident` — **message fragments**

**Composition through helpers (not `+`, so the `concat` flag misses all of them)**

- `src/storage/worker/ProviderExchange.cpp:27–31` + callers `b2/B2Provider.cpp:81`, `dav/DavProvider.cpp:127`, `gcs/GcsProvider.cpp:95`, `catbox/CatboxProvider.cpp:118`, `http/HttpProvider.cpp:153`, `dropbox/DropboxProvider.cpp:674`, `gdrive/GDriveProvider.cpp:583`, `uguu/UguuProvider.cpp:67`, `ProviderExchange.cpp:122` — `unconfirmedEnding(method, mutation, place, upload)`: the ending (", so the file may already be deleted. Check " + place + " before…") is appended to a head the caller writes separately, and `place` is a noun phrase ("the bucket", "the server", "your Uguu server", or a brand name). Every method×place pair has to become a whole sentence — **fragment**
- `src/storage/worker/ProviderExchange.cpp:20–25` — `startFailureMessage()`: subject + " right now. Try again." / subject + ". Try again, or reinstall…". The subject comes from `ProviderExchange.h:25` and from each provider's `startMessage` — **fragment**
- `bad()`/`fail()` prefix helpers: a fixed head ("Invalid Dropbox settings: ", "Invalid %1 settings: ") followed by a lowercase clause:
  `dropbox/DropboxCommon.cpp:158` (+ clauses `:162–183`), `gdrive/GDriveCommon.cpp:132–156`, `gcs/GcsCommon.cpp:128–140`, `b2/B2Common.cpp:37–49`, `dav/DavCommon.cpp:37–45, 92, 109, 116–117`, `catbox/CatboxCommon.cpp:86–104` (`fail`), `uguu/UguuCommon.cpp:107–136`, `sftp/SftpWire.cpp:144, 150`, `http/HttpCommon.cpp:512–534` — **fragment**. In each case the clause is the catalog entry and the head is the shared sentence frame.
- Network-reason clause tables, copied five times with small differences: `http/HttpWorkerMain.cpp:133–142`, `catbox/CatboxWorkerMain.cpp:101–110`, `dav/DavWorkerMain.cpp:114–123`, `uguu/UguuWorkerMain.cpp:97–106`, `b2/B2WorkerMain.cpp:194–195`, and `sftp/SftpWorkerMain.cpp:124–129` (`statusName`) — lowercase clauses that go into "(%1)" — **message**. These belong in one shared `net.reason.*` area.
- `src/storage/s3/S3Driver.cpp:106–124` — `unsupportedGuidance()`: a lowercase request phrase ("the check for an existing file of this name (HEAD)") placed in a sentence frame — **fragment**

**Self-parse (own text rewritten at runtime)**

- `ByteSize::labels()` call sites that rewrite " MiB"→" MB" inside put.gd's own sentences: `src/storage/s3/S3Driver.cpp:85, 112, 134, 135, 2115, 2117, 2119`; also `src/core/Settings.cpp:503, 520`, `src/core/SettingsService.cpp:26, 29, 100`, `src/client/SessionClient.cpp:123`, `src/app/LocalServer.cpp:116`. Round 1 listed only the helper (`ByteSize.h:116`). The catalog should just say "64 MB", or take `%{size}`, and the helper should go.

**False positives (`message` that is really protocol/ident)**

- multipart/HTTP bytes: `catbox/CatboxWorkerMain.cpp:194, 197, 201`; `http/HttpWorkerMain.cpp:588, 590, 591, 594`; `uguu/UguuWorkerMain.cpp:191, 194`; `gcs/GcsWorkerMain.cpp:746, 747, 756, 910, 1369`; `gdrive/GDriveWorkerMain.cpp:807, 809, 810, 812, 1256, 1317, 1341, 1458, 1910, 2229, 2231, 2242, 2270, 2403`; `dropbox/DropboxWorkerMain.cpp:839, 841, 842, 844`; `dav/DavWorkerMain.cpp:544` — **ident**
- HTML skeleton `dropbox/DropboxWorkerMain.cpp:854`, `gdrive/GDriveWorkerMain.cpp:822` — **ident** (its title, heading and body arguments are correctly `message`). Note: the page has no `lang` attribute, so a translated page will need one.
- shell commands shown to the user: `dav/DavWorkerMain.cpp:139, 140, 141` (`sudo cp … update-ca-trust`) — keep them in the catalog only as `translate=false` or as a `%{command}` argument, never as translatable text.

**Checked and correct:** `SftpSsh.cpp:472–532` and `DavWorkerMain.cpp:1129–1130` parse ssh's and the server's English, not put.gd's own text. That is fine for the catalog (ssh output is not gettext-localized). `ProviderExchange.cpp:17` compares locale-matched strerror text with Qt's string, which also comes from strerror, so it stays correct under any locale.

### 2. `src/platform/**`

**Self-parse (cross-process identity carried in display text) — new and serious**

- `src/platform/hyprland/HyprlandShortcuts.cpp:236` — `description(action) = "put.gd: " + label` with label from the table at `:18–20` or `Settings::actionLabel`. It is the **identity** of put.gd's binds inside Hyprland: the code compares it against Hyprland's live bind list at `:251, :272–273, :280, :435`, and `ownDescription()` at `:237` checks the prefix. If the labels are translated, or a translation changes, put.gd stops recognizing its existing binds and leaves duplicates behind. The fix is a stable id in the description (for example `put.gd:region`) or a separate match key — **selfparse**
- `src/platform/hyprland/HyprlandClicks.h:28` + `HyprlandClicks.cpp:13` — "put.gd: click highlight" — the bind description is compared with `==` to find put.gd's own click binds — **selfparse / translate=false**
- `src/platform/budgie/LabwcBridgeBackend.cpp:374` — "put.gd: " + label written as the Budgie keybinding name — display only (identity is the dconf path prefix `:22`), but it is a **fragment**: "put.gd: %{action}"
- Duplicate label tables `hyprland/HyprlandShortcuts.cpp:18–20` and `budgie/LabwcBridgeBackend.cpp:27` copy `Settings::actionLabel` (`src/core/Settings.cpp:117–123`). They should be one catalog id set, not three.

**False positives (filed `user`/`message`, really code)**

- Lua: `hyprland/HyprlandClicks.cpp:58, 61, 66, 133`; `hyprland/HyprlandShortcuts.cpp:239, 244`; `hyprland/HyprlandSourceAdapter.cpp:84` (shown inside the `:88` message, so it should be a `%{rule}` argument, not translated) — **ident**
- labwc XML: `budgie/BudgieClicks.cpp:115, 165, 170, 185` — **ident**
- command line: `budgie/LabwcBridgeBackend.cpp:43` (`dbus-send …`); GVariant `budgie/LabwcBridgeBackend.cpp:51` (`@as []`) — **ident**
- `Q_CLASSINFO("D-Bus Interface", …)`: `budgie/BudgieClicks.cpp:120`, `budgie/BudgieShortcuts.cpp:17`, `kde/KWinWindows.h:22` — **ident**
- `kde/KWinCapture.cpp:30` "[Desktop Entry]" — **ident**
- `budgie/BudgieClicks.cpp:258` "watching" — log field key — **ident**
- `x11/NativeRegionOverlay.cpp:491`, `wayland/LayerShellRegionOverlay.cpp:220` — `regionDebugLog(...)` — **log** (the scanner's log-sink list lacks `regionDebugLog`)
- `wayland/region_main.cpp:48` "putgd-region %s\n" — version banner — **ident**
- `NativeSession.h:25–148` "Cinnamon", "KDE", "GNOME", "Budgie", "Hyprland" in `compare` — XDG_CURRENT_DESKTOP tokens — **ident**, not `name`. Translating them would break session detection.

**Fragments** not covered in round 1 (round 1 had only `LabwcBridgeBackend.cpp:145` and `PortalGlobalShortcuts.cpp:77`): `budgie/BudgieShortcuts.cpp:34–35, 50, 66` ("Hotkeys are unavailable. " + reason); `budgie/BudgieClicks.cpp:226–245`; `budgie/LabwcBridgeBackend.cpp:117, 128, 147, 160, 289`; `hyprland/HyprlandIpc.cpp:53, 65, 106, 144`; `hyprland/HyprlandShortcuts.cpp:369, 422, 423, 490` (with `:53` "a Lua bind" as a noun-phrase argument); `wayland/ImageCopyCapture.cpp:152`.

The platform ident rows with two or more words are clean: the only ones are logs, and a KWin script at `kde/KWinWindows.cpp:42`. Key-name tables (`GnomeAdapter.cpp:56`, `LabwcBridgeBackend.cpp:29–32, 102`, `HyprlandShortcuts.cpp:22–25`) are keysym idents and are correctly `ident`.

### 3. Headers (`**/*.h`, not `fm-api.h`)

- `src/record/Overlays.h:33` — "put.gd recording controls" — the recording bar's window title, matched by the GNOME extension (`integrations/gnome/extension.js:163, 1710`, `window.get_title() === RECORDING_BAR_TITLE`). Also set at `src/record/Overlays.cpp:398` and `src/record/ScrollBar.cpp:25`. If the title is translated, GNOME no longer places the bar — **selfparse / translate=false** (or match a stable WM class instead)
- `src/ui/RegionSelection.h:66–74` — the region hint line built from 8 pieces (" · ", "Drag to select · ", " · Tab next display", " · Esc to cancel\n", "\nStart recording comes next"). Round 1 listed only `:64` (px) — **fragment**. The extension mirrors it (`extension.js:443–448`), so both should come from the same ids.
- False positives: `src/record/SourceDescription.h:18, 19, 24, 28` and `src/record/WaylandAcquisition.h:70` — GStreamer pipelines filed `user` — **ident**; `src/ui/Ui.h:160` "body" — type role — **ident**
- No other new header misses: the ident rows with one or two lowercase words are enum/JSON tokens (`CaptureStyle.h`, `FormatBox.h`, `Settings.h`, `WindowButtons.h`, etc.).

### 4. `src/cli/**`

- The 920 `ident` rows contain **no** human sentences. They are JSON keys, error codes, option names and phase ids. The phase ids (`verifying`, `fetching`, …) are mapped to words in `SettingsWindow.cpp:2938–2941`, so they are correctly `ident`. Convergence signal for the cli area.
- `src/cli/Minisign.cpp:18, 62, 74` — "untrusted comment:", "trusted comment:" — minisign file-format markers filed `cli` — **ident** (translating them breaks signature verification)
- `src/cli/main.cpp:31–35, 80–85`, `EncryptCommands.cpp:129–130, 216–218` — QCommandLineOption value names "text", "id", "file", "path", "duration", "PATH...", "ID[:CAPTION]..." and positional syntax "share|inspect", all filed `ident`. They are printed in `--help` as `<text>`. A decision is needed: freeze them, or make them `cli`. QCommandLineParser's own "Usage:", "Options:" and "Displays help…" come from qtbase's translations and are outside the catalog.
- `src/cli/UpdateInstall.cpp:102` — see storage (channel id glued in).
- `src/cli/UpdateCheck.cpp:58` "NetworkError %1", `OcrModelDownload.cpp:389` "network error" — a sixth and seventh copy of the network-reason vocabulary.

### 5. Tray (`src/ui/Tray*.cpp`, `NativeTray.cpp`)

- `src/ui/TrayController.cpp:95–96` — unknown phase id → `replace('_',' ')` + capitalize → shown as text. This **turns identifiers into English**; any new phase id appears untranslated — **ident→UI**. It should fall back to a fixed catalog string.
- `src/ui/TrayMenu.cpp:109` — `recording.size() <= 7 ? recording.toLower()` — lowercases displayed text (wrong for German nouns). It sits beside round 1's 101–108 self-parse — **selfparse**
- `src/ui/TrayController.cpp:566–574` — "%1 files uploaded, but " / "Uploaded, but " + link; "%1 of %2 files uploaded. " + "%1 failed" + ": " + cause; " A local copy was saved." / " %1 local copies were saved." (plural with a single `==1` test); " Click to open in browser." — **fragment/plural** (round 1 stopped at 563)
- `src/ui/TrayController.cpp:1157–1162` — the diagnostics notification: file name + " (" + size + ") in " + folder + "." + " Uploaded to %1" / " (no link available)." / " Not uploaded: " + reason — **fragment**
- `src/ui/TrayController.cpp:1130` — "put.gd " (filed `name`) + version + " is available…" — **fragment**
- `src/ui/TrayController.cpp:1181` — "Restart " + fileManagerName(name) — notification button — **fragment**
- False positives: `src/ui/NativeTray.cpp:660, 664, 666` (D-Bus introspection XML), `:163` (PNG magic), `:120` "Control"/"Alt"/"Shift"/"Super" (dbusmenu `shortcut` property tokens per the spec) — all **ident**
- Single words: nothing else new. The ident words in the tray (`uploading`, `failed`, `turkey`, `is`, `ssv`…) are states, glyph names and D-Bus signatures.

### 6. Extension, MCP, launchers

- `integrations/gnome/extension.js:621` — `Display ${index + 1}` — filed `ident/css`, but it is shown (passed to `RegionSelection.instructions` and the accessible description) — **user**
- `integrations/gnome/extension.js:626–627` — "Region %1 × %2 at %3, %4." / "No region selected." + " " + instructions — **fragment** (the ` ${instructions}` piece is filed `ident`)
- Scanner: `extension.js:443` is mis-lexed. Nested template literals split into garbage rows (`'${outputs.length > 1 ? '`). The CI check will need a real JS tokenizer for nested `${…}`.
- `tools/mcp/share_mcp/server.py`: the returned texts (`failure(...)` at `:27, 350, 357, 377, 497, 499, 962, 964`) are all already `agent`. **Nothing new.** `:330` is a Python `ValueError` raised at construction, not text for the agent — **dev**.
- `packaging/appimage/AppRun:198` "put.gd AppImage capture", `:205` "put.gd AppImage screen recorder" — `Name=` inside printf desktop-entry templates, filed `ident`; `:186` "put.gd screen recorder" filed `name`. On KDE these names appear in the task manager, the window switcher and KWin's permission UI — **user** (or an explicit "native, untranslated" decision, as for `.desktop`)
- `src/app/file-manager-launcher.sh:17, 57` — "put.gd file manager integration $integration_id" — a systemd unit Description that `:57–59` **compares** to decide ownership — correctly `ident`, but it is self-parse and must stay frozen. Mark it in the allowlist reason.
- `src/app/*.sh` other text: `say()` goes to stderr only (logs). `file-manager-script.sh:71` is already known. **Nothing else new.**

### 7. Tripped over outside the six areas: sentence surgery (self-parse class)

Code that chops or adds a trailing ".", or changes the case of the first letter, so that one catalog message can be embedded in another. This assumes English punctuation and casing (it breaks for "。", for German nouns, and for scripts with no case):

- chop/add ".": `src/core/Settings.cpp:21`, `src/ui/ShortcutEditor.cpp:42`, `src/app/HistoryService.cpp:360`, `src/app/OperationService.cpp:3462`, `src/record/ReviewWindow.cpp:2447`, `src/ui/ImageEditor.cpp:287`, `src/ui/PageComposer.cpp:90, 813`, `src/ui/SettingsWindow.cpp:125, 574, 713, 776`, `src/ui/MainWindow.cpp:576`, `src/storage/uguu/UguuWorkerMain.cpp:234`
- lowercase/uppercase first letter: `src/ui/EditorWindow.cpp:955`, `src/ui/PageComposer.cpp:90`, `src/ui/MainWindow.cpp:576`, `src/ui/SettingsWindow.cpp:574, 780`, `src/ui/TrayController.cpp:451`, `src/ui/HistoryWindow.cpp:2606`, `src/record/ReviewWindow.cpp:3123`
- `src/record/ReviewWindow.cpp:3123` also does `shown.startsWith(title + ": ")` and strips the title from its own composed message — **selfparse**
- `src/ui/AboutWindow.cpp:102, 126` — `caption(key)` turns build-manifest JSON keys (camelCase) into displayed labels ("gitCommit" → "Git commit") — **ident→UI**; it needs a key→id table
- `src/core/SensitiveText.cpp:5–24` — `describeSensitive()` builds "a card number"/"3 card numbers", picks the "a"/"an" article, and joins with ", " and " and " — **fragment + plural + list**. It is the core of the redaction notices.
- `src/ui/CustomUploaderPanel.cpp:124` — `titled(noun_)` capitalizes a noun for display — **fragment**

## How I searched

- Built helpers on `map_r2.json` minus every `(file, line)` in `findings.json`:
  1. two or more words in `ident/log/name/dev`;
  2. capitalized single words in those categories;
  3. same-line join: a `user/message/cli` row with `concat=True` on a line that also has an `ident/name` row starting or ending with a space, or a bare word (finds the other half of a glue);
  4. lowercase-start `message/user` rows with `concat=False` (finds clauses composed through helpers), grouped by file and `context`;
  5. `user/message/cli` rows containing `< > { } ; =`, `hl.`, `--`, `\r`, `! video/` (code false positives).
- Read every hit in the source.
- Grepped for: `== 1 ?` plurals; `.message.(contains|startsWith…)`; `endsWith('.')`; `[0].toLower/toUpper`, `left(1).toUpper`; `title() ==` / `get_title()` / `description` comparisons; `ByteSize::labels`; `return "word";` tables; `refusal(…"verb")`; `printf/addOption` in the cli; `notify-send` and `say()` in the shell scripts; `failure('…')` in the MCP server.
- Read in full: `ProviderExchange.cpp`, `cli/main.cpp`, `HttpCommon.cpp:530–610`, `SftpWorkerMain.cpp:360–380`, `TrayController.cpp:553–575, 1150–1183`, `HyprlandShortcuts.cpp` (labels, description, conflict state), `AppRun:180–210`, `file-manager-script.sh`.
- Not covered: `src/ui/**` other than the tray (except the sentence-surgery grep), `src/record/**` .cpp, `src/editor/**`, viewer.html, AppStream.

## Objections

1. **Agree.** Add `translate=false` for code snippets inside messages (Lua rules, `sudo` commands, minisign markers), passed as `%{…}` arguments.
2. **Object (small):** don't emit one big fallback array. Emit one `constexpr` per id in each area's header. Then `--gc-sections` keeps only the strings each of the ~18 executables uses, and workers don't each carry the whole UI catalog. With a single array, every binary embeds all of it.
3. **Object:** "right after `QCoreApplication`" misses real paths. `putgd-cli --version-json`, `isOcrModelDownloadMode`, `runInstallMode` and the encrypt job all return before or without one. Namespace-scope `static const QHash` label tables (`HyprlandShortcuts.cpp:18`, `LabwcBridgeBackend.cpp:27`) and `constexpr` titles also initialize before `main`. Make lookup self-initializing (`std::call_once` on first use), so no executable can call it too early. Keep an explicit `load()` only for the hash check and the log line.
4. **Agree**, and add one rule: no sentence surgery. Messages are never chopped, re-cased or re-punctuated to be embedded (§7 lists 22 sites). Where one message sits inside another, the inner one has a clause form in the catalog, or the outer one uses it as a separate sentence. Delete `ByteSize::labels`. `describeSensitive` uses the list helper plus plural entries; no "a"/"an" logic.
5. **Agree**, with one requirement: strings that act as identities outside put.gd must be frozen (`translate=false`) or replaced by stable ids before any translation. That covers Hyprland bind descriptions, the recording-bar window title, the systemd unit Description and the XDG desktop tokens. The OAuth browser pages need `lang`. AppImage desktop-entry `Name=` needs the same decision as `.desktop`.
6. **Agree.** Put the five or more network-reason tables and the `bad()` heads in shared `storage.*` entries.
7. **Agree.** Add to that PR: Hyprland description identity, recording-bar title, `ReviewWindow.cpp:3123`, `TrayMenu.cpp:109`, `TrayController.cpp:96`, `AboutWindow.cpp:102`, `DavWorkerMain.cpp:1388` and `UpdateInstall.cpp:102` (ident leaks).
8. **Object:** seeding the allowlist with `log` rows keyed by sha1(text) means every log rewording edits `allow.tsv`. Exempt log sinks by call (`logging::*`, `qWarning`, `regionDebugLog`, shell `say`), and use the allowlist only for residual idents. The JS lexer must handle nested template literals (`extension.js:443`). Add a check that fails on `endsWith('.')`/`[0].toLower()` applied to catalog output.
9. **Agree**, with the scale stated up front. The map has 1,073 lines glued with `+`, and that is before counting helper-composed clauses (§1 of my misses), so the hand rewrite is the bulk of the migration PR. The 183+ English-text test assertions must move in that same PR.
