import pathlib,json,re
D=pathlib.Path.home()/'work/tmp/pf.KPsmHV';src=(D/'parse.py').read_text();src=src.split("if __name__")[0];src=re.sub(r"    \(d/'timeline.json'\).write_text\([^\n]+",'    return out',src);ns={};exec(src,ns);out=[]
for p in (D/'evidence').glob('*/app-summary.jsonl'):
 for o in ns['parse'](p.parent):
  if o.get('candidate_count')==1:out.append(dict(campaign='small',session=p.parent.name,i=o['i'],label=o['label'],size=o['bytes'],start=o['requests'][-2],end=o['answers'][-2],reused=not bool(o['spawns'])))
print(json.dumps(out))
