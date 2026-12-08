#!/usr/bin/env python3
"""#2475 pictures, step 3: call the change out with put.gd's own editor (editor.open/apply/saveCopy/cancel) through the
private resident. Usage: annotate.py RUN_DIR BUILD_DIR IN.png OUT.png COMMANDS.json"""
import json, os, subprocess, sys, time
run, build, src, out, commands = sys.argv[1:6]
env = json.load(open(os.path.join(run, "env.json")))
def cli(method, params):
    r = subprocess.run([os.path.join(build, "putgd-cli"), method, json.dumps(params)], env=env, capture_output=True, text=True, timeout=120)
    return json.loads(r.stdout)
for _ in range(40):
    o = cli("editor.open", {"source": "file", "path": src})
    if o.get("ok"): break
    time.sleep(0.5)
print("open:", o.get("ok"), (o.get("error") or {}).get("code"))
op = o["result"].get("id") or o["result"].get("operationId")
cmds = json.load(open(commands))
for _ in range(60):
    a = cli("editor.apply", {"id": op, "commands": cmds})
    if (a.get("error") or {}).get("code") != "editor_starting": break
    time.sleep(0.5)
print("apply:", a.get("ok"), (a.get("error") or {}).get("code"), (a.get("error") or {}).get("message"))
s = cli("editor.saveCopy", {"id": op, "path": out, "overwrite": True})
print("save:", s.get("ok"), (s.get("error") or {}).get("code"))
print("cancel:", cli("editor.cancel", {"id": op}).get("ok"))
