"""Local pages for the #2708 live gate: the apps.py rows as HTML, and a deliberately repeating page."""
import random, sys
from pathlib import Path
root = Path(sys.argv[1]); seed = int(sys.argv[2])
rng = random.Random(seed)
rows = [f"{i:04}    {rng.getrandbits(64):016x}    Sample invoice {i%17:02}" for i in range(360)]
rows[-1] += " END"
css = "body{margin:0;background:#fff;font:20px/32px monospace;color:#111} div{height:32px;padding-left:12px;white-space:pre}"
(root / "rows.html").write_text("<!doctype html><meta charset=utf-8><style>" + css + "</style>" +
                                "".join(f"<div>{r}</div>" for r in rows))
filler = "=" * 6 + "  the same line on every row of this page  " + "=" * 6
rep = ("body{margin:0;font:20px/40px monospace;color:#111} div{height:40px;padding-left:12px;white-space:pre}"
       " div:nth-child(odd){background:#eef2f7} div:nth-child(even){background:#ffffff}")
(root / "repeat.html").write_text("<!doctype html><meta charset=utf-8><style>" + rep + "</style>" +
                                  "".join(f"<div>ROW {i:04}  {filler}</div>" for i in range(300)))
