from pathlib import Path
import subprocess as sp,sys,os,json,datetime,time
root=Path('work/2026-12-08-scroll-colour-votes').resolve();sys.path.insert(0,str(root));from transport import SSH
session='scroll-colour-votes-2440'
images={'before':'packages-before/putgd-26.1208.8297-nightly-x86_64.AppImage','after':'packages-after/putgd-26.1208.8301-dev+g070f0e07da98-x86_64.AppImage'}
log=Path('work/2440-alternating-captures.log')
def ssh(s):return sp.run(SSH+['cd ~/work/tmp/cv2440 && '+s],check=True,text=True,capture_output=True).stdout
def lock(action,*extra):
 r=sp.run(['python3','tools/lab/desktop_lock.py',action,'aurora-amd','--session',session,*extra,'--json'],check=True,text=True,capture_output=True)
 return json.loads(r.stdout)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
for i in range(9,17):
 for phase in ['before','after']:
  print('STARTING',phase,i,now(),flush=True)
  lock('extend','--minutes','45')
  ssh('python3 driver.py resume '+phase+' '+images[phase])
  for attempt in range(1,4):
   env=os.environ.copy();env.update(START_INDEX=str(i),END_INDEX=str(i),DETECT_JOIN='1',NO_CROPS='1',FETCH_RUN='1');env.pop('PROBE_START',None)
   with log.open('a',buffering=1) as output:r=sp.run(['python3',str(root/'campaign.py'),phase,'crawl'],env=env,stdout=output,stderr=sp.STDOUT)
   if r.returncode==0:break
   print('RETAKE',phase,i,'attempt',attempt,now(),flush=True)
   # Preserve named failed outputs, and end the owned resident before retrying.
   ssh('python3 driver.py park '+phase)
   name=f'{phase}-crawl-{i}'
   script="from pathlib import Path\nr=Path.home()/'work/tmp/cv2440'\n"
   for suffix in ['.png','-inspect.json','-session.json']:
    script+=f"p=r/{(name+suffix)!r}\nif p.exists():p.rename(r/{(name+'-attempt'+str(attempt)+suffix)!r})\n"
   sp.run(SSH+['python3 -'],input=script.encode(),check=True)
   for f in root.glob(name+'*'):
    if f.is_file():f.rename(f.with_name(f.name.replace(name,name+'-attempt'+str(attempt),1)))
   if attempt==3:raise RuntimeError('Three failed attempts; see retained capture log')
   ssh('python3 driver.py resume '+phase+' '+images[phase])
  data=json.loads((root/'first-join-detector.json').read_text());footer=json.loads((root/'footer-comparison.json').read_text())['captures'];name=f'{phase}-crawl-{i}'
  print('FETCHED',name,'fragment',data[name]['fragmentSignature'],'counts',data[name]['counts'],'footer',footer[name]['changedPixels'],now(),flush=True)
  ssh('python3 driver.py park '+phase)
# Final result is already fetched and SHA-verified by campaign.py. Restore and release now.
ssh('python3 driver.py stop before && python3 driver.py stop after && python3 driver.py browser-stop')
cleanup=r'''import pathlib,os,json
r=pathlib.Path.home()/'work/tmp/cv2440'
assert r.is_dir() and not r.is_symlink() and r.stat().st_uid==os.getuid()
# Refuse removal if an owned application is unexpectedly still using this project.
for p in pathlib.Path('/proc').iterdir():
 if not p.name.isdigit():continue
 try:
  args=(p/'cmdline').read_bytes().split(b'\0');exe=pathlib.Path(args[0].decode()).name if args and args[0] else ''
  if exe in ('firefox','firefox-bin','putgd','putgd-record','putgd-ui') and any(b'cv2440' in a for a in args):raise RuntimeError('Owned application still present PID '+p.name)
 except (FileNotFoundError,PermissionError,ProcessLookupError):pass
count=0
for directory,dirs,files in os.walk(r,topdown=False,followlinks=False):
 for name in files:(pathlib.Path(directory)/name).unlink();count+=1
 for name in dirs:
  p=pathlib.Path(directory)/name
  if p.is_symlink():p.unlink();count+=1
  else:p.rmdir()
r.rmdir()
a=pathlib.Path.home()/'work/tmp/cv2440-evidence.tar'
assert a.is_file() and not a.is_symlink() and a.stat().st_uid==os.getuid();a.unlink()
print(json.dumps({'removedOwnedFiles':count,'scratchRemoved':True,'temporaryArchiveRemoved':True}))
'''
clean=sp.check_output(SSH+['python3 -'],input=cleanup.encode()).decode();Path('work/2440-final-cleanup.json').write_text(clean)
receipt=lock('release','--verified-clean');Path('work/2440-final-release.json').write_text(json.dumps(receipt,indent=2)+'\n')
new={p:sum(data[f'{p}-crawl-{i}']['fragmentSignature'] for i in range(9,17)) for p in ['before','after']};allcounts={p:sum(data[f'{p}-crawl-{i}']['fragmentSignature'] for i in range(1,17)) for p in ['before','after']}
t=receipt.get('now',now());dt=datetime.datetime.fromisoformat(t.replace('Z','+00:00'));ct=dt.astimezone(datetime.timezone(datetime.timedelta(hours=-6)))
line=f"Released aurora-amd {dt:%H:%M:%S} UTC / {ct:%H:%M:%S} CST; BEFORE9..16 {new['before']}/8, all16 {allcounts['before']}/16; AFTER9..16 {new['after']}/8, all16 {allcounts['after']}/16; footer B9..16 {[footer[f'before-crawl-{i}']['changedPixels'] for i in range(9,17)]}; A9..16 {[footer[f'after-crawl-{i}']['changedPixels'] for i in range(9,17)]}."
Path('work/2440-release-line.txt').write_text(line+'\n');print(line,flush=True)
