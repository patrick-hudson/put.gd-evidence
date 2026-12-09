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
