## Misses

### New classification misses

- `src/storage/sftp/SftpWorkerMain.cpp:129` — "failure" — `statusName()`'s fallback is inserted into the human-facing `sftp_failed` error at line 375; the other branches are already `message` — **message**, currently `ident`.
- `src/storage/sftp/SftpWorkerMain.cpp:585` — "create" — infinitive passed to `refusal()` and inserted after "permission to" / "refused to"; this occurrence is prose, not an operation code — **message**, currently `ident`. The same use occurs at line 894.
- `src/storage/sftp/SftpWorkerMain.cpp:621` — "write" — another human infinitive passed to `refusal()` — **message**, currently `ident`. The test-upload path repeats it at line 917.
- `src/storage/sftp/SftpWorkerMain.cpp:790` — "delete" — another human infinitive passed to `refusal()` — **message**, currently `ident`. Keep unrelated deletion method/status identifiers unchanged. Prefer complete action-specific errors for all three verbs.
- `src/storage/sftp/SftpWorkerMain.cpp:373` — " free)." — displayed disk-space error suffix — **message**, currently `ident`; absorb it into the complete folder/space template.
- `src/storage/sftp/SftpWorkerMain.cpp:691` — " (port " — displayed saved-server mismatch error — **message**, currently `ident`; absorb it into the complete host/port/user template.
- `src/storage/sftp/SftpSsh.cpp:168` — " (agent)" — visible annotation after a key filename in `resolvedLine()` — **message**, currently `ident`. Round 1 reported the builder at line 166, but did not identify this distinct misclassified optional annotation.
- `src/storage/dav/DavWorkerMain.cpp:468` — " left", " quota" — account-quota error fragments surrounding formatted sizes — **message**, currently `ident`; complete variants with/without a total quota are required.
- `src/storage/b2/B2WorkerMain.cpp:289` — "unclassified" — displayed fallback for the second slot of "Backblaze B2 refused the request (HTTP %1, %2)." — **message**, currently `ident`. The separate `serviceCode` detail at line 273 remains **ident**; do not globally rewrite the shared spelling.
- `src/storage/gcs/GcsWorkerMain.cpp:453` — "unclassified" — displayed fallback for the analogous Google Cloud Storage refusal — **message**, currently `ident`. The `serviceCode` detail at line 412 remains **ident**.
- `src/ui/TrayController.cpp:95` — "preparing", "uploading", "finalizing", etc. derived from `phase` — **absent display entries**: the fallback replaces underscores with spaces and capitalizes the state/phase identifier, then `activityLine()` and the tooltip display it. Keep phase/state values as **ident** and add an explicit **user** mapping. Cataloging the literal "Preparing" at line 96 does not cover these generated labels.
- `src/app/file-manager-script.sh:67` — "These items have no local path" — notification body passed to the local `notify()` function, which invokes notify-send or the Notifications D-Bus interface — **user**, currently `ident`. This is ordinary prose, misidentified by the broad identifier-pattern heuristic.
- `packaging/appimage/AppRun:186` — "put.gd screen recorder" — human desktop-entry name passed to `icon_entry()` and written into `Name=%s` at line 164 — **user** with the brand preserved, currently `name`. This is separate from the restricted-permission desktop-entry names already reported in round 1.

### New fragment findings

These are additional grammar boundaries, rather than a repetition of the already flagged literal concatenations.

- `src/storage/http/HttpWorkerMain.cpp:823` — "turn off Secret on its row" / "remove it from Body text" / "write it into the address itself and remove it from Other secret values" — three incomplete clauses substituted into "If that value isn't a credential, %3."; none has `concat` set. Use complete **message** variants with HTTP status and secret label placeholders, rather than treating a placeholder as a translatable verb phrase.
- `src/storage/http/HttpCommon.cpp:113` — `singular(key.left(slash)) + " " + key.mid(slash + 1)` — `secretLabel()` constructs the displayed stored-secret label without a word-bearing literal at this site. The helper's "header", "parameter" and "argument" values at line 43 remain `ident`, although they also reach this label and errors. Use complete **message** label templates for each kind; keep the list keys unchanged. Round 1 found the error builders at 542/543/548/828, not this additional label sink.
- `src/ui/RegionSelection.h:68` — "%1 × %2 %3 · " / "Entire display · %1 × %2 %3 · " — context fragments followed by the independent acceptance instruction; both rows have `concat=False`. Lines 70–75 assemble acceptance, movement, next-display, cancellation and recording-next-step text with optional separators. Treat this as a structured set of complete **user** instruction lines and outer templates. This is the C++ header counterpart of the GNOME builder reported in round 1.
- `src/ui/RegionSelection.h:79` — "No region selected." / "Region %1 × %2 at %3, %4." — `regionDescription()` appends `regionInstructions()` to a separately rendered sentence. The first sentence rows have `concat=False`; include the outer accessible-description composition in the **user** inventory, not only the component literals.

### Self-parse

No new confirmed self-parse site beyond round 1 in the reviewed areas. In particular, `ProviderExchange.cpp:17` classifies Qt/system error text, `SftpSsh.cpp:472–501` classifies OpenSSH stderr, `DavWorkerMain.cpp:1129–1130` classifies server text, and `S3Driver.cpp:210–213` classifies SDK text. Those are external-text parsers, not consumers of catalog output; their patterns must remain identifiers. The tray's state-to-display fallback above is missing display data, not a parser of its own English.

### Clear false positives

- `src/core/ImageFormat.h:13` — "\\x89PNG\\r\\n\\x1a\\n" — binary PNG signature tested against file bytes — **ident**, currently `message`.
- `src/platform/kde/KWinWindows.h:22` — "D-Bus Interface" — Qt `Q_CLASSINFO` metadata key for exporting the object — **ident**, currently `user`.
- `src/platform/wayland/PlasmaDesktopFont.h:40` — "Noto Sans" — fallback font family passed to `QFont`, not displayed copy — **ident**, currently `user`.
- `src/record/SourceDescription.h:18` — "ximagesrc name=src xid=%1 use-damage=false show-pointer=%2 ! video/x-raw,framerate=%3/1" — GStreamer pipeline syntax — **ident**, currently `user`. Same issue for the rectangle pipeline at line 19, appsrc pipeline at line 24, and videocrop clause at line 28.
- `src/record/WaylandAcquisition.h:70` — " ! video/x-raw,max-framerate=0/1" — GStreamer caps clause — **ident**, currently `user`.
- `src/platform/budgie/LabwcBridgeBackend.cpp:51` — "@as []" — typed empty GVariant array serialization for gsettings — **ident**, currently `user`.
- `src/ui/Ui.h:160` — "body" — default typography-role argument to `Ui::label`, not that label's text — **ident**, currently `user`.
- `src/core/PaddleModelManifest.h:20` — "PP-OCRv6 Tiny" — model-pack proper name — **name**, currently `message`; preserve verbatim or mark `translate=false`.

## How I searched

Read both council briefs, the scanner and fold logic, the parsed round-1 findings, and the architecture, voice and memory contracts. Excluded previously reported file/line sites and checked nearby related reports before including new findings. Queried the round-2 map by area, category, single-word shape, header suffix, concatenation flag and identifier-classification reason. Followed suspicious values into source consumers instead of assuming every English-looking token is display copy.

For storage, inspected unknown prose/short-word candidates across the worker/common/provider files, HTTP template/validation/secret-label paths, SFTP refusal/status/resolution builders, and shared provider exchange. Searched comparison/prefix/replacement patterns and plural/list construction; the already reported HttpTemplate plural suffix is not repeated. For platform, examined setup/shortcut/error candidates across KDE, Hyprland, GNOME, Budgie, Wayland and X11, distinguishing key/protocol syntax from display text. Header review included inline display builders and metadata/pipeline tables.

For CLI, screened its `ident` rows, uppercase words and apparent table headers against parser/help and Zsync source. **No new confirmed CLI miss**: e.g. Filename/MTime/Blocksize/Length/Safe are Zsync header keys, not printed table headings; command names, metavariables and flags are syntax. For tray, inspected TrayMenu and phase/activity/notification generation in TrayController plus NativeTray's protocol properties. **No new confirmed TrayMenu or NativeTray miss** beyond round 1; TrayController's generated phase labels are reported above.

Read shell notification/launcher branches and AppRun desktop-entry generation. Screened GNOME extension strings at label and exception sinks and MCP `failure()` / `TextContent` producers. **No new confirmed GNOME-extension or MCP-output miss** beyond round 1: the inspected MCP failures are already `agent`, and its identifiers remain API values. These are source-review convergence observations, not proof that every remaining row is correct. No builds, desktop tests, external services or repository edits were needed. Only this review output was written.

## Objections

1. **agree.** Define placeholder parameter types and the plural count field explicitly in the schema; an English plural entry requires both forms.
2. **agree.** Generation must reject hash collisions and invalid accessor identifiers. Keep the binary format small and versioned; typed signatures must derive from declared parameter types, not names alone.
3. **object: reason.** Checking a build hash in the header does not validate body offsets, lengths, UTF-8 or altered contents. Specify bounded structural validation and a content checksum before lookup. Also settle `putgd-en.cat` versus installed `en.cat`, and resolve prefixes correctly for both bin and libexec helpers. Test installed layouts, relocated AppImages and fallback per executable.
4. **agree.** Preserve canonical English number formatting for producer messages. Do not substitute the user's numeric locale into messages promised as canonical English. The instruction builders above need structured complete lines as well as sentence templates.
5. **object: reason.** The plan has a GNOME JS bridge but no explicit consumer/generation route for shell notification/refusal text or Python failure messages. MCP descriptions may stay Python, but returned failures are a different class. Specify how each remaining shipping-language consumer obtains authored catalog text without starting the resident or a GUI just to report failure.
6. **agree.** Deferring IPC/SQLite changes is reasonable for English only. Keep producer lookup explicitly English when additional locales arrive, until consumer rendering exists.
7. **agree.** Verify the full round-1 self-parse list, not only sites the heuristic marked. Keep external SDK/SSH/server parsers outside this rewrite.
8. **object: reason.** The current scanner misses state-derived labels and `.arg()` grammar fragments and misclassifies executable metadata/pipeline syntax. A seeded allowlist cannot enforce those boundaries. Add representative contract fixtures for these cases and reviewed mappings for implicit display paths before claiming coverage. Forbid runtime transformation of IDs into labels as well as direct literal bypasses.
9. **agree.** Reconcile round-2 findings before generating the final inventory. The migration must fail for unmatched or ambiguous occurrences after rebases; it must not silently infer success from equal literal counts.
