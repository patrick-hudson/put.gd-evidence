import pathlib,json,re,collections,statistics,datetime,math
D=pathlib.Path('/home/patrick/work/put.gd-proton-speed/kept-evidence'); rows=[json.loads(l) for l in (D/'rows.jsonl').read_text().splitlines() if json.loads(l)['kind']=='publish']
def metric(s,k):
 m=re.search(r'(?:^|\s)'+k+r':([\d.]+(?:/\d+)?)',s['metrics']);return float(m[1].split('/')[-1]) if m else 0
out=[];flowcache={};ips=collections.Counter()
for h in set(r['helper'] for r in rows):
 ss=[json.loads(l) for l in (D/(h+'.ss')).read_text().splitlines()];flows=collections.defaultdict(list)
 for s in ss:
  m=re.search(r'192\.168\.68\.69:(\d+)\s+(\d+\.\d+\.\d+\.\d+):443',s['socket'])
  if m and m[2]!='185.70.42.43':
   s.update(ip=m[2],port=m[1]);flows[(m[2],m[1])].append(s)
 cs=[]
 for l in (D/(h+'.tcp')).read_text().splitlines():
  m=re.search(r'^\d+\s+(\d+\.\d+).*connect\((\d+),.*sin_port=htons\(443\).*inet_addr\("([\d.]+)"\)',l)
  if m and m[3]!='185.70.42.43':cs.append((float(m[1])*1000,int(m[2]),m[3]));ips[m[3]]+=1
 flowcache[h]=flows
 ev=[json.loads(l) for l in (D/(h+'.http')).read_text().splitlines()];ends={e['id']:e['t'] for e in ev if e['kind']=='http_end'}
 for row in [r for r in rows if r['helper']==h]:
  a,b=row['stages']['upload']['start'],row['stages']['upload']['end'];posts=[e for e in ev if e['kind']=='http_start' and e.get('host')=='storage' and e.get('method')=='POST' and a<=e['t']<=b]
  candidates=[]
  for key,ss in flows.items():
   w=[s for s in ss if a<=s['t']<=b]
   if not w:continue
   pre=[s for s in ss if s['t']<=a];base=metric(pre[-1],'bytes_acked') if pre else 0
   growth=metric(w[-1],'bytes_acked')-base
   if growth>120*1024:candidates.append((growth,key,w,pre))
  candidates.sort(reverse=True)
  for i,e in enumerate(posts):
   t=e['t'];end=ends[e['id']];nbytes=min(4194304,row['size']-i*4194304)
   # 2-block requests dispatched in index order; distinguish flows by ack volume.
   chosen=candidates[i] if i<len(candidates) else None
   r=dict(tag=row['tag'],helper=h,block=i+1,blocks=len(posts),size=row['size'],bytes=nbytes,start=t,end=end,ms=end-t,slow=end-t>=5000,ip=chosen[1][0] if chosen else None)
   if chosen:
    growth,key,w,pre=chosen;ss=flows[key];pidfd=re.search(r'fd=(\d+)',w[0]['socket']);fd=int(pidfd[1]);ct=max((c[0] for c in cs if c[1]==fd and c[0]<=w[0]['t']),default=None)
    after=[s for s in ss if t<=s['t']<=end];before=[s for s in ss if s['t']<=t];base=before[-1] if before else after[0]
    first=after[0] if after else base;early=next((s for s in ss if s['t']>=t+1000 and s['t']<=end),None)
    r.update(port=key[1],connection='reused' if ct and ct<a else 'new',cwnd=metric(first,'cwnd'),sampleOffset=first['t']-t,earlyRet=metric(early,'retrans')-metric(base,'retrans') if early else None,ret=metric(after[-1],'retrans')-metric(base,'retrans') if after else None,ackBase=metric(base,'bytes_acked'),samples=[dict(t=round((s['t']-t)/1000,3),acked=metric(s,'bytes_acked')-metric(base,'bytes_acked'),cwnd=metric(s,'cwnd'),ret=metric(s,'retrans')-metric(base,'retrans')) for s in after])
   out.append(r)
out.sort(key=lambda r:r['start']);pathlib.Path('/tmp/slow-kept.json').write_text(json.dumps(out));print('publishes',len(rows),'posts',len(out),'IPs',dict(ips),'mapped',sum(r['ip']!=None for r in out));print('hist',dict(sorted(collections.Counter(int(r['ms']/1000) for r in out).items())))
for k in ['ip','connection','blocks']:
 for v in sorted(set(r.get(k) for r in out),key=str):
  g=[r for r in out if r.get(k)==v];print(k,v,sum(r['slow'] for r in g),len(g))
for slow in [False,True]:
 g=[r for r in out if r['slow']==slow];print('slow',slow,'earlyRet median',statistics.median(r['earlyRet'] for r in g if r.get('earlyRet')!=None),'ret median',statistics.median(r['ret'] for r in g if 'ret'in r))
