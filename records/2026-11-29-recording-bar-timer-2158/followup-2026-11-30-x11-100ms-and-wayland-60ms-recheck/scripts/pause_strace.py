#!/usr/bin/env python3
"""#2158 follow-up (k72, KDE Wayland): does the recording bar repaint while paused?
strace -f on the exact putgd-record PID counts sendmsg calls (the Wayland socket's requests, one batch per surface commit)
per file descriptor in three windows: counting, paused (after a 1 s settle). Marks are wall-clock seconds, strace -ttt too."""
import argparse, json, os, re, subprocess, sys, time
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
                        no_notifications=True, fps=60, seconds=10, target='region', rect=None, real_data_home=False, kwin_entry=None, static=False, env=None, command='record')
    d = fr.Driver(a); b = d.builds[0]
    marks = {}; trace = out / ('%s-strace.txt' % label); st = None
    try:
        d.kwin_entry(b)
        d.start_resident(b, 'sub')
        rid = d.cli(b, 'recording.prepare', {'target': {'kind': 'region', 'rect': [int(v) for v in args.rect.split(',')]}, 'format': 'mp4', 'fps': 60, 'audio': {'system': False}})['recordingId']
        d.wait_state(b, rid, ('ready',), 120); time.sleep(1.5)
        d.cli(b, 'recording.start', {'id': rid}); time.sleep(1.5)
        pids = subprocess.run(['pgrep', '-u', str(os.getuid()), '-x', 'putgd-record'], capture_output=True, text=True).stdout.split()
        assert len(pids) == 1, pids
        marks['helperPid'] = pids[0]
        st = subprocess.Popen(['sudo', '-n', 'timeout', '-s', 'INT', '16', 'strace', '-f', '-ttt', '-e', 'trace=sendmsg', '-o', str(trace), '-p', pids[0]], stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        marks['count0'] = time.time(); time.sleep(3.0); marks['count1'] = time.time()
        d.cli(b, 'recording.pause', {'id': rid}); marks['pauseAck'] = time.time(); time.sleep(1.0)
        marks['pause0'] = time.time(); time.sleep(args.pause_seconds); marks['pause1'] = time.time()
        marks['state'] = d.cli(b, 'recording.inspect', {'id': rid}).get('state')
        d.cli(b, 'recording.resume', {'id': rid}); time.sleep(1.0)
        d.cli(b, 'recording.stop', {'id': rid}, timeout=60); d.cli(b, 'recording.cancel', {'id': rid})
        st.wait(30)
    finally:
        try: d.stop_resident(b)
        except Exception as e: fr.log('stop failed %s' % e)
        d.cleanup()
    rows = []
    for line in trace.read_text(errors='replace').splitlines():
        m = re.match(r'^(?:\[pid\s+)?(\d+)\]?\s+(\d+\.\d+)\s+sendmsg\((\d+),', line)
        if m: rows.append((float(m.group(2)), m.group(1), m.group(3)))
    def window(t0, t1):
        per = {}
        for t, tid, fd in rows:
            if t0 <= t < t1: per[fd] = per.get(fd, 0) + 1
        return dict(sorted(per.items()))
    res = {'build': b.identity, 'sendmsgTotal': len(rows), 'marks': marks,
           'counting': {'seconds': round(marks['count1'] - marks['count0'], 2), 'sendmsgPerFd': window(marks['count0'], marks['count1'])},
           'paused': {'seconds': round(marks['pause1'] - marks['pause0'], 2), 'sendmsgPerFd': window(marks['pause0'], marks['pause1'])}}
    # per-second histogram of the busiest fd during the pause
    (out / ('%s-strace.json' % label)).write_text(json.dumps(res, indent=1))
    print(json.dumps({k: res[k] for k in ('sendmsgTotal', 'counting', 'paused')}))
if __name__ == '__main__':
    main()
