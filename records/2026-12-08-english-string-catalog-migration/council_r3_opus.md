# Council round 3: Opus (slice `src/ui/**`, `src/editor/**`, `src/record/**`)

Method: I extracted every string literal from all 223 `.cpp`/`.h` files in the slice (26,596
literals) and matched them against `map_r3.csv` by file, line and text. Only escape and
adjacent-literal differences were unmatched, so the map covers the slice. Then I checked every
non-`user` row, every `format-only` row, and a pattern sweep of the whole slice: `==1?` plurals,
`toLower`/`toUpper`, `endsWith('.')`/`chop`, `section`/`split(" · ")`, `text()==`, `tabText`,
`currentText`, `join(", ")`/`" and "`, and noun-slot `.arg(x ? "…" : "…")`. I read every hit in
its source line. I dropped any hit whose line, or a line next to it, is cited in `findings.json`,
including line numbers quoted inside notes. Everything below is new.

## Misses

### Self-parse and display text used as identity (for the prerequisite PR, item 7)

- `src/ui/SettingsWindow.cpp:3660, 3661` — `pageIndex(key)` finds a page by comparing `tabs_->tabText(i)==key`, and `currentPage()` returns `tabText`. Callers pass display words as keys: `showPage("Output")`/`("Advanced")`/`("General")` at `:3081, 3091, 3098–3101, 3656, 3714, 3748`, `pageIndex("Advanced")` at `:1053`, `pageIndex("General")` at `:1967`, `tabText(index)==QLatin1String("Text")` at `:1028`, and `src/ui/MainWindow.cpp:526` `currentPage()=="Output"`. Round 1 caught only the `names` fallback at `:3659`. Once the tab label is translated, every page lookup breaks, including agent `showPage`. — **selfparse**
- `src/record/ReviewWindow.cpp:2942, 2944, 2947, 2948` — rewrites its own error status by English substrings: `raw.contains("No space left")`, `"disk"`+`"full"`/`"space"`, `"Permission denied"` (libc `strerror` text, which is itself localized under `LANG`), keeps `raw.section('\n',0,0)`, then `!contains("save"/"export"/"upload")` before it prepends "Couldn't export the recording: ". — **selfparse** (needs error codes)
- `src/ui/ImageEditor.cpp:285, 286` — `reason.startsWith("Couldn't save the report")` strips its own English prefix, strips leading `.`/`:`, and adds a period. — **selfparse**
- `src/ui/HistoryWindow.cpp:711` — takes the cause of a page failure by cutting the status line: `line.mid(label.size()+3).section(". ",0,0).section(", so ",0,0)`, then chops `.!?…`. This splits English prose on a clause word. — **selfparse**
- `src/ui/HistoryWindow.cpp:110` — `outcomePart()` splits `statusText()` on `" · "` and matches `part+"."`/`part+" ("`. It sits beside round 1's `:106,113` but is a different function. — **selfparse**
- `src/ui/HistoryWindow.cpp:142, 458, 483, 484, 486, 490, 496, 500, 501, 508, 697, 800, 805` — row painting splits composed status and failure text on `" · "` and takes `section(" · ",0,0)` as "the label". `:473, 476` take `part.section(' ',0,0)` (the first word) as the elision floor. A translator can't use `·` inside a phrase, and first-word logic assumes English word order. — **selfparse** (pass a list of parts, not a joined string)
- `src/ui/MainWindow.cpp:77, 80` — capture-output rows are parsed with `text.section(": ",0,0)`/`section(": ",1).split(" · ")` to split names from details. — **selfparse**
- `src/record/Overlays.cpp:600` — `format_->currentText().section(" — ",0,0)` (the same pattern as `FormatBox.h:94`, but a separate site). `:642` — `options_.targetLabel.section(" · ",-1)` measures the last part of a display label. — **selfparse**
- `src/ui/SettingsWindow.cpp:5135` — builds the "unsaved changes" names from `button->text()`/`accessibleName()` cut at `section(':',0,0)`. `:484` — `item.text().section('\n',0,0)`. `:918` — splits the destination state on `" · "`. — **selfparse**
- `src/ui/HistoryWindow.cpp:1568` — `(itemText(choice) or "not recorded").toLower()` lowercases a combo label to embed it in the count note. `:1534` is the same tally without lowercasing. — **selfparse** (re-casing)

### Sentence surgery on embedded messages (needs clause forms, item 4)

- `src/ui/MainWindow.cpp:576` and `src/ui/SettingsWindow.cpp:574` — `chooserFailureText`: `": "+error.left(1).toLower()+error.mid(1)+(endsWith('.')?"":".")`. — **fragment/surgery**
- `src/ui/EditorWindow.cpp:955` and `src/ui/PageComposer.cpp:90` — chop the trailing `.` and lowercase the first letter of a reason to embed it. — **surgery**
- `src/record/ReviewWindow.cpp:2447` — `while(why.endsWith('.')) why.chop(1)`, then embedded in "That change wasn't applied: %1.". — **surgery**
- `src/ui/SettingsWindow.cpp:125` (`endSentence`, used at `:1119, 1127, 1249`…), `:776` (`sentence` lambda), `:713`, `src/ui/ShortcutEditor.cpp:40–43` (`endSentence`), `src/ui/PageComposer.cpp:813` — add a `.` when the message lacks one. — **surgery**
- `src/ui/SettingsWindow.cpp:780` — `fallback[0]=fallback[0].toUpper()` capitalizes a resident message. `:156` `title()`, `:575` `capitalized()` and `src/ui/ShortcutEditor.cpp:31` `title(action)` capitalize words for display. — **surgery**
- `src/ui/HistoryWindow.cpp:2606, 2607` — `start[0]=start[0].toUpper()` on a joined noun phrase from `these()`. — **surgery**
- `src/ui/MainWindow.cpp:138, 146` — "Copy text is unavailable" / `names.value(kind)+" is unavailable on this desktop"+(": "+message or ".")`, with the noun table `{"region","Region capture"},…`. A resident message is glued in after a colon. — **fragment**

### Glued sentences not flagged `concat`, or with pieces filed `ident`

- `src/ui/SettingsWindow.cpp:779` — "The connection test for "+label+" failed." (`" failed."` filed **ident**) + `sentence(detail)`. — **fragment**
- `src/ui/SettingsWindow.cpp:705` — "Saved "+name+" ("+size+") in "+folder+"." (diagnostics package; the tray twin is in findings, this one isn't). — **fragment**
- `src/ui/SettingsWindow.cpp:1111` — `…+")?\n\nReplaces "+image+" with "+target+…` (`" with "` filed **ident**). — **fragment**
- `src/ui/SettingsWindow.cpp:2921` — "Switch to "+channel+" "+version+" (older)" (`" (older)"` filed **ident**). `:5157` — `"Destinations → “"+label+"”"+" (new)"` (`" (new)"` filed **ident**). — **fragment**
- `src/ui/SettingsWindow.cpp:2901, 2904` — " Checked "+time+"." / " Next check "+time+"." — **fragment**
- `src/ui/SettingsWindow.cpp:3557` — "Destination default — "+("private upload"|"shared link"), a lowercase noun slot. — **fragment**
- `src/ui/SettingsWindow.cpp:580` — operation line `action+" · "+op["state"]+" · "+time+" · %1 files"`: the raw state **ident** is shown as a word, and "files" has no plural entry. — **ident leak + plural**
- `src/ui/HistoryWindow.cpp:1365` — `name+(shown?" (Esc)":" (Enter)")` tooltip (filed **ident**). — **user**
- `src/ui/HistoryWindow.cpp:1750` — `message+(reason.isEmpty()?".":": "+reason)` for copy failures. — **fragment**
- `src/ui/HistoryWindow.cpp:1642` — `state+QString(", %1 active: ")+active.join(", ")` and the tooltip `"Add a filter\nActive filters:\n"+…`. — **fragment + list**
- `src/ui/HistoryWindow.cpp:1931` — "An earlier attempt may have left part of the album at "+partials.join(", ")+". Deleting…". — **fragment + list**
- `src/ui/HistoryDrag.cpp:150, 151, 153–155` — `leftOutNotice()`: subject ("It has"/"They have"/"%1 has|have", with `"has"`/`"have"` filed **ident**) + " a local copy." / " only a link." / " no local copy or live link."; plus the noun slot "the link drag"/"the file drag" in "Left out %1 selected files from %2.". No HistoryDrag site is in findings yet. — **fragment + manual plural**
- `src/record/ReviewPanel.cpp:922` — "Set cut %1 to the playhead" with `%1` = "start"/"end". — **noun slot**
- `src/ui/HistoryWindow.cpp:2138` — "Deletes each %1 below…" with `%1` = "file"/"album"/"item". — **noun slot**
- `src/ui/HistoryWindow.cpp:2148–2155` — per-provider deletion effects that take noun phrases with articles and pronoun agreement as arguments: "the selected object(s)", "the selected object version(s)", "the selected file version(s)", "the selected object generation(s)", "each is"/"it is", "their"/"its", "them"/"it". `plural=False`. Each needs one/other entries. — **manual plural + noun slot**
- `src/ui/HistoryWindow.cpp:2166–2178` — `onDeleted` ("in “X”"/"in that album"/"in those albums"), "Items "+onDeleted+" that you didn't select…", `which+" may have "+what+" put.gd can't delete, which deleting "+("it"|"them")+" doesn't take down."`. — **fragment + manual plural**
- `src/ui/HistoryWindow.cpp:2588, 2617, 2625, 2626` — "Check "+destination+"." / "Check "+join(checks,"and")+"."; "If "+which+" can't be deleted, "+stay. — **fragment**
- `src/ui/SettingsWindow.cpp:2251` — `missing.join(", ")+" data is not installed, so that language is|those languages are skipped."`. — **fragment + list + plural**
- `src/ui/TrayController.cpp:116–119` — "%1 uploading", "%1 waiting", "%1 done", "%1 failed", joined with ", " after " · ". These are counts with no plural entry. Round 1 covered only `:113, 114`. — **plural + list**

### Manual plurals whose noun or verb word is filed `ident`

- `src/ui/HistoryModel.cpp:24` `itemCount()` ("item"/"items"); `src/ui/HistoryWindow.cpp:1437, 1440, 1471` (same); `:1570` ("link"/"links", twice); `:1571` ("item(s)"/"file(s)" + "has"/"have"); `:2358` ("page"/"pages"); `:2203` ("file"/"files"); `:2139` ("file"/"files", "them"). — **user, plural**
- `src/ui/EditorWindow.cpp:1472, 1551` ("redaction"/"redactions"); `src/ui/ErrorLogPage.cpp:381, 382` ("entry"/"entries"); `src/ui/MainWindow.cpp:492` ("item"/"items"); `src/ui/PageComposer.cpp:609` ("wasn't"/"weren't"); `src/ui/SettingsWindow.cpp:3590` ("exception"/"exceptions"). — **user, plural**
- `src/ui/HistoryWindow.cpp:2573` — "%1 untitled album (%2)" with `%1` = "the"/"an" (articles filed **ident**). `:2578` — `join(named,"and")`, with the conjunction `"and"` filed **ident** and passed to the local list helper at `:2574`. — **user**

### Count-chosen whole strings with `plural=False` (need one/other entries)

- `src/ui/HistoryModel.cpp:243` ("Finish share link(s)"); `src/ui/HistoryWindow.cpp:1877, 1879` ("Copy link(s)", "Copy links as Markdown"); `:1886`; `:2105`; `:2128`; `:2494, 2495`; `:2587`; `src/ui/PageComposer.cpp:861, 865`; `src/ui/ShortcutEditor.cpp:1499, 1892, 1895` ("…1 hotkey…" one-branch rows); `src/ui/TrayController.cpp:476, 501`; `src/ui/TrayMenu.cpp:154` ("Cancel all uploads…"/"Cancel upload"); `src/ui/FileDialog.cpp:205`. — **plural flag missing**

### Locale-bound display formats filed `ident` (`format-only`)

- Percent: `src/ui/EditorWindow.cpp:162, 787` "%1%", `src/record/Overlays.cpp:150` "%1%", `src/ui/TrayController.cpp:138` " (%1%)". Multipliers: `src/record/ReviewWindow.cpp:1170–1176, 1782, 2693, 4131, 4152` "0.5×"/"1×"/"%1×". Ranges and time: `src/record/FilmstripTimeline.cpp:168` "%1–%2", `:195, 199`, `src/record/Duration.h:9, 14`, `src/ui/HistoryModel.cpp:185`, `src/record/ReviewWindow.cpp:3811`. Badges: `src/ui/HistoryDrag.cpp:177` "99+", `src/record/FilmstripTimeline.cpp:908, 1378` "+%1". These are visible formats (French writes "50 %", German "0,5×"). They need catalog entries or one formatter. — **user** (format)
- `src/ui/SettingsWindow.cpp:2205, 2377` — `QLocale::languageToString(language)+" ("+id+")"`. Qt's `languageToString` is English only, so OCR language names stay English in any locale. Use `QLocale(lang).nativeLanguageName()` or the catalog. — **user** (English from a library)

### Single words and labels filed `ident`

- `src/ui/CustomUploaderPanel.cpp:317` — "URL" row label (no-whitespace rule). — **user**
- `src/record/ReviewPanel.cpp:673` — "Ctrl+Z" in the review shortcut list. `src/ui/HistoryWindow.cpp:548` — "Menu", "Shift+F10" accessible key bindings. `src/record/ScrollCapture.cpp:476` — "Esc" finish-key text. Key names are localized ("Strg" in German). Use `QKeySequence::toString(NativeText)` (round 1 found this only in `EditorWindow.cpp:343`). — **user**
- `src/record/ReviewWindow.cpp:2848, 3978` — default file name "recording."+ext in the save dialog. — **user** (low)

### Clear false positives

- `src/record/MediaProbe.cpp:89` — "gst_init failed" (filed `ident/identifier list`) goes to `diagnostics.gst.error` only. — **dev**, not a misfile worth a catalog entry.

## Files read

223 files (103 `.cpp`, 120 `.h`; the slice has no scripts), each swept end to end with the
literal-to-map match and the pattern sweep above. Every hit was read in its source line. I can't
say "nothing else new in my slice". The misses above are new, and the sweep can still miss
composition through helpers whose operands aren't literals: for example `these()`/`join()` in
`HistoryWindow.cpp:2560–2630` and `PageComposer::names()`. Those regions need a hand pass during
migration, not another scanner round.

## Design

1. **Agree.** External identities (Hyprland descriptions, recording-bar title, unit Description, XDG tokens, script names) must be `translate=false` by schema, not by convention. The generator should reject a translation file that defines them.
2. **Agree.**
3. **Agree**, with one condition. The failure log line must not need the logging system to be ready, because `call_once` can fire during static initialization from static tables. Queue the line, or write it to stderr.
4. **Agree**, and widen the number rule. The UI today mixes `QLocale().toString(count)` (`HistoryModel.cpp:24`, `HistoryWindow.cpp:1437`) with English words, and hard-codes "%1%", "%1×" and "%1–%2". Pick one formatter for UI numbers, percents, multipliers, ranges and durations, and give those formats catalog entries. Keep `QLocale::languageToString` out of the UI.
5. **Agree.**
6. **Agree.**
7. **Agree.** Add the self-parse sites above to that PR: tab-text page keys, ReviewWindow error-text matching, ImageEditor prefix stripping, and HistoryWindow `" · "`/`", so "` splitting.
8. **Agree.** Add checks for `.toLower()`/`.toUpper()`/`[0].toUpper()` and `section`/`split` on catalog output, `contains("…")` on error text, `tabText()`/`currentText()` compared with literals, and `QLocale::languageToString` in UI code.
9. **Agree.**
