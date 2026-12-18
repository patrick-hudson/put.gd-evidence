#!/usr/bin/env python3
"""Documents for the #2708 gate's app rows. REBUILT on 2026-12-18 (the original lived only on f44).
apps.py DIR SEED: writes DIR/notes.txt, 360 rows "NNNN    <16 hex>    Sample invoice MM" from
random.Random(SEED), the same rows pages.py and score_rows.py use."""
import random, sys
from pathlib import Path
root = Path(sys.argv[1]); seed = int(sys.argv[2])
root.mkdir(parents=True, exist_ok=True)
rng = random.Random(seed)
rows = [f"{i:04}    {rng.getrandbits(64):016x}    Sample invoice {i%17:02}" for i in range(360)]
rows[-1] += " END"
(root / "notes.txt").write_text("\n".join(rows) + "\n")
