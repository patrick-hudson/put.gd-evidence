# Council review — round 3 (Gemini)

Slice swept: `src/platform/**`, `src/cli/**`, `src/ocr/**`, `src/encrypt/**`, `src/capture/**`, `src/filemanager/**`, `integrations/**`, `tools/mcp/**`, `packaging/**`, `src/app/*.sh`.

Every site below is verified absent from `work/strings/findings.json` (except `src/ocr/CodeReader.cpp:16-19`, where `map_r3.json` flipped input tokens to `user` from an R1 misread, and `src/platform/budgie/BudgieClicks.cpp:185`, where `<default />` remained `user` after the sibling XML snippet was folded).

## Misses

### Misses (unmapped or filed `ident`/`log`/`name`)

- `src/encrypt/viewer.html:266` — `"1:1"` — visible zoom-button label (`WORDS.actual`), filed `ident` (`no whitespace`) — `user`
- `src/encrypt/viewer.html:270` — `"encrypted-file"`, `"file"` — user-facing fallback download filenames in `WORDS` (`defaultFile`/`defaultItem`, matching `src/cli/EncryptCommands.cpp:72` `"encrypted-file"`), filed `ident` — `user`
- `src/encrypt/viewer.html:531-533` — `" (-)"`, `" (+)"`, `" (0)"`, `" (1)"`, `" (Esc)"` — visible tooltip shortcut suffixes appended to `WORDS.*` button titles, filed `ident` — `user`
- `packaging/install.sh:14-24,36,38,43,48-50,60,76,82-83,86,93,95,99,101,111,113,131,134,137,139,141-142,145-147,149,156,166,173,176,178,182,189,213,215-218,223,225,236,245,248,251,265,295,297-298,303,305-306,314,317,325-326,331` — `"Install put.gd for x86_64 Linux..."`, `die`/`note` terminal messages, and `"Run the Omarchy system update now? [y/N] "` — entire public installer script (`https://app.put.gd/install`) is absent from `map_r3.json` — `cli` (or explicit stay-English standalone script, inventoried)
- `packaging/linux/libputgd-caja.caja-extension:5` — `"put.gd maintainers"` — `Author=` metadata shown in Caja's Preferences → Extensions dialog alongside `Name=` and `Description=`, omitted from `map_r3.json` — `user` (or `name`)
- `packaging/arch/PKGBUILD:5,19-31`, `packaging/aur/PKGBUILD.in:6,20-32`, `packaging/linux/CMakeLists.txt:293,296-307`, `packaging/linux/repo/putgd.repo.in:7` — `"Native Linux screen and clipboard sharing"`, `optdepends` descriptions, DEB/RPM `CPACK_PACKAGE_DESCRIPTION`, and DNF repo `name=put.gd (@PUTGD_REPO_CHANNEL@)` — package-manager metadata shown by `pacman`/`apt`/`dnf`, omitted from `map_r3.json` — `cli` / native packaging metadata (inventoried as stay-English)

### Fragments (glued sentences / clause embedding)

- `src/encrypt/EncryptCrypto.cpp:21,130-160` — `"Couldn't encrypt the file: " + what + "."` — `failed(what)` glues 10 lowercase clause fragments (`:130-160`, all `concat=False`) into a wrapper template — `message`
- `src/encrypt/EncryptJobMain.cpp:126` — `"The page request is invalid: " + e.details.value("rule").toString() + "."` — embeds raw `PageBundle.cpp` identifier tokens (`"title"`, `"items"`, `"name"`, `"type"`, `"size"`, `"caption"`, `"manifest"`, `"bundle"`, `"sizes"`) as English error prose — `message`
- `src/encrypt/viewer.html:495` — `(lb.list===pics?WORDS.itemOf(it.n,albumTotal)+". ":"")+(it.caption||it.name)+(tall?". "+WORDS.fitWidthLabel+".":"")` — glued screen-reader announcement (`". "` filed `ident`, `concat=False`) — `user`
- `src/encrypt/viewer.html:531-533` — `WORDS.zoomOut+" (-)"`, `WORDS.zoomIn+" (+)"`, `WORDS.fitLabel+" (0)"`, `WORDS.actualLabel+" (1)"`, `WORDS.close+" (Esc)"` — glued toolbar tooltip strings (`concat=False`) — `user`
- `src/cli/OcrModelDownload.cpp:388-391` — `"Couldn't download %1: %2."` embedding `"HTTP %1"`, `"network error"`, or Qt `NetworkError` text (`concat=False`; R2 only noted `:389` `"network error"`) — `cli`
- `src/cli/OcrModelDownload.cpp:584` — `QStringLiteral("Unknown option ") + arguments[i].left(40)` — glued CLI option error (sibling of `UpdateInstall.cpp:287`) — `cli`
- `src/platform/budgie/BudgieClicks.cpp:226,227,236,237,245` — `"labwc's configuration " + rcPath_ + " does not exist..."`, `"... cannot be written..."`, `"... is over 4 MB and can't be edited."`, `"Cannot read/write labwc's configuration " + rcPath_` — glued path-embedding error templates — `message`
- `src/platform/budgie/BudgieShortcuts.cpp:34,35,50,66` — `"Cannot export " + objectPath + " on the session bus"`, `service + " is already owned on the session bus: " + ...`, `"Hotkeys are unavailable. " + serviceError_ + "."`, `"Hotkeys are unavailable. " + reason + ". " + portalReason + "."` — glued multi-clause error messages (`". "` filed `ident`) — `message`
- `src/platform/budgie/LabwcBridgeBackend.cpp:117,128,147,160,289` — `"Cannot read " + path`, `"rc.xml is not well-formed: " + xml.errorString()`, `"Budgie's labwc configuration " + rc + " does not exist"` — glued path/error templates — `message`
- `src/platform/gnome/GnomeExtensionSetup.cpp:147,150,157,167,172,173,176,183,185,189,192,446` — `"put.gd could not change GNOME's extension list (%1)."` wrapping lowercase `settingsReason` clauses (`:183,185`), `"put.gd could not install its GNOME extension: %1."` wrapping lowercase `installCopy` clauses (`:147-176`), and `:446` `"GNOME Shell could not start the put.gd extension%1"` with `"."` vs `": %1"` (`": %1"` filed `ident`, `concat=False`) — `message`
- `src/platform/hyprland/HyprlandClicks.cpp:105` — `"Hyprland did not run put.gd's Lua bind, so recordings cannot highlight clicks here: " + text` — glued error template — `message`
- `src/platform/hyprland/HyprlandIpc.cpp:53,65,106,144` — `"Hyprland's IPC socket refused the request: " + strerror`, `"Hyprland's IPC reply failed: " + strerror`, `"Cannot connect to Hyprland's IPC socket: " + strerror` — glued error templates — `message`
- `src/platform/hyprland/HyprlandShortcuts.cpp:53,369,422,423,490` — `"Hyprland refused reload: " + ...`, `"Hyprland did not run put.gd's Lua bind (...): " + text`, `"Hyprland refused the bind: " + text`, `"Hyprland already binds this key: " + describeBind(...)` (which can interpolate `:53` `"a Lua bind"`) — glued error templates — `message`
- `src/platform/hyprland/HyprlandSourceAdapter.cpp:88` — `"Hyprland denied screen capture to put.gd. Allow it in your Hyprland configuration: " + rule` — glued error template — `message`
- `src/platform/wayland/ImageCopyCapture.cpp:152` — `name + " was withdrawn by the compositor"` — glued protocol-withdrawal error (`concat=True`) — `message`

### Self-parse / display-as-identity

- `src/app/appimage-login-start.sh:23,64,73` — `"put.gd managed login startup $startup_id"` — systemd user-unit `Description` compared with `[ "$description" = "$watch_description" ]` to identify its own transient unit (exact sibling of `file-manager-launcher.sh:17,57`; `:23` filed `log`) — `selfparse` (`translate=false` identity)
- `src/encrypt/viewer.html:1012` — `e.message===WORDS.badPass` — branches on the caught error's displayed English message to decide whether to re-prompt for a passphrase instead of checking a typed error code/flag — `selfparse`
- `src/filemanager/putgd-peony.json:2` — `"put.gd Upload Menu Extension"` — filed `user` (`manifest name`), but Peony matches plugin metadata `name` to `MenuPluginInterface::name()` (`src/filemanager/peony-menu.cpp:37`, already flagged in `findings.json`) — `selfparse` / `ident`

### Clear false positives

- `src/capture/main.cpp:105` — `"putgd-capture %s\n"` — `--version` banner (sibling of `region_main.cpp:48`), filed `message` — `ident`
- `src/capture/main.cpp:198`, `src/platform/x11/CaptureProcessController.cpp:245`, `src/platform/x11/CinnamonRegionCapture.cpp:153` — `"PNG"` — Qt `QImage::save`/`QImageReader` format token, filed `name` — `ident`
- `src/app/file-manager-script.sh:41` — `"{'urgency': <byte 1>}"` — GVariant D-Bus hint dict passed to `gdbus`, filed `review` — `ident`
- `src/encrypt/EncryptCrypto.cpp:18,19`, `src/encrypt/viewer.html:320,339` — `"put.gd sealed v1 check"`, `"put.gd sealed v1 payload"` — HKDF-SHA-256 v1 wire-format domain-separation constants, filed `message` / `user` — `ident`
- `src/encrypt/EncryptPage.cpp:26-30` — `"connect-src 'none'"`, `"connect-src 'self'"`, `<script id="putgd-sealed" ...>` — CSP directives and HTML template markers, filed `message` — `ident`
- `src/encrypt/EncryptPage.cpp:95` — `"destinationrules::EncryptedForms' default inline limit"` — compile-time `static_assert` message, filed `message` — `dev`
- `src/encrypt/viewer.html:394,422,858` — `"px,0) scale("`, `"px 0px"` — CSS `transform` and `IntersectionObserver` `rootMargin` strings, filed `user` — `ident`
- `src/encrypt/viewer.html:621,622,631,639,640,656` — `"Escape"`, `"Tab"`, `"Home"`, `"End"`, `"Enter"` — DOM `KeyboardEvent.key` values, filed `user` — `ident`
- `src/ocr/CodeReader.cpp:16-19` — `"QR Code"`, `"QR Code Model 1"`, `"QR Code Model 2"`, `"Micro QR Code"`, `"Data Matrix"`, `"Aztec"`, `"Aztec Code"`, `"Aztec Rune"` — ZXing `ToString()` input-matching tokens (returning `"qr_code"`, `"micro_qr"`, `"data_matrix"`, `"aztec"`), NOT display labels (reverses R1's `user` flip in `map_r3.json`, where `:16-17` are `user`, `:18-19` are `name`/`message`) — `ident`
- `src/ocr/Confinement.cpp:35` — `"putgd-ocr's seccomp filter is written for x86_64, the only packaged architecture"` — compile-time `#error` directive, filed `message` — `dev`
- `src/cli/OcrModelDownload.cpp:437` — `"Simulated publication failure before atomic swap."` — test-only fault-injection message (`failPublicationForTesting`), filed `cli` — `dev`
- `src/platform/budgie/BudgieClicks.cpp:185` — `"<default />"` — labwc `rc.xml` XML element, still filed `user` in `map_r3.json` — `ident`
- `src/platform/gnome/GnomeExtensionSetup.cpp:74,116,171` — `"put.gd"` — JSON ownership marker (`managedBy == "put.gd"`), filed `name` — `ident`
- `src/platform/hyprland/HyprlandSourceAdapter.cpp:99` — `"put.gd's own window is active"` — internal `details["reason"]` diagnostic field (while `Error.message` is `focusMessage`), filed `user` — `ident`
- `src/platform/kde/KWinWindows.cpp:42,61` — `R"JS((function () { ... })())JS"` — embedded KWin JavaScript scripts, filed `user` — `ident`
- `integrations/gnome/extension.js:756,758,773,806,810,823,826,833,840` — `"Native tray host unavailable"`, `"Tray registration exceeds bound"`, `"Resident tray item is not unique"`, `"Invalid native tooltip"`, `"Native tooltip exceeds text bounds"`, `"Resident owner changed"`, `"Tray process changed"`, `"Invalid tray title"`, `"Tray identity changed during read"` — internal `TrayTooltipCompanion` exceptions caught and discarded at `:848` (never logged, returned over D-Bus, or displayed), filed `user` — `dev`
- `tools/mcp/share_mcp/__init__.py:1`, `tools/mcp/share_mcp/server.py:1,31,232` — module docstrings and internal `_Omitted` / `utf16_within` helper docstrings (not `@server.tool` docstrings, never sent to MCP clients), filed `agent` — `dev`
- `tools/mcp/share_mcp/server.py:1863` — `"Local stdio MCP adapter for the production put.gd CLI"` — `argparse.ArgumentParser(description=...)` CLI `--help` text, filed `agent` — `cli`

## Files read

- **241** code, header, script, desktop/manifest, and packaging-config files read end-to-end across the slice:
  - `src/platform/**`: 127 C/C++/H files (11 root, 9 `budgie/`, 6 `gnome/`, 12 `hyprland/`, 14 `kde/`, 46 `wayland/`, 29 `x11/`), plus 12 standard Wayland protocol XMLs inspected by header
  - `src/cli/**`: 15 C++/H files
  - `src/ocr/**`: 28 C++/H files (full read on 25; full string-literal audit + targeted read on `Emoji.cpp`, `Recognize.cpp`, `PaddleEngine.cpp`), plus 7 vendored `ort/*.h` and `emoji/*` files inspected
  - `src/encrypt/**`: 10 files (`CompiledViewers.h`, `EncryptCrypto.{h,cpp}`, `EncryptJobMain.{h,cpp}`, `EncryptPage.{h,cpp}`, `PageBundle.{h,cpp}`, `viewer.html`), plus 3 frozen historical `viewers/*.html` headers inspected
  - `src/capture/**`: 1 C++ file (`main.cpp`)
  - `src/filemanager/**`: 14 files (C/C++/H, CMake, plugin JSONs)
  - `integrations/**`: 2 files (`gnome/extension.js`, `gnome/metadata.json`)
  - `tools/mcp/**`: 3 code/project files (`server.py`, `__init__.py`, `pyproject.toml`), plus 1 lockfile (`uv.lock`)
  - `packaging/**`: 37 code/script/desktop/metainfo/CMake/PKGBUILD/systemd/notice files, plus 19 license/key/SBOM/AppImage-inventory files inspected
  - `src/app/*.sh`: 4 shell scripts (`appimage-login-start.sh`, `file-manager-folio-upload.sh`, `file-manager-launcher.sh`, `file-manager-script.sh`)
- Total files in slice: **283** (241 source/script/config files read end-to-end + 42 protocol XML/vendored/license/key/SBOM/frozen-viewer/lock files verified non-UI).
- **nothing else new in my slice**

## Design

1. **agree**
2. **agree**
3. **agree**
4. **agree**
5. **object** — `src/app/file-manager-script.sh`, `file-manager-launcher.sh`, `file-manager-folio-upload.sh`, and `appimage-login-start.sh` cannot source a runtime `strings.sh`: `cmake/App.cmake` embeds them into the binary and `FileManagerIntegration`/`LoginStartup` write standalone copies into per-user XDG directories (e.g. `~/.local/share/nautilus/scripts/...`) that run when the AppImage is not mounted. Only `AppRun` lives beside `$appdir` and can source `strings.sh`. Inline those few shell strings into the embedded script templates at build time (or substitute them when writing the per-user script). Similarly, `packaging/install.sh` is published standalone at `https://app.put.gd/install` (cannot source `strings.sh`; render or inventory as stay-English), and `tools/mcp/share_mcp` runs standalone via `uv`, so its generated failure-string module must either be committed in-package or carry a fallback.
6. **agree**
7. **agree** (including the three newly found self-parse sites above: `appimage-login-start.sh:23,64,73`, `viewer.html:1012`, and `putgd-peony.json:2`).
8. **agree**
9. **agree**
