import json, glob, statistics as st, sys
def load(root, pats, exclude=()):
    rows = []
    for pat in pats:
        for f in sorted(glob.glob('%s/%s/results.json' % (root, pat))):
            run = f.split('/')[-2]
            r = json.load(open(f))
            for x in r['rounds']:
                if x.get('error'): continue
                w = x['clips']['working']; p = x['progress']; t = x.get('ticks') or {}; rc = x.get('recorderCpu') or {}
                rows.append(dict(run=run, build=x['build'], dps=w['distinctPerSecond'], pairs=w['pairs'], stall=w['longestStallMs'], enc=p['framesEncoded'], drop=p['framesDropped'],
                    cap=p.get('framesCaptured'), red=p.get('frameRateReduced'), encoder=p.get('encoder'), cpu=rc.get('shareOfOneCore'), busy=x.get('machineBusy'),
                    late=t.get('lateFraction'), excluded=(run, x['build']) in exclude))
    return rows
def table(rows, title):
    print('###', title)
    for b in ('before', 'after'):
        v = [r for r in rows if r['build'] == b and not r['excluded']]
        d = [r['dps'] for r in v]
        print('%-6s n=%d dps mean %.2f sd %.2f min %.2f max %.2f median %.2f | dropped sum %d | reduced %d | cpu mean %.2f sd %.2f | busy mean %.3f | encoders %s' % (
            b, len(d), st.mean(d), st.pstdev(d), min(d), max(d), st.median(d), sum(r['drop'] for r in v), sum(1 for r in v if r['red']),
            st.mean([r['cpu'] for r in v if r['cpu']]), st.pstdev([r['cpu'] for r in v if r['cpu']]), st.mean([r['busy'] for r in v]), sorted({r['encoder'] for r in v})))
    return rows
if __name__ == '__main__':
    root = sys.argv[1]
    rows = load(root, ['m74-region-p*', 'm74b-region-p*', 'm74c-region-p1'], exclude={('m74b-region-p6', 'before')})
    table(rows, 'm74 region, all')
    # by recorder CPU mode
    for mode, f in (('low (<1.0 core)', lambda r: r['cpu'] < 1.0), ('high (>=1.0 core)', lambda r: r['cpu'] >= 1.0)):
        for b in ('before', 'after'):
            v = [r for r in rows if r['build'] == b and not r['excluded'] and f(r)]
            if v: print(' mode', mode, b, 'n=%d dps mean %.2f cpu mean %.2f' % (len(v), st.mean([r['dps'] for r in v]), st.mean([r['cpu'] for r in v])))
    json.dump(rows, open(root + '/m74-all-rows.json', 'w'), indent=1)
