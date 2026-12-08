import pathlib,json,collections,datetime,hashlib,shutil
O=pathlib.Path('/home/patrick/work/put.gd-proton-speed');A=O/'slow-mode-assets';p=O/'slow-mode-traces.md';s=p.read_text();X=json.load(open('/tmp/slow-ancillary.json'));S=json.load(open('/tmp/slow-small.json'))
lines=['### Resident wall-time breakdown','These five-minute bins use upload-RPC dispatch time. Slow proxy means RPC ≥6 s; host is unknown in every row. These are separate from the measured storage POST rates.','| Campaign | UTC bin start | RPC ≥6 s / validated |','|---|---|---|']
for c,data in [('realistic',X['resident']),('small',S)]:
 for k in sorted(set(int(r['start']//300000) for r in data)):
  g=[r for r in data if int(r['start']//300000)==k];lines.append(f"| {c} | {datetime.datetime.fromtimestamp(k*300,datetime.UTC).strftime('%H:%M')} | {sum(r['end']-r['start']>=6000 for r in g)}/{len(g)} |")
s=s.replace('## Complete kept-helper request table','\n'.join(lines)+'\n\n## Complete kept-helper request table')
s=s.replace('It is not an exact count in the first second of payload transmission and can include handshake/control bytes.','It is not an exact count in the first second of payload transmission and can include handshake/control bytes. When no pre-dispatch sample exists, the first post-dispatch sample is the baseline, so retransmissions before it are unobserved. Absent `ss` retrans fields are treated as zero.')
s=s.replace('`analyze.py` and `report.py` reproduce the local analysis/report from the retained source files and extracts.','`analyze.py`, `report.py`, and `finish.py` preserve the calculations and report generation; their `/tmp/slow-*.json` inputs are copies of the retained extracts. The remote extraction scripts preserve the read-only derivation of those extracts. A SHA-256 manifest covers the final report and assets.')
p.write_text(s)
for f in ['/tmp/slow-extract-remote.py','/tmp/slow-small-remote.py','/tmp/slow-small-ops.json','/tmp/slow-finish.py']:
 shutil.copy(f,A/('finish.py' if f.endswith('slow-finish.py') else pathlib.Path(f).name))
manifest={str(q.relative_to(O)):hashlib.sha256(q.read_bytes()).hexdigest() for q in [p]+sorted(A.iterdir()) if q.is_file() and q.name!='sha256.json'}
(A/'sha256.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Report and',len(manifest)-1,'assets indexed')
