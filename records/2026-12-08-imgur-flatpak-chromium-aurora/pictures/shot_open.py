#!/usr/bin/env python3
"""#2475 picture, step 2: open put.gd's Upload with dropdown through its accessibility action (as a screen reader
would) and capture the screen with Spectacle. Usage: shot_open.py RUN_DIR OUT.png"""
import json, os, subprocess, sys, time
import gi
gi.require_version("Atspi", "2.0")
from gi.repository import Atspi
run, out = sys.argv[1], sys.argv[2]
env = json.load(open(os.path.join(run, "env.json")))
desktop = Atspi.get_desktop(0)
found = []
def walk(node, depth=0):
    if depth > 40 or node is None: return
    try:
        role, name = node.get_role_name(), node.get_name() or ""
    except Exception:
        return
    if role == "combo box": found.append((node, name))
    try: n = node.get_child_count()
    except Exception: n = 0
    for i in range(n):
        try: walk(node.get_child_at_index(i), depth + 1)
        except Exception: pass
for i in range(desktop.get_child_count()):
    app = desktop.get_child_at_index(i)
    if app and "putgd" in (app.get_name() or ""):
        walk(app)
for node, name in found:
    actions = [node.get_action_name(i) for i in range(node.get_n_actions())] if node.get_n_actions() else []
    text = ""
    try: text = node.get_text(0, -1) if node.get_text else ""
    except Exception: pass
    print("combo:", repr(name), actions)
target = [n for n, name in found if name == "Automatic"]
print("Automatic combos:", len(target))
if not target: sys.exit("no Upload with combo found")
node = target[0]
names = [node.get_action_name(i) for i in range(node.get_n_actions())]
index = names.index("ShowMenu") if "ShowMenu" in names else names.index("Press")
# Focus the combo (a screen reader's focus call), then a real key press: Wayland lets a popup open only from
# input the compositor delivered. F4 opens a Qt combo's list.
print("focus:", node.grab_focus())
time.sleep(0.5)
from evdev import UInput, ecodes
with UInput({ecodes.EV_KEY: [ecodes.KEY_F4]}, name="putgd-shot-keyboard") as key:
    time.sleep(1.0)  # let the compositor pick the new device up
    key.write(ecodes.EV_KEY, ecodes.KEY_F4, 1); key.syn()
    time.sleep(0.05)
    key.write(ecodes.EV_KEY, ecodes.KEY_F4, 0); key.syn()
    time.sleep(1.5)
    print("expanded:", node.get_state_set().contains(Atspi.StateType.EXPANDED))
    r = subprocess.run(["spectacle", "-b", "-n", "-f", "-o", out], env=env, capture_output=True, text=True, timeout=30)
    print("spectacle:", r.returncode, os.path.exists(out))
