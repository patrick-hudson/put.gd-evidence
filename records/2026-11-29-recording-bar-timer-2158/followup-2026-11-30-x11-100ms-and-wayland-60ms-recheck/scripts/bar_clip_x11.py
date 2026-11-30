#!/usr/bin/env python3
"""#2158: a clip of put.gd's recording bar on X11 (Cinnamon), recorded by GStreamer ximagesrc (60 fps, cropped to the bar)."""
import argparse, json, os, signal, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True); p.add_argument('--subject', required=True)
    p.add_argument('--rect', default='200,120,1200,600'); p.add_argument('--phases', default='4,4,4')
    p.add_argument('--crop', default='180,712,900,90'); p.add_argument('--tag', default='clip')
    args = p.parse_args()
    out = Path(args.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    label, _, path = args.subject.partition('=')
    a = SimpleNamespace(run=str(out / 'subject'), build=['%s=%s' % (label, path)], output=None, rounds=1, runtime_dir=None, frames=False, vnc_port=5900,
                        no_notifications=True, fps=60, seconds=10, target='region', rect=None, real_data_home=False, kwin_entry=None, static=False, env=None, command='record')
    d = fr.Driver(a); b = d.builds[0]
    x, y, w, h = [int(v) for v in args.crop.split(',')]
    log = {'subject': b.identity, 'crop': [x, y, w, h], 'events': []}
    def mark(name):
        log['events'].append({'event': name, 'unixMs': int(time.time() * 1000)}); fr.log(name)
    t1, t2, t3 = [float(v) for v in args.phases.split(',')]
    clip = out / ('%s-x11grab.mkv' % args.tag); gst = None
    try:
        d.start_resident(b, 'sub')
        rid = d.cli(b, 'recording.prepare', {'target': {'kind': 'region', 'rect': [int(v) for v in args.rect.split(',')]}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        ready = d.wait_state(b, rid, ('ready',), 120)
        log['readyInspect'] = {k: ready.get(k) for k in ('overlayPlacement', 'overlayExcluded')}
        time.sleep(2)
        cmd = ['gst-launch-1.0', '-q', '-e', 'ximagesrc', 'use-damage=false', 'show-pointer=false', 'startx=%d' % x, 'starty=%d' % y, 'endx=%d' % (x + w - 1), 'endy=%d' % (y + h - 1),
               '!', 'video/x-raw,framerate=60/1', '!', 'videoconvert', '!', 'x264enc', 'pass=quant', 'quantizer=14', 'speed-preset=ultrafast', 'key-int-max=60', '!', 'h264parse', '!', 'matroskamux', '!', 'filesink', 'location=%s' % clip]
        gst = subprocess.Popen(cmd, env=d.env, stdout=subprocess.DEVNULL, stderr=open(out / 'gst.log', 'w'))
        time.sleep(1.5); mark('capture started')
        d.cli(b, 'recording.start', {'id': rid}); mark('subject started')
        time.sleep(t1); d.cli(b, 'recording.pause', {'id': rid}); mark('subject paused')
        time.sleep(t2); d.cli(b, 'recording.resume', {'id': rid}); mark('subject resumed')
        time.sleep(t3); r = d.cli(b, 'recording.stop', {'id': rid}, timeout=60); mark('subject stopped')
        log['subjectStop'] = {k: r.get(k) for k in ('durationUs', 'stopReason')}
        time.sleep(1.5)
        gst.send_signal(signal.SIGINT); gst.wait(30); mark('capture stopped'); gst = None
        d.cli(b, 'recording.cancel', {'id': rid})
    finally:
        if gst and gst.poll() is None:
            gst.send_signal(signal.SIGINT)
            try: gst.wait(30)
            except Exception: gst.kill()
        try: d.stop_resident(b)
        except Exception as e: fr.log('stop failed %s' % e)
        d.cleanup()
        (out / ('%s-log.json' % args.tag)).write_text(json.dumps(log, indent=2))
if __name__ == '__main__':
    main()
