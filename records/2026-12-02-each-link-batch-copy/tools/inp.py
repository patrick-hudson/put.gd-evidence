#!/usr/bin/env python3
"""Send pointer/key input to tools/lab/host_input.py's socket on this host.
inp.py move X Y | click X Y [left|right] | key k1+k2 ..."""
import json, socket, sys, time
SOCK = '/run/user/1000/putgd-lab-input.sock'
W, H, M = 1920, 1080, 32767
s = socket.socket(socket.AF_UNIX); s.connect(SOCK); f = s.makefile('rwb')
f.readline()
def ex(events):
    f.write(json.dumps({'execute': 'input-send-event', 'arguments': {'events': events}}).encode() + b'\n'); f.flush()
    r = json.loads(f.readline()); assert 'return' in r, r
f.write(b'{"execute":"qmp_capabilities"}\n'); f.flush(); f.readline()
def move(x, y):
    ex([{'type': 'abs', 'data': {'axis': 'x', 'value': int(x * M / (W - 1))}}, {'type': 'abs', 'data': {'axis': 'y', 'value': int(y * M / (H - 1))}}])
cmd = sys.argv[1]
if cmd in ('move', 'click'):
    move(float(sys.argv[2]), float(sys.argv[3])); time.sleep(0.15)
    if cmd == 'click':
        b = sys.argv[4] if len(sys.argv) > 4 else 'left'
        ex([{'type': 'btn', 'data': {'down': True, 'button': b}}]); time.sleep(0.08)
        ex([{'type': 'btn', 'data': {'down': False, 'button': b}}])
elif cmd == 'key':
    for combo in sys.argv[2:]:
        keys = combo.split('+')
        for k in keys:
            ex([{'type': 'key', 'data': {'down': True, 'key': {'type': 'qcode', 'data': k}}}]); time.sleep(0.03)
        for k in reversed(keys):
            ex([{'type': 'key', 'data': {'down': False, 'key': {'type': 'qcode', 'data': k}}}]); time.sleep(0.03)
        time.sleep(0.15)
