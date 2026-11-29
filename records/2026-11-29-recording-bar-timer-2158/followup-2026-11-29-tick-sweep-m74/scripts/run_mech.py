#!/usr/bin/env python3
"""#2158 follow-up: tools/lab/fluidity_run.py record, plus per run: the exact putgd-record and cinnamon/Xorg PIDs' CPU over
the same window, CPU frequency and temperature sampled once a second, and (I2158_HIDE=1) `recording.overlay {visible:false}`
right after Record so the bar's ticker stops."""
import glob, json, os, subprocess, sys, threading, time
sys.path.insert(0, os.path.expanduser('~/work/i2158-lab/tools/lab'))
import fluidity_run as fr

def pids(name, exact=True, user=True):
    cmd = ['pgrep'] + (['-u', str(os.getuid())] if user else []) + (['-x'] if exact else ['-f']) + [name]
    return subprocess.run(cmd, capture_output=True, text=True).stdout.split()
def cpu_ticks(pid):
    try:
        f = open('/proc/%s/stat' % pid).read().rsplit(')', 1)[1].split()
        return int(f[11]) + int(f[12])
    except (OSError, IndexError, ValueError):
        return None
def read(path, default=None):
    try: return open(path).read().strip()
    except OSError: return default
def hw():
    freqs = [int(read(p, '0')) / 1000 for p in glob.glob('/sys/devices/system/cpu/cpu[0-9]*/cpufreq/scaling_cur_freq')]
    temps = [int(read(p, '0')) / 1000 for p in glob.glob('/sys/class/thermal/thermal_zone*/temp')] + [int(read(p, '0')) / 1000 for p in glob.glob('/sys/class/hwmon/hwmon*/temp*_input')]
    return {'t': time.monotonic(), 'freqMHzMean': round(sum(freqs) / len(freqs), 1) if freqs else None, 'freqMHzMax': max(freqs) if freqs else None, 'tempCMax': max(temps) if temps else None}
hwlog = []
def sampler():
    while True:
        hwlog.append(hw()); time.sleep(1)
threading.Thread(target=sampler, daemon=True).start()

samples = []
orig_cpu = fr.Driver.cpu_ms
def cpu_ms(pattern):
    value = orig_cpu(pattern)
    if pattern == 'putgd-record':
        cin = {p: cpu_ticks(p) for p in pids('cinnamon')}
        xor = {p: cpu_ticks(p) for p in pids('Xorg', user=False)}
        samples.append({'t': time.monotonic(), 'pids': pids('putgd-record', exact=False), 'cpuMs': value, 'cinnamon': cin, 'xorg': xor, 'load1': os.getloadavg()[0]})
    return value
fr.Driver.cpu_ms = staticmethod(cpu_ms)

hides = []
orig_cli = fr.Driver.cli
def cli(self, build, method, params=None, timeout=60):
    reply = orig_cli(self, build, method, params, timeout)
    if method == 'recording.start' and os.environ.get('I2158_HIDE'):
        rep = orig_cli(self, build, 'recording.overlay', {'id': params['id'], 'visible': False}); hides.append({k: rep.get(k) for k in ('state', 'overlayPlacement', 'overlayExcluded')})
    return reply
fr.Driver.cli = cli

if os.environ.get('I2158_STRACE_CINNAMON'):
    # mechanism runs: in place of the mid-recording VNC frame, count Muffin's ioctls (DRM submissions) for 6 s
    def frame(self, name):
        pid = pids('cinnamon')[0]
        out = os.path.join(str(self.run), 'cinnamon-ioctl.txt')
        subprocess.Popen(['sudo', '-n', 'timeout', '-s', 'INT', '6', 'strace', '-f', '-ttt', '-e', 'trace=ioctl', '-o', out, '-p', pid], stderr=subprocess.DEVNULL, env=self.env)
        return None
    fr.Driver.frame = frame

if os.environ.get('I2158_DAMAGE_COW'):
    # mechanism runs: client-side damage of the bar window and the compositor overlay's damage for 5 s mid-recording
    def frame(self, name):
        probe = os.path.expanduser('~/work/i2158-lab/damage_probe.py'); cow = os.path.expanduser('~/work/i2158-lab/damage_cow.py')
        subprocess.Popen([sys.executable, probe, os.path.join(str(self.run), 'bar-damage.json'), '5'], env=self.env)
        subprocess.Popen([sys.executable, cow, os.path.join(str(self.run), 'cow-damage.json'), '5', '0,930,848,52'], env=self.env)
        return None
    fr.Driver.frame = frame
if os.environ.get('I2158_DAMAGE'):
    def frame(self, name):
        subprocess.Popen([sys.executable, os.path.expanduser('~/work/i2158-lab/damage_probe.py'), os.path.join(str(self.run), 'bar-damage.json'), '5'], env=self.env)
        return None
    fr.Driver.frame = frame

code = fr.main()
run = sys.argv[sys.argv.index('--run') + 1]
path = os.path.join(run, 'results.json')
data = json.load(open(path))
tck = os.sysconf('SC_CLK_TCK')
for i, r in enumerate(data['rounds']):
    pair = samples[2 * i:2 * i + 2]
    if len(pair) == 2 and None not in (pair[0]['cpuMs'], pair[1]['cpuMs']):
        a, b = pair; wall = b['t'] - a['t']
        def delta(k):
            tot = 0
            for p, v in b[k].items():
                if v is not None and a[k].get(p) is not None: tot += v - a[k][p]
            return round(tot / tck / wall, 3)
        h = [x for x in hwlog if a['t'] <= x['t'] <= b['t']]
        r['recorderCpu'] = {'ms': b['cpuMs'] - a['cpuMs'], 'wallSeconds': round(wall, 3), 'shareOfOneCore': round((b['cpuMs'] - a['cpuMs']) / 1000 / wall, 3), 'pids': [a['pids'], b['pids']]}
        r['cinnamonCpuShare'] = delta('cinnamon'); r['cinnamonPids'] = sorted(set(a['cinnamon']) | set(b['cinnamon']))
        r['xorgCpuShare'] = delta('xorg')
        r['hw'] = {'freqMHzMean': round(sum(x['freqMHzMean'] for x in h) / len(h), 1) if h else None, 'freqMHzMin': min((x['freqMHzMean'] for x in h), default=None),
                   'tempCMax': max((x['tempCMax'] for x in h), default=None), 'samples': len(h), 'load1Start': a['load1'], 'load1End': b['load1']}
        r['governor'] = read('/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor')
    if os.environ.get('I2158_HIDE'): r['overlayHide'] = hides[i] if i < len(hides) else None
    r['arm'] = os.environ.get('I2158_ARM')
json.dump(data, open(path, 'w'), indent=2)
sys.exit(code)
