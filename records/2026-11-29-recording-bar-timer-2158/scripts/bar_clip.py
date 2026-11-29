#!/usr/bin/env python3
"""#2158: a clip of put.gd's recording bar, made by a second put.gd recorder (KDE Wayland).

Subject: one resident (build S) records a region and is driven count / pause / resume / stop.
Capture: a second resident (build C, private runtime directory, the real Wayland and PipeWire
sockets) records the whole monitor at 60 fps. KWin 6.6 leaves a requester's own windows out of
its own stream only, so the capture recorder sees the subject's bar."""
import argparse, json, os, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr
import record_run

def make(run, label, path, runtime=None, kwin=True):
    a = SimpleNamespace(run=str(run), build=['%s=%s' % (label, path)], output=None, rounds=1, runtime_dir=runtime, frames=False,
                        vnc_port=5900, no_notifications=True, fps=60, seconds=10, target='region', rect=None, real_data_home=False,
                        kwin_entry=None, static=False, env=None, command='record')
    d = fr.Driver(a)
    if runtime:
        d.env['PIPEWIRE_RUNTIME_DIR'] = '/run/user/%d' % os.getuid()
    return d, d.builds[0]

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    p.add_argument('--subject', required=True, help='LABEL=PATH')
    p.add_argument('--capture', required=True, help='LABEL=PATH')
    p.add_argument('--rect', default='200,120,1200,600')
    p.add_argument('--phases', default='4,4,4')
    p.add_argument('--tag', default='clip')
    p.add_argument('--wayland-kde', action='store_true')
    args = p.parse_args()
    out = Path(args.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    sl, _, sp = args.subject.partition('='); cl, _, cp = args.capture.partition('=')
    rt = str(Path.home() / 'work/i2158-lab/rtC')
    sub, sbuild = make(out / 'subject', sl, sp)
    cap, cbuild = make(out / 'capture', cl, cp, runtime=rt)
    entries_for = {}
    for d, b in ((sub, sbuild), (cap, cbuild)):
        entries_for.setdefault(str(b.helper), (d, b))
    log = {'subject': sbuild.identity, 'capture': cbuild.identity, 'events': []}
    def mark(name):
        log['events'].append({'event': name, 'unixMs': int(time.time() * 1000)})
        fr.log(name)
    t1, t2, t3 = [float(x) for x in args.phases.split(',')]
    try:
        if args.wayland_kde:
            for d, b in entries_for.values():
                d.kwin_entry(b)
        cap.start_resident(cbuild, 'cap')
        sub.start_resident(sbuild, 'sub')
        crid = cap.cli(cbuild, 'recording.prepare', {'target': {'kind': 'monitor', 'identity': cap.chosen_output()['name']}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        cap.wait_state(cbuild, crid, ('ready',), 120)
        srid = sub.cli(sbuild, 'recording.prepare', {'target': {'kind': 'region', 'rect': [int(v) for v in args.rect.split(',')]}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        sub.wait_state(sbuild, srid, ('ready',), 120)
        time.sleep(2)
        cap.cli(cbuild, 'recording.start', {'id': crid}); mark('capture started')
        time.sleep(2.5)
        sub.cli(sbuild, 'recording.start', {'id': srid}); mark('subject started')
        time.sleep(t1)
        sub.cli(sbuild, 'recording.pause', {'id': srid}); mark('subject paused')
        time.sleep(t2)
        sub.cli(sbuild, 'recording.resume', {'id': srid}); mark('subject resumed')
        time.sleep(t3)
        r = sub.cli(sbuild, 'recording.stop', {'id': srid}, timeout=60); mark('subject stopped')
        log['subjectStop'] = {k: r.get(k) for k in ('durationUs', 'stopReason')}
        time.sleep(2.5)
        cs = cap.cli(cbuild, 'recording.stop', {'id': crid}, timeout=60); mark('capture stopped')
        log['captureProgress'] = cap.cli(cbuild, 'recording.inspect', {'id': crid}).get('progress')
        copy = out / ('%s-capture.mp4' % args.tag)
        cap.cli(cbuild, 'recording.saveCopy', {'id': crid, 'path': str(copy), 'overwrite': True})
        cap.wait_state(cbuild, crid, ('reviewing',), 300)
        cap.cli(cbuild, 'recording.cancel', {'id': crid})
        sub.cli(sbuild, 'recording.cancel', {'id': srid})
        log['clip'] = str(copy)
    finally:
        for d, b in ((sub, sbuild), (cap, cbuild)):
            try: d.stop_resident(b)
            except Exception as e: fr.log('stop failed %s' % e)
        for d, b in entries_for.values():
            d.cleanup()
        (out / ('%s-log.json' % args.tag)).write_text(json.dumps(log, indent=2))
if __name__ == '__main__':
    main()
