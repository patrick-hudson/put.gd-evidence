import json, glob, re, sys, math, statistics as st, datetime
root, tag = sys.argv[1], sys.argv[2]
ARMS = ['B', 'A100', 'AH']
rows = []
for f in sorted(glob.glob('%s/%s-*-*/results.json' % (root, tag))):
    run = f.split('/')[-2]
    m = re.match(tag + r'-(r\d+)-(B|A100|AH)$', run)
    if not m: continue
    r = json.load(open(f))['rounds'][0]
    if r.get('error'): print('ERR', run, r['error']); continue
    w = r['clips']['working']; p = r['progress']; t = r.get('ticks') or {}
    rows.append(dict(run=run, rnd=m.group(1), arm=m.group(2), started=r['started'], dps=w['distinctPerSecond'], stall=w['longestStallMs'], enc=p['framesEncoded'], drop=p['framesDropped'],
        red=bool(p.get('frameRateReduced')), cpu=r['recorderCpu']['shareOfOneCore'], cin=r.get('cinnamonCpuShare'), xorg=r.get('xorgCpuShare'), busy=r.get('machineBusy'),
        freq=r['hw']['freqMHzMean'], temp=r['hw']['tempCMax'], late=t.get('lateFraction'), version=(r['build'] if isinstance(r.get('build'), str) else None)))
for x in rows: x['slow'] = x['freq'] < 1500
json.dump(rows, open('%s/sweep-rows-%s.json' % (root, tag), 'w'), indent=1)
def ms(v): return '%.2f ± %.2f (min %.2f)' % (st.mean(v), st.pstdev(v), min(v)) if v else '-'
print('runs', len(rows), '| slow-clock runs (mean MHz < 1500):', sum(x['slow'] for x in rows), '| recorder>=1.0 core agrees in', sum(1 for x in rows if x['slow'] == (x['cpu'] >= 1.0)), 'of', len(rows))
for label, sel in (('ALL runs', lambda x: True), ('SLOW-clock runs', lambda x: x['slow']), ('FAST-clock runs', lambda x: not x['slow'])):
    print('\n##', label)
    for arm in ARMS:
        v = [x for x in rows if x['arm'] == arm and sel(x)]
        if not v: continue
        print('%-4s n=%2d dps %-30s late %.3f ± %.3f | cpu %.2f | cinn %.3f | xorg %.3f | MHz %.0f | dropped %d reduced %d' % (arm, len(v), ms([x['dps'] for x in v]), st.mean(x['late'] for x in v), st.pstdev(x['late'] for x in v), st.mean(x['cpu'] for x in v), st.mean(x['cin'] for x in v), st.mean(x['xorg'] for x in v), st.mean(x['freq'] for x in v), sum(x['drop'] for x in v), sum(1 for x in v if x['red'])))
per = {}
for x in rows: per.setdefault(x['rnd'], {})[x['arm']] = x
def paired(a, b, key, sel=lambda r: True):
    d = [per[r][a][key] - per[r][b][key] for r in per if a in per[r] and b in per[r] and sel(r)]
    if len(d) < 2: return 'n=%d' % len(d)
    sd = st.stdev(d)
    return 'n=%2d mean %+.2f  SE %.2f  (arm lower in %d)' % (len(d), st.mean(d), sd / math.sqrt(len(d)), sum(1 for v in d if v < 0))
for key, name in (('dps', 'distinctPerSecond'), ('late', 'fixture late fraction')):
    print('\n## paired %s, arm minus B, all rounds / rounds where both runs were slow-clock' % name)
    for arm in ('A100', 'AH'):
        print('%-4s all: %-44s | slow: %s' % (arm, paired(arm, 'B', key), paired(arm, 'B', key, lambda r: per[r][arm]['slow'] and per[r]['B']['slow'])))
    print('## paired %s, arm minus AH' % name)
    for arm in ('B', 'A100'):
        print('%-4s all: %-44s | slow: %s' % (arm, paired(arm, 'AH', key), paired(arm, 'AH', key, lambda r: per[r][arm]['slow'] and per[r]['AH']['slow'])))
print('\n## clock state sequence (S slow, f fast) by arm order in time')
rows.sort(key=lambda x: x['started'])
print(''.join('S' if x['slow'] else 'f' for x in rows))

def welch(a, b, sel):
    x = [r['dps'] for r in rows if r['arm'] == a and sel(r)]; y = [r['dps'] for r in rows if r['arm'] == b and sel(r)]
    if len(x) < 2 or len(y) < 2: return 'n=%d/%d' % (len(x), len(y))
    se = math.sqrt(st.variance(x) / len(x) + st.variance(y) / len(y))
    return 'n=%d vs %d  diff %+.2f  SE %.2f' % (len(x), len(y), st.mean(x) - st.mean(y), se)
print('\n## unpaired (Welch) distinctPerSecond difference by clock state: arm minus B | arm minus AH')
for state, sel in (('ALL', lambda r: True), ('SLOW', lambda r: r['slow']), ('FAST', lambda r: not r['slow'])):
    for arm in ('A100', 'AH', 'B'):
        print('%-4s %-4s | vs B: %-38s | vs AH: %s' % (state, arm, welch(arm, 'B', sel) if arm != 'B' else '-', welch(arm, 'AH', sel) if arm != 'AH' else '-'))

print('\n## clock state per arm (slow-clock runs / runs, mean MHz)')
for arm in ARMS:
    v = [x for x in rows if x['arm'] == arm]
    print('%-5s slow %d of %d, mean %.0f MHz' % (arm, sum(x['slow'] for x in v), len(v), st.mean(x['freq'] for x in v)))
