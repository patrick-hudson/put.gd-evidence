# Council round 1: Claude Opus

## Misses

### 1. Text people or agents read that the map files as `ident`, `log`, `dev` or `name`, or leaves out

- `src/filemanager/fm-api.h:14-15` — `"Upload with put.gd"`, `"Upload encrypted with put.gd"` (`PUTGD_FM_LABEL`, `PUTGD_FM_ENCRYPTED_LABEL`, the Nautilus and Caja menu labels). Missing from the map because `scan.py` puts `fm-api.h` in `SKIP_FILES`. Should be `user`.
- `src/filemanager/CMakeLists.txt:146-155`: CMake builds `kio-entry.h` (`PUTGD_KIO_ENCRYPTED_NAME`, the Dolphin action label used at `kio-plugin.cpp:45,49`) from `packaging/linux/filemanager/kio-servicemenu.desktop`. The label is built at configure time and no scan covers that. Note it as `user` that comes from the `.desktop` file.
- `src/app/file-manager-script.sh:71` (map line 67, reason "code comment text") — `'These items have no local path'`, a notify-send body. Should be `user`.
- `packaging/appimage/AppRun:34` — `Dismiss`, an unquoted notification action label passed to busctl. Missing from the map. Should be `user`.
- `packaging/appimage/AppRun:196,204` — `Name=put.gd AppImage capture` and `Name=put.gd AppImage screen recorder` inside desktop-entry templates. KDE and portal permission prompts show these names. They are filed as `ident` and should be `user`. `AppRun:186` `put.gd screen recorder` (`name`) gets the same fix.
- `src/app/UploadClient.cpp:148` — `"Dismiss"`, a notification action label (`setArguments`). Filed as `ident`, should be `user`.
- `src/app/ErrorLog.cpp:53,207,216,224,227,267` — `"Copied"`, `"Uploaded"`, `"Saved"`, `"Finished"`. These are resolution text the Error log page shows, filed as `ident` through the `resolve` sink. They should be `user`. They are also **stored** in HistoryStore (`resolveErrors`, line 191); see Design 5.
- `src/app/ErrorLog.cpp:134` — `"Couldn't complete this action."`, the fallback message for an Error log entry, filed as `log`. Should be `message`.
- `src/app/LocalServer.cpp:136` — `"Request schemaVersion must be 1"`, filed as `ident` ("identifier list"). Should be `agent` or `message`. The same reason hides `src/editor/EditorCommands.cpp:211` `"remove needs shapeId"`, `src/record/ReviewWindow.cpp:3596,3648` (`editPoint takes delta…`, `frameStep takes delta…`), `src/ui/EditorWindow.cpp:1416` (`redactText takes categories…`) and `src/record/MediaProbe.cpp:89` `"gst_init failed"` (goes out in a JSON `error`). All should be `agent`.
- `src/ui/SettingsWindow.cpp:3659` together with `pageKeys()` at 3658: `pageName()` falls back to the key, so `"General"`, `"Capture"` and `"Advanced"` are the **visible** rail names and page headings (`QLabel(pageName(title))`, line 1035). Every one is filed as `ident` ("settings page key"). Those three need catalog entries, and `pageName` needs a complete table.
- `src/ui/SettingsWindow.cpp:1298` (`For example, \bJIRA-\d+\b`, filed `regex`) and `:1299` (`One per line. Case matters…`, filed `regex`) are placeholder and hint text. Should be `user`.
- Every string that contains `{token}` is filed as `css`, but these are prose: `src/ui/CustomUploaderPanel.cpp:245,262,264,281`, `src/ui/SettingsWindow.cpp:907` (the file-name token help), and `src/storage/http/HttpTemplate.cpp:387,390,391` (import errors). The first two files are `user`, HttpTemplate is `message`.
- File-dialog filter labels go through the `open` sink and are filed as `ident`: `src/ui/EditorWindow.cpp:844`, `src/ui/QrCodeWindow.cpp:79`, `src/ui/TooLargePrompt.cpp:129` (`"PNG image"`), `src/ui/GDrivePanel.cpp:402`, `src/ui/GcsPanel.cpp:83` (`"JSON files"`), and `src/ui/MainWindow.cpp:551,568`, `src/ui/SettingsWindow.cpp:2436` (`"Images"`). Should be `user`.
- `src/ui/SettingsWindow.cpp:4649` `"Working…"` and `:5101` `"Done."` are fallback values of progress/result tables (`value` sink). Should be `user`.
- `src/ui/EditorWindow.cpp:343`: the key names `Shift+arrows`, `Ctrl+arrows`, `Ctrl+Shift+arrows`, `Alt+arrows`, `Alt+Shift+arrows` and `[ / ]` in the editor's shortcut help are filed as `ident`. They contain words, so they should be `user`. `:799,801` `"X"` and `"Y"` are visible field labels.
- `src/record/ScrollBar.cpp:85` (`" px"`), `integrations/gnome/extension.js:443` (`'Display 1'`, `'px'`, `'logical px'`) and `:621` (`` `Display ${index + 1}` ``, filed `css`) are visible units and labels. Should be `user`.
- `src/ocr/CodeReader.cpp:16-19` and `src/ui/EditorWindow.cpp:1337`: `"QR Code"` and the other symbology names are filed as `name`, but 1337 maps them to `"QR code"`, `"Aztec code"` and so on, which are sentence-case `user` words. Keep the ZXing names as `ident` and file the mapped values as `user`.
- `src/app/ErrorLog.cpp:35`, `HistoryModel.cpp:138`, `HistoryWindow.cpp:2115`, `PageComposer.cpp:51-53`: `providerName()` mixes brands with `"Custom uploader"`. That one is `user`, not a name.
- `tools/mcp/share_mcp/server.py:1383,1788` are tool docstrings filed as `log` because they contain the word "log". Should be `agent`.
- `src/filemanager/peony-check.cpp:52,60` compare against the plugin's labels. That is fine for a check helper, but it has to read them from the catalog or it breaks silently.

### 2. Glued fragments, joined lists and plural suffixes (each must become one entry)

- Plural by suffix: `src/core/TextJobProtocol.cpp:340` (`noun + "s"`), `src/storage/http/HttpTemplate.cpp:407` (`parameter%3` with `"s"`), `src/ui/EditorWindow.cpp:1347` (`" word"/" words"`), `:1389` (`" character"/" characters"`), `src/ui/HistoryWindow.cpp:1807` (characters, `" code"/" codes"`), and `src/encrypt/viewer.html:247` (`' item · '`/`' items · '`, filed `ident`).
- Sentences built from parts, none flagged `plural`: `src/app/FileUploads.cpp:130`, `src/app/OperationService.cpp:3321` (`reason+" "` + hint), `:3480` (`"Its"/"Their"` + `" parts keep using storage. "`), `src/ui/HistoryWindow.cpp:1886` (`"Forget key for "+name+"…"`), `:1931`, `:2166-2178`, and `:2574-2626`. The last range is the whole deletion-confirmation builder: `onDeleted`, `them`/`it`, `these(...)`, `start[0].toUpper()`, `" Delete "+these(deletable)+…`, `"If "+which+" can't be deleted, "+…`. It is the largest single rewrite and has to become a set of whole sentences, one per case.
- Lists joined with `", "` and `" and "`: `src/ui/PageComposer.cpp:1318`, `:865` (`"Remove "+names(list)`), `src/ui/HistoryWindow.cpp:2574` (a `join` lambda with `last` = `"and"`/`"or"`), and `src/ui/SettingsWindow.cpp:2251` (`missing.join(", ")+" data is not installed…"`).
- Optional middle fragments: `src/storage/uguu/UguuWorkerMain.cpp:360` (`%3` = `" to https://"`, filed `ident`), `src/storage/http/HttpWorkerMain.cpp:1089` (`"…link (" + fetched.blocked + "). " + …`), `src/ui/SettingsWindow.cpp:1405` (`"Choose " + label + " folder"`), `:2982` (lower-case reason fragments such as `"the disk is full"` placed into a sentence), and `src/ui/TrayController.cpp:476,501,545,562`.
- `integrations/gnome/extension.js:443-446`: the region instructions are template-glued (`context + accept + ' · Esc to cancel\n' + …`).
- Labels glued to details: `src/ui/HistoryWindow.cpp:499` (the detail starts with `failureLabel` and is stripped by prefix) and `packaging/appimage/AppRun:35-36` (`"$1: $2"`).

### 3. Code that parses or compares its own English text (a catalog breaks it)

- `src/ui/TrayController.cpp:505,507,509,511,512` — five `copied.replace(...)` calls on its own notification text (`"copied to clipboard"`, `"Copy the rest from History."` twice, the known regex at 511, `"one at a time."`). The map flags only 511.
- `src/ui/EditorWindow.cpp:571-572` — `summary.startsWith("Private upload to ")`, `"Upload to "`, `.mid(18)`/`.mid(10)`, `endsWith(" · Shared link")`, `chop(14)`. This parses the destination summary with hard-coded lengths.
- `src/record/ReviewWindow.cpp:3841-3843` — `message.startsWith("Cannot open"/"Cannot read"/"Reading"/"The working clip has no video"/"No frame")` parses messages from `ClipExporter.cpp:102,106,462` and `AvSync.cpp`. It should switch on the error code.
- `src/ui/ShortcutEditor.cpp:2124` — `err.message.startsWith("That key")` parses `Settings.cpp:156`, `LabwcBridgeBackend.cpp:367` and `KdeShortcuts.cpp:292`. It should use `shortcut_invalid` and `shortcut_conflict`.
- `src/platform/budgie/BudgieSourceAdapter.cpp:61` — `error.message.startsWith("No window")`.
- `src/storage/http/HttpWorkerMain.cpp:1090` — `fetched.blocked.contains("plain HTTP")` tests text set at line 351.
- `src/ui/HistoryWindow.cpp:1385` — `status_->text()=="Select an item to inspect its files and share link."`
- `src/ui/SettingsWindow.cpp:1799` — `profileLabel_->text()=="Custom uploader"`. Also `:1654` (`"Credentials"`) and `:1462,2728,2729,4338` (`"Forever"` parsed back as a value). The map flags these, but they are behavior fixes, not rewrites.
- `src/ui/Dialog.cpp:461-462` compares **Qt's own** `QColorDialog` English (`"&Pick Screen Color"`). It breaks as soon as qtbase translations load.
- `src/ui/TrayController.cpp:449` strips trailing `'.'`, which assumes English punctuation.
- English-pinned number formatting inside sentences: `src/app/ScrollCaptureService.cpp:179`, `src/record/ScrollBar.cpp:85`, `src/ui/TooLargePrompt.cpp:33,48`.

### 4. Rows filed `user` or `message` that are identifiers

- `src/encrypt/viewer.html:243` — `'use strict'` (filed `user`).
- `src/app/FileManagerIntegration.cpp:35-36,1024` — `"Upload with put.gd"` and `"Upload encrypted with put.gd"` (filed `message`) are also the **file names** of installed Nautilus, Caja and Nemo scripts (`scripts.filePath(scriptName)`, lines 662, 761, 878, 1283). Changing them strands files already installed. The visible label and the file name are the same string, so they have to stay fixed until a migration exists.
- `src/filemanager/peony-menu.cpp:37` — `"put.gd Upload Menu Extension"` is a plugin name, not menu text.

### How I searched

I filtered `map.csv` with Python:
- single capitalized words in every non-`no whitespace` ident reason;
- multi-word text in `ident`/`dev`/`name`/`log`, by reason;
- `css`/`regex`/`format-only` rows that contain prose;
- the reason "identifier list".

I listed every `QHash`/`QStringList`/`std::array` table in `src/ui`, `src/app`, `src/record`, `src/editor` and `src/platform` and compared their per-line categories. I grepped for `==1 ?`/`>1 ?` ternaries that the `plural` flag misses (59 sites, triaged by hand), and for self-parsing (`text()==`, `message.startsWith/contains`, `summary.startsWith`, `.replace("…")`). I compared which files are covered against `git ls-files` for packaging, the legacy file-manager templates, the extension, the viewer and MCP. I read `fm-api.h`, the KIO CMake, AppRun, `file-manager-script.sh`, extension.js 430-630 and viewer.html 190-280.

Not covered:
- `src/storage/*` worker messages beyond a sample;
- `src/platform/kde` and `src/platform/hyprland`;
- `.h` files other than `fm-api.h`;
- the `cli` area's `ident` rows (874);
- `ui/tray` single words;
- the `dev` rows outside `src/filemanager`.

## Design

1. **Mechanism: a custom catalog compiled in, keyed by stable IDs, not Qt Linguist.**
   - The source is one English file, `src/strings/en.toml`, or JSON with ids such as `history.status.uploaded`.
   - At build time a Python generator (Python3 is already `REQUIRED` in `cmake/NativeMetadata.cmake`) emits `Strings.h/.cpp`: one typed function per entry, `S::uploadFailedTo(name, reason)`. Each returns a `QStringLiteral` (static data, no heap, no parse) or substitutes in one pass.
   - Why: no new build dependency (CI images, distros, AUR); most text is non-QObject resident/worker code; source-text keys break on every `voice.md` rewrite; the compiler checks ids and argument counts; English bytes stay identical, so the 183 test assertions pass.
   - Memory: entries are clean `.rodata`. Only touched pages count, and the resident's post-trim unmap already drops them. Emit one function per entry and link with `--gc-sections`, so each of the ~18 binaries keeps only the strings it uses.
   - Reject runtime-parsed JSON: heap and startup cost in every process.

2. **Loading.** English is compiled in, so it can't be missing or damaged, and DEB, RPM, pacman and AppImage install nothing extra. When translations come:
   - Ship a generated binary overlay per language in `/usr/share/putgd/strings/<lang>.bin` (AppImage: `$APPDIR/usr/share/...`), mmap'd and looked up by id hash.
   - Load it only when the locale isn't English.
   - Fall back per entry to English when the file is absent, its header or hash is bad, or an entry's placeholder set differs from English.
   - Qt's own strings (QColorDialog, line-edit menus, `QKeySequence::NativeText`) need `qtbase_<lang>.qm` through a `QTranslator` in `putgd-ui` only. That is a separate, later step.

3. **Placeholders and plurals.**
   - Named placeholders in the source, written `%{name}`, not `{name}`: put.gd already shows literal `{filename}` and `{input}` tokens (CustomUploaderPanel, SettingsWindow:907, HttpTemplate), and `{}` would collide with them.
   - The generator turns names into typed parameters and substitutes in one pass. This also ends the chained `.arg().arg()` hazard, where a value containing `%1` gets substituted again.
   - A plural entry has CLDR `one` and `other` forms keyed by a count parameter, formatted with `QLocale()`. English needs only `one`/`other`, and the schema allows more categories later.
   - Lists go through a `S::list(items, conj)` helper. Don't adopt `QLocale::createSeparatedList` without a `voice.md` decision, because en-US output adds an Oxford comma and changes text.
   - Every site in Misses §2 is rewritten by hand into whole sentences.

4. **What stays out.**
   - Error codes, log lines, JSON keys, test fixtures and brand names (brands live in the source file marked `translate=false`, so the inventory is complete).
   - `viewer.html` keeps its existing `WORDS` table. The generator only reads it so the inventory and check cover it. A later localized viewer is a new pinned viewer with its own tables chosen by `navigator.language`.
   - The GNOME extension: the generator emits `strings.js` beside `extension.js` (its directory is already hashed per build). No gettext.
   - MCP tool descriptions stay English: they are an API for agents.
   - `.desktop` and AppStream files stay in place and are inventoried. Later `Name[xx]=` lines are merged by the generator.
   - File-manager entries are hash-recorded (`FileManagerIntegration.cpp:100-103`, `file-manager-legacy/`) and the script file names are their labels, so they stay frozen until a migration exists.

5. **Agent-facing messages: English at the producer, translated at the consumer.**
   - `Error.message` stays English for agents, logs, diagnostics and **persisted** rows: History errors and the ErrorLog resolution text are stored in SQLite and must not change language with the locale.
   - Producers build messages through catalog functions that return `{id, args, english}`. `Error` carries `textId` and `args` beside `message`. `putgd-ui` renders the id with the current catalog and falls back to `message`.
   - The CLI and MCP keep English.
   - New stored rows keep the id and args. Old rows show their stored English.

6. **CI contract check.**
   - Add `tests/ci/test_strings.py` to the existing contracts group, reusing `scan.py`'s tokenizer.
   - Fail on a literal outside the catalog, tests, log macros and vendored paths when it either has two alphabetic words or is a capitalized word passed to a UI sink, a notification or `Error{}`.
   - Allowlist: `tools/ci/strings-allow.txt`, with lines of `path<TAB>sha1(text)<TAB>reason`, keyed by content and not by line so it survives edits. Seed it from the final map's `ident` and `log` rows, which gives zero false positives on day one.
   - Also check:
     - ids are used and defined;
     - placeholder names match their call sites;
     - plural entries are complete;
     - no catalog result is concatenated with a word literal;
     - no `text()==`, `message.startsWith` or `.replace("<words>")` on displayed text.

7. **Landing.**
   1. Now, in a small ordinary PR: fix the self-parse sites in Misses §3 by switching on codes and state. They are behavior bugs regardless of the catalog.
   2. Merge the in-flight PRs: #2417, #2413, #2443, #2440, #2451, #2435.
   3. Announce a short freeze. Generate one migration PR from nightly head with `tools/strings/migrate.py`. It reads a committed `inventory.json` (decided rows with ids) and rewrites literals by file, text and occurrence index, not by line. It asserts that every rewritten English string is byte-identical, except the hand-rewritten §2 sites, which go in as separate commits before the mechanical one. The PR also turns the CI check on.
   4. Other branches run `migrate.py --rebase`. It finds their new literals with the same rules and gives them deterministic ids (area + slug + short hash). `--check` mode is the CI check.

## Dissent

- I expect another reviewer to recommend Qt `tr()`/`.ts`. I dissent:
  - It adds `qt6-tools` everywhere.
  - Its source-text keys break under the ongoing `voice.md` rewrites.
  - Its contexts don't fit non-QObject resident and worker code.
- Against translating at the producer: stored rows, logs and agents would get mixed languages.
- Against the `{name}` placeholder syntax, which collides with shipped `{filename}` text.
- Against line-number allowlists.
