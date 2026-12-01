#!/usr/bin/env python3
"""Real input through tools/lab/host_input.py (kernel uinput): inp.py SOCKET WIDTH HEIGHT  key K... | click X Y [button] | move X Y | chord K K... | sleep S
Several commands may follow each other separated by '--'."""
import json, socket, sys, time

sock_path, width, height = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
s = socket.socket(socket.AF_UNIX); s.connect(sock_path)
f = s.makefile('rwb'); f.readline()


def call(name, arguments=None):
    req = {'execute': name}
    if arguments is not None:
        req['arguments'] = arguments
    f.write(json.dumps(req).encode() + b'\n'); f.flush()
    reply = json.loads(f.readline())
    if 'error' in reply:
        raise SystemExit('refused: %s' % reply['error'])


def events(e): call('input-send-event', {'events': e})
call('qmp_capabilities')


def key(k, down): events([{'type': 'key', 'data': {'down': down, 'key': {'type': 'qcode', 'data': k}}}]); time.sleep(.04)


def chord(keys):
    for k in keys: key(k, True)
    for k in reversed(keys): key(k, False)


def move(x, y):
    events([{'type': 'abs', 'data': {'axis': 'x', 'value': max(0, min(32767, round(x * 32767 / (width - 1))))}},
            {'type': 'abs', 'data': {'axis': 'y', 'value': max(0, min(32767, round(y * 32767 / (height - 1))))}}])


def button(down, b): events([{'type': 'btn', 'data': {'down': down, 'button': b}}])


def click(x, y, b='left'):
    move(x, y); time.sleep(.2); button(True, b); time.sleep(.08); button(False, b)


argv = sys.argv[4:]
groups, cur = [], []
for a in argv:
    if a == '--': groups.append(cur); cur = []
    else: cur.append(a)
groups.append(cur)
for g in groups:
    if not g: continue
    c = g[0]
    if c == 'key': [chord([k]) or time.sleep(.3) for k in g[1:]]
    elif c == 'chord': chord(g[1:])
    elif c == 'click': click(int(g[1]), int(g[2]), g[3] if len(g) > 3 else 'left')
    elif c == 'move': move(int(g[1]), int(g[2]))
    elif c == 'sleep': time.sleep(float(g[1]))
    else: raise SystemExit('unknown ' + c)
    time.sleep(.2)
