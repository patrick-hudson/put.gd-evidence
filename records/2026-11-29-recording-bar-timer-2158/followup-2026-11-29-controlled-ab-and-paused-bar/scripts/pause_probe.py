#!/usr/bin/env python3
"""#2158 follow-up (k72, KDE Wayland): does the recording bar repaint while paused?
Lossless frames of the bar's rectangle from KWin's ScreenShot2 (CaptureArea, raw pixels through a pipe), taken back to back
while the bar counts and while it is paused. Frames whose pixels differ from the previous frame are counted and located."""
import argparse, hashlib, json, os, subprocess, sys, threading, time
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr
import record_run
SESSION_ENV = record_run.session_environment()[0]
import gi
from gi.repository import Gio, GLib

class Shot:
    def __init__(self):
        self.bus = Gio.bus_get_sync(Gio.BusType.SESSION, None)
    def area(self, x, y, w, h):
        r, wfd = os.pipe()
        chunks = []
        def reader():
            with os.fdopen(r, 'rb') as f:
                while True:
                    b = f.read(1 << 20)
                    if not b: break
                    chunks.append(b)
        t = threading.Thread(target=reader); t.start()
        fdl = Gio.UnixFDList.new(); idx = fdl.append(wfd)
        t0 = time.monotonic()
        res, _ = self.bus.call_with_unix_fd_list_sync('org.kde.KWin.ScreenShot2', '/org/kde/KWin/ScreenShot2', 'org.kde.KWin.ScreenShot2', 'CaptureArea',
            GLib.Variant('(iiuua{sv}h)', (x, y, w, h, {'native-resolution': GLib.Variant('b', True), 'include-cursor': GLib.Variant('b', False)}, idx)),
            GLib.VariantType('(a{sv})'), Gio.DBusCallFlags.NONE, 10000, fdl, None)
        os.close(wfd)
        t.join()
        meta = res.unpack()[0]
        return t0, b''.join(chunks), meta

def analyse(frames, w, h):
    out = {'captures': len(frames), 'distinct': len({hashlib.md5(d).digest() for _, d in frames}), 'differingFromPrevious': 0, 'diffPixelsPerChange': [], 'bboxes': []}
    prev = None
    for _, d in frames:
        if prev is not None and d != prev:
            out['differingFromPrevious'] += 1
            xs = []; ys = []
            n = 0
            for i in range(0, len(d), 4):
                if d[i:i+4] != prev[i:i+4]:
                    n += 1; p = i // 4; xs.append(p % w); ys.append(p // w)
            out['diffPixelsPerChange'].append(n)
            if len(out['bboxes']) < 5 and xs: out['bboxes'].append([min(xs), min(ys), max(xs), max(ys)])
        prev = d
    if frames: out['seconds'] = round(frames[-1][0] - frames[0][0], 3); out['capturesPerSecond'] = round(len(frames) / max(out['seconds'], 1e-6), 1)
    return out

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True); p.add_argument('--build', required=True, help='LABEL=PATH')
    p.add_argument('--rect', default='200,120,1200,600'); p.add_argument('--bar', default='180,712,900,90'); p.add_argument('--pause-seconds', type=float, default=5)
    args = p.parse_args()
    out = Path(args.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    label, _, path = args.build.partition('=')
    a = SimpleNamespace(run=str(out / 'subject'), build=['%s=%s' % (label, path)], output=None, rounds=1, runtime_dir=None, frames=False, vnc_port=5900,
                        no_notifications=True, fps=60, seconds=10, target='region', rect=None, real_data_home=False, kwin_entry=None, static=False, env=None, command='record')
    d = fr.Driver(a); b = d.builds[0]
    py = os.path.realpath(sys.executable)
    entry = Path.home() / '.local/share/applications/putgd-i2158-shot.desktop'
    entry.write_text('[Desktop Entry]\nType=Application\nName=i2158 lab shot\nExec=%s\nTerminal=false\nCategories=Utility;\nX-KDE-DBUS-Restricted-Interfaces=org.kde.KWin.ScreenShot2\n' % py)
    subprocess.run(['kbuildsycoca6', '--noincremental'], env=SESSION_ENV, capture_output=True, timeout=120); time.sleep(1)
    log = {'build': b.identity, 'python': py}
    shot = Shot(); x, y, w, h = [int(v) for v in args.bar.split(',')]
    try:
        d.kwin_entry(b)
        d.start_resident(b, 'sub')
        rid = d.cli(b, 'recording.prepare', {'target': {'kind': 'region', 'rect': [int(v) for v in args.rect.split(',')]}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        d.wait_state(b, rid, ('ready',), 120); time.sleep(1.5)
        d.cli(b, 'recording.start', {'id': rid}); time.sleep(1.5)
        # counting
        counting = []; t_end = time.monotonic() + 2.0
        while time.monotonic() < t_end:
            t0, data, meta = shot.area(x, y, w, h); counting.append((t0, data))
        log['meta'] = {k: str(v) for k, v in meta.items()}
        d.cli(b, 'recording.pause', {'id': rid}); time.sleep(1.0)   # let the pause settle
        pausedinfo = d.cli(b, 'recording.inspect', {'id': rid}); log['pausedState'] = pausedinfo.get('state')
        paused = []; t_end = time.monotonic() + args.pause_seconds
        while time.monotonic() < t_end:
            t0, data, meta = shot.area(x, y, w, h); paused.append((t0, data))
        # keep two paused frames as PNG-able raw for evidence
        from PIL import Image
        Image.frombytes('RGBA', (w, h), paused[0][1], 'raw', 'BGRA').convert('RGB').save(out / ('%s-paused-first.png' % label))
        Image.frombytes('RGBA', (w, h), paused[-1][1], 'raw', 'BGRA').convert('RGB').save(out / ('%s-paused-last.png' % label))
        Image.frombytes('RGBA', (w, h), counting[-1][1], 'raw', 'BGRA').convert('RGB').save(out / ('%s-counting-last.png' % label))
        log['counting'] = analyse(counting, w, h); log['paused'] = analyse(paused, w, h)
        d.cli(b, 'recording.resume', {'id': rid}); time.sleep(0.5)
        d.cli(b, 'recording.stop', {'id': rid}, timeout=60); d.cli(b, 'recording.cancel', {'id': rid})
    finally:
        try: d.stop_resident(b)
        except Exception as e: fr.log('stop failed %s' % e)
        d.cleanup()
        try: entry.unlink()
        except FileNotFoundError: pass
        subprocess.run(['kbuildsycoca6', '--noincremental'], env=SESSION_ENV, capture_output=True, timeout=120)
        (out / ('%s-probe.json' % label)).write_text(json.dumps(log, indent=2))
    print(json.dumps({k: log[k] for k in ('counting', 'paused')}, default=str))
if __name__ == '__main__':
    main()
