## Misses

Reviewed against the supplied `map.csv` and source, read-only except for this report. Entries below distinguish misclassified display literals from English-dependent logic and incomplete formatting units. A literal used only to compare a displayed label is a logic dependency, not itself another translation entry.

Misclassified display text:

- `src/ui/CustomUploaderPanel.cpp:292` — "Files" — file acceptance checkbox, not the GNOME Files brand — **user** (currently **name**).
- `src/ui/HistoryWindow.cpp:1537` — "Files" — count field in the multiple-selection summary — **user** (currently **name**).
- `src/ui/ErrorLogPage.cpp:236` — "Resolved: " and "Open" — `Qt::AccessibleTextRole` text for error status — **user** (currently **ident**); the resolved form needs a complete placeholder entry.
- `src/ui/SettingsWindow.cpp:4649` — "Working…" — fallback progress message passed through `progress.value()` to `setupFeedback()` — **user** (currently **ident**).
- `src/ui/SettingsWindow.cpp:5079` — "Folder " — beginning of the displayed folder-creation result — **user** (currently **ident**); merge with the path and completion text.
- `src/ui/SettingsWindow.cpp:5101` — "Done." — fallback completion message through `results.value()` — **user** (currently **ident**).
- `src/ui/SettingsWindow.cpp:3659` — "General", "Capture", "Advanced" — **absent as explicit display values**: `names.value(key,key)` returns the stable key itself for these pages. Add distinct **user** entries while preserving the existing keys as **ident**. The key literals at `3658` must remain unchanged.
- `src/record/ScrollBar.cpp:100` — "Auto-scrolling" — live capture bar status returned by `words()` — **user** (currently **ident**).
- `src/ui/HistoryModel.cpp:346` — " transferred" — live upload status suffix — **user** (currently **ident**).
- `src/ui/HistoryModel.cpp:403` — " failed" — destination-specific failure sentence suffix — **user** (currently **ident**).
- `src/ui/HistoryModel.cpp:461` — " upload", " capture" — names displayed for operation-only History rows, passed through JSON `name` — **user** (currently **ident**).
- `src/core/DestinationRules.h:60` — " files", "files" — noun embedded in the `destination_object_too_large` error — **message** (currently **ident**).
- `src/core/DestinationRules.h:61` — "is" — verb inserted into that error's `%2` slot — **message** (currently **ident**).
- `src/core/DestinationRules.h:80` — " files ", "files " — nouns embedded in encrypted size-limit errors — **message** (currently **ident**).
- `src/encrypt/viewer.html:247` — " item · ", " items · " — visible album count, including the singular/plural distinction — **user** (currently **ident**, `plural=False`).
- `src/encrypt/viewer.html:268` — " of ", ", item " — lightbox position and action accessibility sentences — **user** (currently **ident**).
- `src/encrypt/viewer.html:269` — ", item " — zoom-trigger accessible label — **user** (currently **ident**).

Formatting units the literal inventory does not fully represent (category shown is the resulting complete message):

- `src/ui/ErrorLogPage.cpp:236` — "Resolved: " + resolution — accessible status sentence — **user**, one `%1` entry.
- `src/ui/SettingsWindow.cpp:5079` — "Folder " + path + " created. Test again to check uploads there." — **user**, one `%1` entry.
- `src/ui/SettingsWindow.cpp:5101` — result + " Changes save automatically." — **user**, complete result variants or separate independent messages; do not translate an English leading-space suffix as a reusable grammatical unit.
- `src/ui/HistoryWindow.cpp:620` — "Created " + timestamp — tooltip — **user**, one placeholder entry.
- `src/ui/HistoryWindow.cpp:622` — "More actions for " + record name — tooltip — **user**, one placeholder entry.
- `src/ui/HistoryWindow.cpp:1523` — "Remove " + lowercased filter label + " filter" + optional value — accessible action — **user**, complete variants with placeholders; English lowercasing is part of the problem.
- `src/ui/HistoryWindow.cpp:2265` — name + " is handled by a newer deletion. Its History entry shows that one." — **user**, one placeholder entry.
- `src/ui/HistoryWindow.cpp:2267` — "Deleting " + name + " from " + destination + "…" — **user**, two placeholders.
- `src/ui/HistoryWindow.cpp:2268` — "Couldn't delete " + name + " from " + destination + reason/state variants — **user**, complete variants; raw status identifiers need an explicit display mapping.
- `src/ui/HistoryWindow.cpp:2284–2285` — "Deleted " + name + " from " + destination versus "Deleted %1 files from their destinations." — **user**, count-aware complete messages, retaining the named-file detail in the singular case.
- `src/ui/HistoryModel.cpp:344–346` — count-status pieces joined by commas and attached to upload percentage/bytes — **user**, catalog the count phrases and the outer status templates; use plural-capable entries where translated grammar requires them.
- `src/ui/HistoryModel.cpp:403` — "Upload to " + destination + " failed" — **user**, one complete entry.
- `src/ui/HistoryModel.cpp:461` — friendly action + " upload"/" capture" — **user**, map action IDs to complete operation names; a translated action label cannot safely serve as an English noun modifier.
- `src/core/DestinationRules.h:60–62` — `%1 %2 %3. %4 accepts %5 up to %6.` with independent "is"/"may be about" and extension + " files" — **message**, complete known/estimated and typed/all-files variants, with extension/value placeholders.
- `src/core/DestinationRules.h:80–85` — first sentence + destination + extension + " files " inside `%1 %2 accepts %3up to %4.` — **message**, complete grammatical variants rather than trailing-space noun fragments.
- `src/encrypt/viewer.html:247` — `n+(n===1?" item · ":" items · ")` — **user**, plural count template.
- `src/encrypt/viewer.html:249` — "Decrypting… " + percent + "%" — **user**, placeholder template.
- `src/encrypt/viewer.html:264` — "Download " + name — **user**, placeholder template.
- `src/encrypt/viewer.html:266` — "Zoomed to " + percentage — **user**, placeholder template.
- `src/encrypt/viewer.html:268` — "Item " + index + " of " + total; action + ", item " + number — **user**, two complete templates.
- `src/encrypt/viewer.html:269` — zoom label + ", item " + number + ", " + dimensions; zoom label + ", " + dimensions — **user**, complete accessibility templates. All these viewer-script rows currently have `concat=False`; JavaScript function expressions need review beyond a literal scan.

English text used as logic (retain stable state/action codes independently before migration):

- `src/ui/HistoryWindow.cpp:660` — "Retry ", "Finish share link", "Edit album" — `recovery()` classifies `PrimaryActionRole` by English prefix/equality — **logic dependency on user text**.
- `src/ui/HistoryWindow.cpp:662` — "Finish share link" — `inlineActions()` makes action visibility depend on the displayed prefix — **logic dependency on user text**.
- `src/ui/HistoryWindow.cpp:2277` — "Deleting " — clears progress only if the current label starts with this English prefix — **logic dependency on user text**.
- `src/ui/HistoryWindow.cpp:2282` — "Deletion started", "Deletion updated", "Deletion retry requested" — status clearing parses English clauses split on `;` and `.` — **logic dependency on user text**.
- `src/ui/HistoryModel.cpp:403` — "Upload failed", "This device", `text.startsWith(label)` — chooses and rewrites a failure sentence by comparing rendered words — **logic dependency on user text**.
- `src/ui/SettingsWindow.cpp:4312` — "Needs credentials", "Needs ", " failed", "Signed out", "Choose a folder" — controls credential-button visibility and status styling through `state.contains()` — **logic dependency on user text**.
- `src/record/ReviewWindow.cpp:3841–3843` — "Cannot open", "Cannot read", "Reading", "The working clip has no video", "No frame" — classifies frame errors by English prefixes — **logic dependency on message text**. Carry a typed reason from the producer instead.
- `src/app/ScrollCaptureService.cpp:182,185` — "nobody scrolled", "auto-scroll stopped where the page showed nothing" — parses helper `note` prefixes to select the user's result. Producer example: `src/record/ScrollCapture.cpp:1506`. These notes require a **protocol identifier** separate from **message** text, rather than blindly translating every note.

Clear false positives:

- `src/ui/SettingsWindow.cpp:3659` — "Shortcuts" — `names` lookup key, paired with the display value "Hotkeys" — **ident**, currently **user**.

How I searched: read the architecture, voice and memory contracts and scanner; queried map rows by category, single-token shape, headers and selected areas; traced suspect values through `QHash::value`, model roles, JSON names, accessible roles and helper results. Read the viewer's `WORDS` functions and consumers; searched comparisons/prefix checks in UI/resident/editor code, then validated the cases above in source. Depth is in Settings, History, recording status/error routing, shared destination rules and the viewer. I did not comprehensively audit storage providers, Python MCP descriptions, GNOME extension actor text, or launcher branches. No builds, GUI tests or acceptance claims: this is a source/catalog review. The brief's known TrayController comparison is not repeated.

## Design

1. **Mechanism.** Use Qt Linguist `.ts` → `.qm` and `QTranslator`, with stable message IDs and generated typed C++ accessors. Author English once in the English catalog; generate immutable English fallback data from it, including singular/plural forms. Avoid a parsed JSON tree and a `QHash` of every string per process. Non-QObject code calls the same Qt Core wrapper. Keep IDs independent of error codes. Do not call bare `qtTrId()` everywhere: missing translations can expose IDs. The wrapper must return generated English when lookup fails. Qt documents [ID catalogs](https://doc.qt.io/qt-6/linguist-id-based-i18n.html) and [translator lookup/load behavior](https://doc.qt.io/qt-6/qtranslator.html). Add LinguistTools explicitly to every build image/package recipe, using Qt 6.4.2-compatible commands. Keep current English byte-for-byte initially; the existing assertions are valuable regression evidence.

2. **Loading.** Generate the English QM and fallback from one checked-in catalog. Package a file-backed QM in the application data directory so processes can share clean file pages; include its expected digest/build identity in generated code and reject damaged/mismatched bytes before Qt parses them. Resolve via configured install data paths, explicitly honoring the AppImage prefix; never cwd. Initialize after `QCoreApplication` construction and before creating services/widgets in every executable, keeping the translator alive throughout its users. Missing/unreadable/damaged files use the generated English fallback and one English diagnostic, without blocking actions. DEB/RPM/pacman install the same data artifact; AppImage puts it in its matching data prefix. Benchmark actual cold and settled whole-family memory rather than claiming mmap proves a budget pass. Test all startup entry points and missing/corrupt catalogs.

3. **Placeholders/plurals.** Use Qt `%1`/`%2` and `%n`; generated accessors provide meaningful argument names and validate argument count/types. Let Qt select catalog plural forms; English fallback selects singular only at one and substitutes the count. Validate placeholder multisets across every form. Replace sentence fragments with complete templates and explicit variants, including estimated/known size and optional error detail. Do not use a translated label as another sentence's grammatical component. Preserve separately formatted sizes, paths and protocol tokens as arguments.

4. **Boundaries.** Exclude stable codes/keys, paths, SQL, regex, MIME types, logs, fixtures and literal brands. Include generic words such as the Files checkbox despite matching a brand list. Give the viewer its own generated, self-contained English string table under its existing pin/archive lifecycle; never load desktop catalogs or remote strings in a released viewer. Archive released viewer bytes unchanged. GNOME uses its native gettext workflow; MCP descriptions remain English but move into a Python-readable English catalog. Desktop/AppStream translations use their native mechanisms. These surfaces must be inventoried and covered before claiming complete extraction; a desktop-only QM is insufficient.

5. **IPC/agents.** Keep today's `Error.message` as canonical English for compatibility. Add a versioned optional message ID, typed arguments and plural count for consumer rendering. GUI translates at display time; CLI human output may later opt in, while JSON/MCP retain canonical English and stable codes. Producers can emit IDs without loading non-English catalogs. Preserve this metadata through workers, IPC, journals and History; otherwise old producer English remains the fallback. External SDK/server prose is data, not a catalog key. Remove all English-dependent branching first.

6. **CI.** Add a Python contract suite under `tests/ci/`, automatically selected by the existing contracts runner. Lex all in-scope source languages, including headers and template expressions. Require each literal to be a catalog reference or an explicitly classified non-display literal; enforce known UI/Error/CLI sinks and reviewed table data. Store exclusions by path, normalized enclosing symbol, literal hash and reason, with occurrence counts; reject new/unmatched literals and stale exclusions. Do not auto-allow lowercase words. Validate generated-file determinism, ID uniqueness, placeholder/plural completeness, catalog corruption fallback and every process initializer. Add focused scanner fixtures from these misses. State honestly that lexical coverage cannot prove arbitrary dataflow; the exhaustive classification ledger and review close that gap.

7. **Landing.** Confirm overlapping PR state immediately before scheduling. Prefer merging behavior/provider changes first, then regenerate the catalog migration against the resulting nightly. Prepare tooling and the full extraction in one branch, with a deterministic rerunnable transformer, semantic exceptions and a reviewable residual report. Rewrite owned English-to-ID mappings by symbol/literal/context, fail on ambiguity, and require reruns to be idempotent. Land one complete migration with its coverage gate; do not merge partial subsystem migrations. Other branches rerun the transformer after rebasing. Separate documentation PR, linked and merged after code. Preserve exact English, run relevant contracts/unit checks, package builds and required desktop/memory acceptance on the exact candidate. Resolve Sol review before merge.

## Dissent

I would reject a hand-maintained JSON runtime engine just to avoid LinguistTools, and also reject bare stable-ID Qt calls without generated English fallback. Source-text keys are simpler, but would leave English authored throughout implementation files; central authored English plus generated accessors better matches this request. I would not translate `Error.message` at the producer or treat English assertions as an obstacle to extraction. A heuristic sink scanner alone cannot promise zero bypasses: require an exhaustive reviewed literal ledger. Existing viewer bytes remain immutable, while the current viewer's own English table still belongs in the extraction scope.
