import json, glob, os, re, sys, math, statistics as st, datetime
root = sys.argv[1]; TAG = sys.argv[2] if len(sys.argv) > 2 else 'a'
rows = []
for f in sorted(glob.glob(root + '/%s-*-*/results.json' % TAG)):
    run = f.split('/')[-2]
    m = re.match(TAG + r'-(r\d+|idle)-(B|AV|AH)$', run)
    if not m: continue
    r = json.load(open(f))['rounds'][0]
    if r.get('error'): print('ERR', run, r['error']); continue
    w = r['clips']['working']; p = r['progress']; t = r.get('ticks') or {}
    rows.append(dict(run=run, rnd=m.group(1), arm=m.group(2), started=r['started'], dps=w['distinctPerSecond'], stall=w['longestStallMs'], enc=p['framesEncoded'], drop=p['framesDropped'],
        red=bool(p.get('frameRateReduced')), cpu=r['recorderCpu']['shareOfOneCore'], cin=r.get('cinnamonCpuShare'), xorg=r.get('xorgCpuShare'), busy=r.get('machineBusy'),
        freq=r['hw']['freqMHzMean'], freqmin=r['hw']['freqMHzMin'], temp=r['hw']['tempCMax'], load0=r['hw']['load1Start'], late=t.get('lateFraction'), hide=r.get('overlayHide')))
def ts(s): return datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ').timestamp()
rows.sort(key=lambda x: ts(x['started']))
prev = None
for i, x in enumerate(rows):
    x['idx'] = i; x['gap'] = round(ts(x['started']) - prev, 1) if prev else None; prev = ts(x['started'])
    x['state'] = 'high' if x['cpu'] >= 1.0 else 'low'
json.dump(rows, open(root + '/arms-rows-%s.json' % TAG, 'w'), indent=1)
def ms(v): return '%.2f ± %.2f (%.2f–%.2f)' % (st.mean(v), st.pstdev(v), min(v), max(v)) if v else '-'
main = [x for x in rows if x['rnd'] != 'idle']
print('runs', len(rows), 'main', len(main))
for arm in ('B', 'AV', 'AH'):
    v = [x for x in main if x['arm'] == arm]
    print('%-2s n=%d dps %s | cpu %s | cinnamon %s | xorg %s | busy %s | freq %s | temp %s | high-state %d/%d | dropped %d | reduced %d' % (arm, len(v), ms([x['dps'] for x in v]), ms([x['cpu'] for x in v]), ms([x['cin'] for x in v if x['cin'] is not None]), ms([x['xorg'] for x in v if x['xorg'] is not None]), ms([x['busy'] for x in v]), ms([x['freq'] for x in v]), ms([x['temp'] for x in v]), sum(1 for x in v if x['state'] == 'high'), len(v), sum(x['drop'] for x in v), sum(1 for x in v if x['red'])))
per = {}
for x in main: per.setdefault(x['rnd'], {})[x['arm']] = x
def paired(a, b, key):
    d = [per[r][a][key] - per[r][b][key] for r in per if a in per[r] and b in per[r]]
    if len(d) < 2: return 'n=%d' % len(d)
    sd = st.stdev(d)
    return 'n=%d mean %.2f sd %.2f se %.2f (after-lower in %d)' % (len(d), st.mean(d), sd, sd / math.sqrt(len(d)), sum(1 for v in d if v < 0))
for key in ('dps', 'cpu', 'cin'):
    print('paired AV-B %s: %s' % (key, paired('AV', 'B', key)))
    print('paired AV-AH %s: %s' % (key, paired('AV', 'AH', key)))
    print('paired AH-B %s: %s' % (key, paired('AH', 'B', key)))
print('-- state analysis (all runs)')
for key in ('freq', 'freqmin', 'temp', 'cin', 'xorg', 'load0', 'gap', 'busy', 'late', 'dps'):
    hi = [x[key] for x in main if x['state'] == 'high' and x[key] is not None]; lo = [x[key] for x in main if x['state'] == 'low' and x[key] is not None]
    print('%-8s high mean %s (n=%d) | low mean %s (n=%d)' % (key, round(st.mean(hi), 3) if hi else None, len(hi), round(st.mean(lo), 3) if lo else None, len(lo)))
print('state by position in round (first/second/third):', [(pos, sum(1 for i, x in enumerate(main) if i % 3 == pos and x['state'] == 'high'), sum(1 for i, x in enumerate(main) if i % 3 == pos)) for pos in range(3)])
print('state sequence:', ''.join('H' if x['state'] == 'high' else 'l' for x in main))
print('arm sequence  :', ''.join({'B': 'B', 'AV': 'V', 'AH': 'h'}[x['arm']] for x in main))
for x in rows:
    if x['rnd'] == 'idle': print('idle', x['arm'], x['dps'], x['cpu'], x['state'], 'gap', x['gap'], 'freq', x['freq'])
