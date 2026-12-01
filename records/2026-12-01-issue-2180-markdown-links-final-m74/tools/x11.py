#!/usr/bin/env python3
"""X11 helper for the put.gd window on Cinnamon: x11.py RUNDIR CMD ...
  win             size/move put.gd's window (1240x900 at 120,20), print its geometry
  shot NAME       crop the window's rectangle from the root window into RUNDIR/shots/NAME.png
  click X Y [b]   window-relative click (button 1 or 3), pointer parked afterwards
  key K           xdotool key
  sh CMD...       nothing else"""
import json, os, subprocess, sys, time
from pathlib import Path
RUN = Path(sys.argv[1]); cmd = sys.argv[2]; rest = sys.argv[3:]
HOME = Path.home()
XENV = dict(os.environ, DISPLAY=':0', XAUTHORITY=str(HOME / '.Xauthority'))
RT = Path('/run/user/%d/pg2180' % os.getuid())
ENV = dict(XENV, XDG_RUNTIME_DIR=str(RT), XDG_CONFIG_HOME=str(RUN / 'cfg'), XDG_DATA_HOME=str(RUN / 'data'), XDG_STATE_HOME=str(RUN / 'state'), XDG_CACHE_HOME=str(RUN / 'cache'),
           DBUS_SESSION_BUS_ADDRESS='unix:path=/run/user/%d/bus' % os.getuid())
def x(*a): return subprocess.run(list(a), capture_output=True, text=True, env=XENV).stdout.strip()
def cli(m, p=None):
    return json.loads(subprocess.run(['putgd-cli', '--params-stdin', m], input=json.dumps(p or {}), capture_output=True, text=True, env=ENV).stdout)
def geometry(w):
    v = dict(l.split('=') for l in x('xdotool', 'getwindowgeometry', '--shell', w).splitlines() if '=' in l)
    return int(v['X']), int(v['Y']), int(v['WIDTH']), int(v['HEIGHT'])
def window():
    pid = cli('ui.snapshot')['result']['diagnostics']['ui']['pid']
    best, area = None, 0
    for c in x('xdotool', 'search', '--onlyvisible', '--pid', str(pid)).split():
        g = geometry(c)
        if g[2] * g[3] > area: best, area = c, g[2] * g[3]
    return best
if cmd == 'win':
    w = window(); x('xdotool', 'windowsize', w, '1240', '900'); x('xdotool', 'windowmove', w, '120', '20'); time.sleep(1.2); print(geometry(window()))
elif cmd == 'shot':
    w = window(); g = geometry(w); time.sleep(0.6)
    (RUN / 'shots').mkdir(exist_ok=True)
    subprocess.run(['import', '-window', 'root', '-crop', '%dx%d+%d+%d' % (g[2], g[3], g[0], g[1]), '+repage', str(RUN / 'shots' / (rest[0] + '.png'))], env=XENV)
    print('shot', rest[0], g)
elif cmd == 'click':
    w = window(); g = geometry(w)
    x('xdotool', 'mousemove', str(g[0] + int(rest[0])), str(g[1] + int(rest[1]))); time.sleep(0.25)
    b = rest[2] if len(rest) > 2 else '1'
    x('xdotool', 'mousedown', b); time.sleep(0.12); x('xdotool', 'mouseup', b)
elif cmd == 'frameshot':
    w = rest[1]
    info = x('xwininfo', '-frame', '-id', w)
    v = {}
    for line in info.splitlines():
        line = line.strip()
        for key, name in (('Absolute upper-left X:', 'x'), ('Absolute upper-left Y:', 'y'), ('Width:', 'w'), ('Height:', 'h')):
            if line.startswith(key): v[name] = int(line.split(':')[1])
    time.sleep(0.5)
    (RUN / 'shots').mkdir(exist_ok=True)
    subprocess.run(['import', '-window', 'root', '-crop', '%dx%d+%d+%d' % (v['w'], v['h'], v['x'], v['y']), '+repage', str(RUN / 'shots' / (rest[0] + '.png'))], env=XENV)
    print('frameshot', rest[0], v)
elif cmd == 'park':
    x('xdotool', 'mousemove', '1900', '1060')
elif cmd == 'key':
    x('xdotool', 'key', rest[0])
