#!/usr/bin/env python3
"""#2158 follow-up (k72, KDE Wayland): does the recording bar repaint while paused?
Runs the build with WAYLAND_DEBUG=1 (libwayland prints every request) and counts wl_surface commits and damage per surface in three windows:
counting, paused (after a 1 s settle) and paused again after resume. Phase markers are CLOCK_MONOTONIC, the same clock as libwayland's timestamps."""
import argparse, json, os, re, sys, time
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True); p.add_argument('--build', required=True)
    p.add_argument('--rect', default='200,120,1200,600'); p.add_argument('--pause-seconds', type=float, default=5)
    args = p.parse_args()
    out = Path(args.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    label, _, path = args.build.partition('=')
    a = SimpleNamespace(run=str(out / 'subject'), build=['%s=%s' % (label, path)], output=None, rounds=1, runtime_dir=None, frames=False, vnc_port=5900,
                        no_notifications=True, fps=60, seconds=10, target='region', rect=None, real_data_home=False, kwin_entry=None, static=False,
                        env=['WAYLAND_DEBUG=1'], command='record')
    d = fr.Driver(a); b = d.builds[0]
    marks = {}
    try:
        d.kwin_entry(b)
        d.start_resident(b, 'sub')
        rid = d.cli(b, 'recording.prepare', {'target': {'kind': 'region', 'rect': [int(v) for v in args.rect.split(',')]}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        d.wait_state(b, rid, ('ready',), 120); time.sleep(1.5)
        d.cli(b, 'recording.start', {'id': rid}); time.sleep(1.5)
        marks['count0'] = time.monotonic(); time.sleep(3.0); marks['count1'] = time.monotonic()
        d.cli(b, 'recording.pause', {'id': rid}); marks['pauseAck'] = time.monotonic(); time.sleep(1.0)
        marks['pause0'] = time.monotonic(); time.sleep(args.pause_seconds); marks['pause1'] = time.monotonic()
        marks['state'] = d.cli(b, 'recording.inspect', {'id': rid}).get('state')
        d.cli(b, 'recording.resume', {'id': rid}); time.sleep(1.0)
        marks['resumed'] = time.monotonic(); time.sleep(1.0)
        d.cli(b, 'recording.stop', {'id': rid}, timeout=60); d.cli(b, 'recording.cancel', {'id': rid})
    finally:
        try: d.stop_resident(b)
        except Exception as e: fr.log('stop failed %s' % e)
        d.cleanup()
    log = (out / 'subject/logs/resident-sub.log')
    line_re = re.compile(r'^\[\s*(\d+\.\d+)\]\s+->\s+(wl_surface|zwlr_layer_surface_v1|xdg_surface|zwp_linux_buffer_params_v1)@?#?(\d+)\.(\w+)\(')
    events = []
    n_lines = 0
    for line in log.read_text(errors='replace').splitlines():
        n_lines += 1
        m = re.match(r'^\[\s*(\d+\.\d+)\]\s+->\s+(\w+)[@#](\d+)\.(\w+)\(', line)
        if m: events.append((float(m.group(1)) / 1000.0, m.group(2), m.group(3), m.group(4)))
    res = {'logLines': n_lines, 'requests': len(events), 'marks': {k: v for k, v in marks.items()}}
    def window(t0, t1):
        per = {}
        for t, iface, oid, req in events:
            if t0 <= t < t1 and req in ('commit', 'damage', 'damage_buffer', 'attach', 'frame'):
                per.setdefault('%s#%s' % (iface, oid), {}).setdefault(req, 0)
                per['%s#%s' % (iface, oid)][req] += 1
        return {k: v for k, v in sorted(per.items())}
    res['counting'] = {'seconds': round(marks['count1'] - marks['count0'], 2), 'perSurface': window(marks['count0'], marks['count1'])}
    res['paused'] = {'seconds': round(marks['pause1'] - marks['pause0'], 2), 'perSurface': window(marks['pause0'], marks['pause1'])}
    (out / ('%s-wl.json' % label)).write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({'requests': res['requests'], 'counting': res['counting'], 'paused': res['paused']})[:1800])
if __name__ == '__main__':
    main()
