# English string catalog migration: records and proofs

These are the working records of moving put.gd's user-facing and agent-facing strings into the
English catalog (`src/strings/en/*.toml` → `en.cat`). The work was done on put.gd-desktop
branch `strings/final` at `8f36eaced5`, rebased on nightly `31e5acb59`. The records were taken
out of the source tree before the pull request, and this record keeps them.

- `phase1-*.{md,csv,json}` and `council_r*.md`: the phase-1 string map (68,042 literals scanned),
  the three council rounds (Claude Opus 5.5, GPT 6.1 Sol, Gemini 4 Neon) and the settled design.
- `worklists/`: the per-area work lists re-anchored at nightly ac785af31.
- `plans/`: `migrate.py` plans, the decision made for each literal.
- `text-dump/`: id → English and source → id for every migrated string. These are the inputs to
  `tools/strings/check_identical.py`.
- `justified/`: every hand-rewritten entry and every deliberate English change, with the reason.
- `progress/`: each area worker's notes. `progress/final-evidence/` holds the render and
  text-dump comparisons against nightly ac785af31 and 31e5acb59.

Results at strings/final:

| Check | Result |
| --- | --- |
| check_identical vs 31e5acb59 | 8,056 identical, 0 differ, 0 missing, 0 unsourced, 1,819 justified |
| UI catalog render, dark and light, 760 images | 0 differing on both proofs |
| Text dumps, 670 | 342 changed, all justified: 336 x "1 selected file", 4 x "an arrow", 2 x "an ellipse" |
| ctest on aurora-amd | 196/196 |
| Contract groups | all six pass, and test_strings runs with ENFORCE on |

## Council round 1 fixes (PR #2482)

The diff council's round-1 findings were fixed on `feat/english-string-catalog`, from c4ca705aa through
55073c1f0. The last commit, 2b11fe746, changes only the CI script `tests/desktop/pipewire/ci_check.sh`.

- **Ids that drop "not".** The migration's slugs dropped every C++ reserved word, `not` among them. As a
  result, 284 ids read the other way round from their text, such as
  `core.editor_job.the_clipboard_is_available` for "The clipboard is not available". Each was renamed to a
  slug that keeps `not`. `council-r1/id-renames-council-r1.json` holds the old→new map, and
  `council-r1/find_negations.py` and `council-r1/apply_renames.py` are the scripts that found and applied the
  renames. `text-dump/` and `justified/` are amended with the same map, so `check_identical.py` reads the
  renamed ids. `plans/` keeps the ids as they were planned.
- **New whole entries.** 30 entries replace glued fragments: the editor's tool name, the portal call
  failure, History's link states, the copy failure, Settings' units and others. Each is justified in
  `justified/<area>.tsv` as "Council round 1". `record.review_window.include_to_lower` was replaced by
  three whole entries, and its source row was taken out of `text-dump/record.json`.

| Check at 55073c1f0 | Result |
| --- | --- |
| check_identical vs 31e5acb59 | 8,055 identical, 0 differ, 0 missing, 0 unsourced, 1,848 justified (`council-r1/check_identical-r1-55073c1f0.json`) |
| UI catalog render vs render-31e5acb59, 760 images | 0 images differ; 342 strings changed, all the justified set: 336 × "1 selected file", 4 × "an arrow", 2 × "an ellipse" (`council-r1/compare.txt`) |
| ctest on aurora-amd (Toolbx putgd-build, `-DPUTGD_UI_CATALOG_RENDER=ON`) | 196/196 (`council-r1/ctest-tail.txt`) |
| Contract groups release, proton, lab, observer, evidence; surface pytest; MCP integration | all pass; test_strings runs with ENFORCE on (`council-r1/verify.result`) |
