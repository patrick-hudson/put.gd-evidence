#!/usr/bin/env python3
"""#2158 lab wrapper around tools/lab/fluidity_run.py record.

Adds, without changing the harness: the exact putgd-record PIDs and the wall time between its two
CPU samples (so the recorder's CPU is a share of one core over the real interval), and
I2158_FRAMES=N mid-recording frames 0.25 s apart (to see the bar's time change)."""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr

samples = []
orig_cpu = fr.Driver.cpu_ms
def cpu_ms(pattern):
    value = orig_cpu(pattern)
    if pattern == 'putgd-record':
        pids = subprocess.run(['pgrep', '-u', str(os.getuid()), '-f', pattern], capture_output=True, text=True).stdout.split()
        samples.append({'t': time.monotonic(), 'pids': pids, 'cpuMs': value})
    return value
fr.Driver.cpu_ms = staticmethod(cpu_ms)

frames = int(os.environ.get('I2158_FRAMES', '1'))
orig_frame = fr.Driver.frame
def frame(self, name):
    first = orig_frame(self, name)
    for i in range(1, frames):
        time.sleep(0.25)
        orig_frame(self, '%s-%d' % (name, i + 1))
    return first
fr.Driver.frame = frame

code = fr.main()
run = sys.argv[sys.argv.index('--run') + 1]
path = os.path.join(run, 'results.json')
data = json.load(open(path))
for i, r in enumerate(data['rounds']):
    pair = samples[2 * i:2 * i + 2]
    if len(pair) == 2 and None not in (pair[0]['cpuMs'], pair[1]['cpuMs']):
        wall = pair[1]['t'] - pair[0]['t']
        r['recorderCpu'] = {'ms': pair[1]['cpuMs'] - pair[0]['cpuMs'], 'wallSeconds': round(wall, 3),
                            'shareOfOneCore': round((pair[1]['cpuMs'] - pair[0]['cpuMs']) / 1000 / wall, 3),
                            'pidsBefore': pair[0]['pids'], 'pidsAfter': pair[1]['pids']}
json.dump(data, open(path, 'w'), indent=2)
sys.exit(code)
