# English catalog and History recovery messages

[PR #2685](https://github.com/patrick-hudson/put.gd-desktop/pull/2685) compares nightly `c33d3dd0e456c20f0c0f21af0f2f41785935accd` with `6077b96cebb2a24de7605bfd343a0138f8b1e835`. The baseline includes message composition, scanner and translator context changes from #2678, #2683 and #2679.

## Catalog

[Every English change, before and after](changes.md) covers 430 edits to existing messages, one removed template and 16 new entries. The [machine-readable inventory](inventory.json) maps 629 old IDs to their new or shared entries and records parameter and consumer changes. Of the original entries, 8,360 retain identical English after resolving service names. The removed History template displayed a raw reason code. Its replacement accepts a formatted item from the album composer.

| Measure | Before | After |
| --- | ---: | ---: |
| Entries | 8,791 | 8,628 |
| IDs ending in a numeric suffix | 339 | 0 |
| Source-only or source-led notes | 1,327 | 0 |
| Repeated English groups, including distinct roles | 566 | 456 |
| Entries in those groups | 1,404 | 1,133 |
| Forms with “cannot” | 223 | 0 |
| Forms with “could not” | 78 | 0 |
| Forms with “please” | 2 | 0 |
| Secret row warning, words | 58 | 38 |
| Secret body warning, words | 57 | 53 |
| Other secret warning, words | 65 | 35 |

Each repeated group has identical English in every form. Distinct UI roles can share a spelling without sharing a translation. The comparison includes all groups, including independent destination controls. The six upload conflict messages now share a template and pass the service name. The longest of the three custom uploader warnings includes both ways to restore a stored request body. The [companion guide](https://github.com/patrick-hudson/put.gd-desktop/pull/2684) covers the recovery steps.

## Verification

The catalog comparison loaded both revisions with the same generator and used the identity checker's placeholder substitution for every form. It verified the translation flag, plural selector, parameter bindings and consumer list. The only added consumers are GNOME and MCP for five existing size labels. The ErrorLog fallback and its caller stayed intact.

The generator's Python freshness check and installer substitution check passed. The prose scanner found 1,083 candidates on each side. Comparing file, classification and literal with line numbers excluded found zero additions and zero removals. The two message composition, five catalog input, two size label and 30 installer tests passed.

| Test run | Passed | Failed | Passed on retry |
| --- | ---: | ---: | ---: |
| Fedora dev, HTTP uploader only | 2 | 0 | 0 |
| Fedora dev, full CTest | 125 | 0 | 0 |
| CI Ubuntu 24.04 | 125 | 0 | 0 |
| CI Ubuntu 26.04 | 125 | 0 | 0 |
| CI Clang ASan and UBSan | 28 | 0 | 0 |

The earlier PR head failed two HTTP uploader suites on three stale expectations. The reviewed revision changed those expected phrases and kept the checks for status, storage, error codes and credential exposure.

## Render method

Both dev builds ran on the same Fedora builder with the offscreen Qt platform, a fixed clock, UTC, synthetic data and the catalog harness in both color schemes. The harness used Fedora's installed libfaketime and a private data root. This checks widget rendering only. Each side has 526 images per scheme, including large text and width variants. The comparison uses `tools/strings/compare_renders.py` on all eight folders. A separate offscreen History fixture moves a synthetic PNG after selection, then asks the resident to add it to an album. The command still reports `local_moved`. The History notice now explains the problem.

## What changed on screen

The [render summary](render-summary.json) records the first comparison (`report`), a second dark render against the baseline (`repeat`) and the two dark renders of the same binary against each other (`repeatedhead`).

- The comparison covered 1,052 images and 904 widget text dumps per build. No scenes were added or removed. The same 31 scenes changed in both themes. Of these, 15 are scrolling capture toolbar states. Locale-aware height formatting displays `12340 px` in the harness's C locale, replacing the hard-coded US grouping in `12,340 px`. The width reserved for the number shrank by nine pixels even when that state hides the label.
- The other 16 scenes show the editor hint, action help, diagnostics status, version count, custom uploader import or destination guidance. Shorter text also changes wrapping, scrollbars and the import dialog height. The text dumps include repeated accessible descriptions, hidden controls and tooltips that do not appear in the pixels.
- The first dark pass also differed in six scenes. One recording settings view lacked a transient “Settings reloaded from file.” notice. Five 1060-pixel views differed by 33 pixels each at the Error log count. A complete second dark run of the same candidate matched the baseline on all six. Comparing those two runs directly found only those six image differences and the one notice. The first run remains in the report.
- Comparing the repeat dark run and the original light run with the baseline leaves 62 changed images, 990 pixel-identical images and 7,724 changed widget properties across the text dumps. All 43 distinct text pairs reflect catalog wording, the diagnostics state label or locale formatting.

## Annotated comparisons

The upper image in each pair is the baseline. The lower one is the reviewed head. Gold outlines mark the affected area. The diagnostics comparison shows only the lower portion of the dialog so the builder path stays private. Each image uses the original pixel scale.

![History and the reason a local image was skipped](history.png)

| Catalog scene | Change | Dark | Light |
| --- | --- | --- | --- |
| `30-editor-step` | Placing the next numbered step | [Before and after](dark-30-editor-step.png) | [Before and after](light-30-editor-step.png) |
| `dialog-setting-help` | Editing and album actions | [Before and after](dark-dialog-setting-help.png) | [Before and after](light-dialog-setting-help.png) |
| `scroll-bar-autoScrolling` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-autoScrolling.png) | [Before and after](light-scroll-bar-autoScrolling.png) |
| `scroll-bar-finishing` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-finishing.png) | [Before and after](light-scroll-bar-finishing.png) |
| `scroll-bar-following-no-key` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-following-no-key.png) | [Before and after](light-scroll-bar-following-no-key.png) |
| `scroll-bar-following-x11-keys` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-following-x11-keys.png) | [Before and after](light-scroll-bar-following-x11-keys.png) |
| `scroll-bar-following` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-following.png) | [Before and after](light-scroll-bar-following.png) |
| `scroll-bar-lost-auto-gave-up` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-lost-auto-gave-up.png) | [Before and after](light-scroll-bar-lost-auto-gave-up.png) |
| `scroll-bar-lost` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-lost.png) | [Before and after](light-scroll-bar-lost.png) |
| `scroll-bar-paused-lost` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-paused-lost.png) | [Before and after](light-scroll-bar-paused-lost.png) |
| `scroll-bar-paused-no_movement` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-paused-no_movement.png) | [Before and after](light-scroll-bar-paused-no_movement.png) |
| `scroll-bar-paused-pointer` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-paused-pointer.png) | [Before and after](light-scroll-bar-paused-pointer.png) |
| `scroll-bar-paused-scrolled` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-paused-scrolled.png) | [Before and after](light-scroll-bar-paused-scrolled.png) |
| `scroll-bar-ready` | Width reserved for the local height label | [Before and after](dark-scroll-bar-ready.png) | [Before and after](light-scroll-bar-ready.png) |
| `scroll-bar-resuming` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-resuming.png) | [Before and after](light-scroll-bar-resuming.png) |
| `scroll-bar-scrollingToTop` | Width reserved for the local height label | [Before and after](dark-scroll-bar-scrollingToTop.png) | [Before and after](light-scroll-bar-scrollingToTop.png) |
| `scroll-bar-waiting` | Locale-aware height and toolbar width | [Before and after](dark-scroll-bar-waiting.png) | [Before and after](light-scroll-bar-waiting.png) |
| `settings-catbox-userhash` | Catbox link access and deletion | [Before and after](dark-settings-catbox-userhash.png) | [Before and after](light-settings-catbox-userhash.png) |
| `settings-catbox` | Catbox link access and deletion | [Before and after](dark-settings-catbox.png) | [Before and after](light-settings-catbox.png) |
| `settings-imgur-full-linked` | Imgur browser upload warning | [Before and after](dark-settings-imgur-full-linked.png) | [Before and after](light-settings-imgur-full-linked.png) |
| `settings-imgur-full-not-linked` | Imgur browser upload warning | [Before and after](dark-settings-imgur-full-not-linked.png) | [Before and after](light-settings-imgur-full-not-linked.png) |
| `settings-imgur-other-uploads-linked` | Shorter Imgur warning changes scrollbar size | [Before and after](dark-settings-imgur-other-uploads-linked.png) | [Before and after](light-settings-imgur-other-uploads-linked.png) |
| `settings-imgur-other-uploads-none` | Shorter Imgur warning changes scrollbar size | [Before and after](dark-settings-imgur-other-uploads-none.png) | [Before and after](light-settings-imgur-other-uploads-none.png) |
| `settings-imgur-signed-in` | Imgur browser upload warning | [Before and after](dark-settings-imgur-signed-in.png) | [Before and after](light-settings-imgur-signed-in.png) |
| `settings-imgur` | Imgur browser upload warning | [Before and after](dark-settings-imgur.png) | [Before and after](light-settings-imgur.png) |
| `settings-package-contents-expanded` | Diagnostics status label | [Before and after](dark-settings-package-contents-expanded.png) | [Before and after](light-settings-package-contents-expanded.png) |
| `settings-uguu-plain-http` | Uguu link access and deletion | [Before and after](dark-settings-uguu-plain-http.png) | [Before and after](light-settings-uguu-plain-http.png) |
| `settings-uguu-server` | Uguu link access and deletion | [Before and after](dark-settings-uguu-server.png) | [Before and after](light-settings-uguu-server.png) |
| `settings-uguu` | Uguu link access and deletion | [Before and after](dark-settings-uguu.png) | [Before and after](light-settings-uguu.png) |
| `settings-uploader-import-dialog` | Import and token storage | [Before and after](dark-settings-uploader-import-dialog.png) | [Before and after](light-settings-uploader-import-dialog.png) |
| `settings-version-count` | Version count disclosure | [Before and after](dark-settings-version-count.png) | [Before and after](light-settings-version-count.png) |
