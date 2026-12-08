#!/usr/bin/env python3
"""#2475 picture, step 2 (Wayland): a person's click on put.gd's Upload with dropdown, from a temporary absolute
pointer (uinput, like a VM tablet) on aurora's single 1920x1080 screen, then a Spectacle capture of the screen.
Usage: shot_click.py RUN_DIR X Y OUT.png"""
import json, os, subprocess, sys, time
from evdev import UInput, AbsInfo, ecodes
run, x, y, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
env = json.load(open(os.path.join(run, "env.json")))
caps = {ecodes.EV_KEY: [ecodes.BTN_LEFT, ecodes.BTN_RIGHT],
        ecodes.EV_ABS: [(ecodes.ABS_X, AbsInfo(0, 0, 1919, 0, 0, 0)), (ecodes.ABS_Y, AbsInfo(0, 0, 1079, 0, 0, 0))]}
with UInput(caps, name="putgd-shot-pointer") as ptr:
    time.sleep(1.0)
    ptr.write(ecodes.EV_ABS, ecodes.ABS_X, x); ptr.write(ecodes.EV_ABS, ecodes.ABS_Y, y); ptr.syn()
    time.sleep(0.4)
    ptr.write(ecodes.EV_KEY, ecodes.BTN_LEFT, 1); ptr.syn(); time.sleep(0.06)
    ptr.write(ecodes.EV_KEY, ecodes.BTN_LEFT, 0); ptr.syn()
    time.sleep(1.2)
    # The pointer rests left of the list, so no row shows hover.
    ptr.write(ecodes.EV_ABS, ecodes.ABS_X, 300); ptr.write(ecodes.EV_ABS, ecodes.ABS_Y, y); ptr.syn()
    time.sleep(0.6)
    r = subprocess.run(["spectacle", "-b", "-n", "-f", "-o", out], env=env, capture_output=True, text=True, timeout=30)
    print("spectacle:", r.returncode, os.path.exists(out))
