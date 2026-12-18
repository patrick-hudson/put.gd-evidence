"""#2708 live gate: the apps.py rows as a text page with a focused input among them (its caret blinks)."""
import random, sys
from pathlib import Path
root = Path(sys.argv[1]); seed = int(sys.argv[2])
rng = random.Random(seed)
rows = [f"{i:04}    {rng.getrandbits(64):016x}    Sample invoice {i%17:02}" for i in range(360)]
rows[-1] += " END"
css = ("body{margin:0;background:#fff;font:20px/32px monospace;color:#111} div{height:32px;padding-left:12px;white-space:pre}"
       " input{font:16px monospace;height:24px;width:300px;margin:0;vertical-align:top}")
# The input sits inside row 18's line, so the rows stay evenly spaced for the scorer.
body = "".join(f"<div>{r}" + ("  <input id=q autofocus value='type here'>" if i == 18 else "") + "</div>" for i, r in enumerate(rows))
(root / "form.html").write_text("<!doctype html><meta charset=utf-8><style>" + css + "</style>" + body +
                                "<script>addEventListener('load',()=>{const q=document.getElementById('q');q.focus();q.setSelectionRange(4,4);scrollTo(0,0)})</script>")
