#!/usr/bin/env python3
"""#2158: a clip of put.gd's recording bar on GNOME, recorded by GNOME Shell's own screencast service."""
import argparse, json, os, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    p.add_argument('--subject', required=True, help='LABEL=PATH')
    p.add_argument('--rect', default='200,120,1200,600')
    p.add_argument('--phases', default='4,4,4')
    p.add_argument('--tag', default='clip')
    args = p.parse_args()
    out = Path(args.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    label, _, path = args.subject.partition('=')
    a = SimpleNamespace(run=str(out / 'subject'), build=['%s=%s' % (label, path)], output=None, rounds=1, runtime_dir=None, frames=False,
                        vnc_port=5900, no_notifications=True, fps=60, seconds=10, target='region', rect=None, real_data_home=False,
                        kwin_entry=None, static=False, env=None, command='record')
    d = fr.Driver(a); b = d.builds[0]
    log = {'subject': b.identity, 'events': []}
    def mark(name):
        log['events'].append({'event': name, 'unixMs': int(time.time() * 1000)}); fr.log(name)
    t1, t2, t3 = [float(x) for x in args.phases.split(',')]
    stop = out / 'stop-capture'
    if stop.exists(): stop.unlink()
    rec = None
    try:
        d.start_resident(b, 'sub')
        rid = d.cli(b, 'recording.prepare', {'target': {'kind': 'region', 'rect': [int(v) for v in args.rect.split(',')]}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        ready = d.wait_state(b, rid, ('ready',), 120)
        log['readyInspect'] = {k: ready.get(k) for k in ('overlayPlacement', 'overlayExcluded', 'canvas')}
        time.sleep(2)
        rec = subprocess.Popen([sys.executable, os.path.expanduser('~/work/i2158-lab/gs_record.py'), str(out / ('%s-gnome' % args.tag)), '90', str(stop)],
                               stdout=open(out / 'gs.log', 'w'), stderr=subprocess.STDOUT, env=dict(os.environ, **{k: v for k, v in d.env.items() if k in ('DBUS_SESSION_BUS_ADDRESS', 'XDG_RUNTIME_DIR', 'WAYLAND_DISPLAY')}))
        time.sleep(2.5); mark('capture started')
        d.cli(b, 'recording.start', {'id': rid}); mark('subject started')
        log['startedInspect'] = {k: d.cli(b, 'recording.inspect', {'id': rid}).get(k) for k in ('overlayPlacement', 'overlayExcluded')}
        time.sleep(t1)
        d.cli(b, 'recording.pause', {'id': rid}); mark('subject paused')
        time.sleep(t2)
        d.cli(b, 'recording.resume', {'id': rid}); mark('subject resumed')
        time.sleep(t3)
        r = d.cli(b, 'recording.stop', {'id': rid}, timeout=60); mark('subject stopped')
        log['subjectStop'] = {k: r.get(k) for k in ('durationUs', 'stopReason')}
        time.sleep(2.5)
        stop.write_text('x'); rec.wait(30); mark('capture stopped')
        d.cli(b, 'recording.cancel', {'id': rid})
    finally:
        if rec and rec.poll() is None:
            stop.write_text('x')
            try: rec.wait(30)
            except Exception: pass
        try: d.stop_resident(b)
        except Exception as e: fr.log('stop failed %s' % e)
        d.cleanup()
        (out / ('%s-log.json' % args.tag)).write_text(json.dumps(log, indent=2))
if __name__ == '__main__':
    main()
