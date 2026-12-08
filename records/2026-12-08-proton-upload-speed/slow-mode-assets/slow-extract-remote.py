import pathlib,json,re,collections
H=pathlib.Path.home()/'work';out={'resident':[],'http':[],'inventory':{}}
for name,root in [('realistic',H/'tmp/pr.EZhJjz'),('small',H/'tmp/pf.KPsmHV')]:
 files=list((root/'evidence').glob('*/app-summary.jsonl'));out['inventory'][name]={'sessions':len(files),'connectRecords':0}
 for p in files:
  trace=p.parent/'app.strace'
  if trace.exists():
   # Stream only count; never emit a trace line.
   out['inventory'][name]['connectRecords']+=sum(bool(re.search(r'\bconnect\(',l)) for l in trace.open())
  timeline=p.parent/'timeline.json'
  if timeline.exists():
   for o in json.loads(timeline.read_text())['operations']:
    if o.get('candidate_count')==1:
     out['resident'].append(dict(campaign=name,session=p.parent.name,i=o['i'],label=o['label'],size=o['bytes'],start=o['requests'][-2],end=o['answers'][-2],reused=not bool(o['spawns'])))
  else:
   # Need pipe timelines for small run; retain only sanitized metadata for local parser.
   pass
for name,root,pat in [('earlier-helper',H/'hb.LpbDmJ','trace-*.jsonl'),('h2',H/'h2live','trace-*.jsonl'),('baseline-helper',H/'tmp/pbs.AEDdDe','source-*.jsonl')]:
 fs=list(root.glob(pat));out['inventory'][name]={'traces':len(fs)}
 for p in fs:
  records=[json.loads(l) for l in p.read_text().splitlines()];ends={r['id']:r['t'] for r in records if r['kind']=='http_end'}
  for r in records:
   if r['kind']=='http_start' and r.get('host')=='storage' and r.get('method')=='POST' and r['id'] in ends:
    out['http'].append(dict(campaign=name,trace=p.name,start=r['t'],end=ends[r['id']]))
print(json.dumps(out))
