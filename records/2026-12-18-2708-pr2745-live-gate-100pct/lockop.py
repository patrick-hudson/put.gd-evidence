#!/usr/bin/env python3
"""Run one desktop lock operation on this builder (d69): lockop.py JSON-PAYLOAD. Same code the workstation helper pipes over SSH."""
import json, sys
sys.path.insert(0, "/home/patrick/work/p2708g/live/src/tools/lab")
import desktop_lock
p = json.loads(sys.argv[1]); p.setdefault("host", "d69")
sys.exit(desktop_lock.remote(p))
