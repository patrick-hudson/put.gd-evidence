import json, sys, glob, os, statistics as st
root = sys.argv[1]; pat = sys.argv[2]
rows = []
for f in sorted(glob.glob(os.path.join(root, pat, 'results.json'))):
    r = json.load(open(f))
    for x in r['rounds']:
        if x.get('error'): print(f, 'ERR', x['error']); continue
        w = x['clips']['working']; c = x['clips'].get('copy', {})
        p = x['progress']; t = x.get('ticks') or {}
        rc = x.get('recorderCpu') or {}
        rows.append(dict(run=os.path.basename(os.path.dirname(f)), build=x['build'], dps=w.get('distinctPerSecond'), pairs=w.get('pairs'),
            fluid=w.get('fluidFraction'), stall=w.get('longestStallMs'), copy=c.get('distinctPerSecond'),
            enc=p.get('framesEncoded'), drop=p.get('framesDropped'), cap=p.get('framesCaptured'), fps=p.get('frameRate'), red=p.get('frameRateReduced'),
            encoder=p.get('encoder'), cpu=rc.get('shareOfOneCore'), cpums=(x.get('cpuMs') or {}).get('recorder'), busy=x.get('machineBusy'),
            late=t.get('lateFraction'), tickmean=t.get('meanMs'), load=round(x.get('load', 0), 2), pids=(rc.get('pidsBefore'), rc.get('pidsAfter'))))
for r in rows:
    print('%-16s %-7s dps=%-6s fluid=%-6s stall=%-5s copy=%-6s enc=%-4s drop=%s red=%s %s cpu=%s busy=%s late=%s tick=%s load=%s pids=%s' % (r['run'], r['build'], r['dps'], r['fluid'], r['stall'], r['copy'], r['enc'], r['drop'], r['red'], r['encoder'], r['cpu'], r['busy'], r['late'], r['tickmean'], r['load'], r['pids']))
json.dump(rows, open(os.path.join(root, 'rows-%s.json' % pat.replace('*', 'X')), 'w'), indent=1)
for b in ('before', 'after'):
    v = [r['dps'] for r in rows if r['build'] == b]
    if v: print(b, 'n=%d mean=%.2f sd=%.2f min=%.2f max=%.2f median=%.2f' % (len(v), st.mean(v), st.pstdev(v), min(v), max(v), st.median(v)))
