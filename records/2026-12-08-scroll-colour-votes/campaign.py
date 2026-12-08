import subprocess as sp,sys,time,json,pathlib,importlib.util,os,tarfile,io,hashlib,re
root=pathlib.Path(__file__).resolve().parent;repo=pathlib.Path.cwd()
spec=importlib.util.spec_from_file_location('remote',root/'transport.py');remote=importlib.util.module_from_spec(spec);spec.loader.exec_module(remote)
phase=sys.argv[1];repeats=2 if phase=='before' else 3
rc='cd ~/work/tmp/cv2440 && '
def run(args):
 r=sp.run(args,text=True,capture_output=True)
 if r.returncode: print(r.stderr,flush=True);r.check_returncode()
 return r.stdout
def ssh(cmd):return run(remote.SSH+[rc+cmd])
def browser(*args):return run(['python3',str(root/'browser-control.py'),'aurora-amd','5976',*map(str,args)])
for scene in (sys.argv[2:] or ['wide','crawl','zulip']):
 for i in range(int(os.environ.get('START_INDEX','1')),int(os.environ.get('END_INDEX',str(repeats)))+1):
  tag=f'{scene}-{i}'
  if (root/f'{phase}-{tag}-end.png').exists():continue
  print('START',phase,tag,time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),flush=True)
  run(['python3','tools/lab/desktop_lock.py','heartbeat','aurora-amd','--session','scroll-colour-votes-2440'])
  url='https://chat.zulip.org/#narrow/channel/2-general/topic//near/2285804' if scene=='zulip' else 'file:///var/home/patrick/work/tmp/cv2440/three-pane-chat.html'+('?crawl' if scene=='crawl' else '')
  ssh('python3 driver.py browser-stop')
  import shlex
  ssh('python3 driver.py browser '+shlex.quote(url));time.sleep(12)
  ssh('python3 position-browser.py 160 26 1600 982 '+('Zulip' if scene=='zulip' else 'Lantern'))
  time.sleep(2)
  browser('key','shift')
  browser('move',1200 if scene=='zulip' else 960,550)
  browser('shot',root/f'{phase}-{tag}-start.png')
  rect='160 111 1600 897' if scene=='zulip' else '160 111 1604 903'
  if os.environ.get('PROBE_START') and i==int(os.environ.get('START_INDEX','1')):
   print(run(['python3',str(root/'probe-start.py'),phase,tag]),flush=True)
  else:print(ssh(f'python3 driver.py begin {phase} {tag} {rect}'),flush=True)
  browser('wheel-list',1200 if scene=='zulip' else 960,550,root/('crawl-wheel-events.txt' if scene=='crawl' else 'wheel-events.txt'))
  time.sleep(1)
  result=json.loads(ssh(f'python3 driver.py end {phase} {tag}'));print(json.dumps(result),flush=True)
  if result.get('framesSkipped') or result.get('endReason')!='done' or result.get('endedLost'):raise RuntimeError('Capture needs a retained retake: '+phase+'-'+tag)
  browser('shot',root/f'{phase}-{tag}-end.png')
  browser('click',1738,48);time.sleep(2)
  if os.environ.get('DETECT_JOIN'):
   import shlex
   file=root/f'{phase}-{tag}-start.png'
   sp.run(remote.SSH+['cat > ~/work/tmp/cv2440/'+shlex.quote(file.name)],input=file.read_bytes(),check=True)
   print(ssh(('NO_CROPS=1 ' if os.environ.get('NO_CROPS') else '')+'python3 first-join-detector.py '+phase+'-'+tag),flush=True)
  if os.environ.get('FETCH_RUN'):
   file=root/f'{phase}-{tag}-end.png'
   sp.run(remote.SSH+['cat > ~/work/tmp/cv2440/'+file.name],input=file.read_bytes(),check=True)
   ssh('NO_CROPS=1 python3 compare-footers.py '+phase+'-'+tag)
   names=[phase+'-'+tag+e for e in ['.png','-inspect.json','-session.json']]+['first-join-detector.json','first-join-detector.md','footer-comparison.json','footer-table.md']
   failed=sp.check_output(remote.SSH+["find /var/home/patrick/work/tmp/cv2440 -maxdepth 1 -type f -name '*-attempt*' -printf '%f\\n'"],text=True).splitlines()
   names += [n for n in failed if re.fullmatch(r'(before|after)-crawl-(9|1[0-6])-attempt[1-3](\.png|-inspect\.json|-session\.json)',n)]
   blob=sp.check_output(remote.SSH+['cd ~/work/tmp/cv2440 && tar cf - '+' '.join(names)])
   with tarfile.open(fileobj=io.BytesIO(blob)) as archive:archive.extractall(root,filter='data')
   receipt=json.loads((root/(phase+'-'+tag+'-inspect.json')).read_text())
   assert hashlib.sha256((root/(phase+'-'+tag+'.png')).read_bytes()).hexdigest()==receipt['result']['sha256']
   print('FETCHED',phase+'-'+tag,receipt['result']['sha256'],flush=True)
print('CAMPAIGN DONE' ,phase,flush=True)
