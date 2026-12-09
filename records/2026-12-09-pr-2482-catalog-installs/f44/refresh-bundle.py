import pathlib,subprocess,os,json,time,hashlib
r=pathlib.Path('/home/patrick/work/p2482');d=r/'appimage-bundle';d.mkdir(exist_ok=True)
for n in ['runtime','data','config','state','cache']:(d/n).mkdir(mode=0o700,exist_ok=True)
e=dict(os.environ,DISPLAY=':0',WAYLAND_DISPLAY='/run/user/1000/wayland-0',XDG_SESSION_TYPE='wayland',XDG_CURRENT_DESKTOP='GNOME',DBUS_SESSION_BUS_ADDRESS='unix:path=/run/user/1000/bus',XDG_RUNTIME_DIR=str(d/'runtime'),**{'XDG_'+k.upper()+'_HOME':str(d/k) for k in ['data','config','state','cache']})
sock=d/'runtime/putgd/session.sock';assert len(os.fsencode(str(sock)))<=107;print('socket bytes',len(os.fsencode(str(sock))),flush=True)
ext=pathlib.Path.home()/'.local/share/gnome-shell/extensions/putgd@put.gd'
assert ext.exists(), 'restored managed copy required'
proof={}
for step in ['first','refresh']:
 p=subprocess.Popen([str(r/'putgd.AppImage')] if step=='first' else [str(r/'squashfs-root/AppRun')],env=e if step=='first' else dict(e,APPDIR=str(r/'squashfs-root'),APPIMAGE=str(r/'putgd.AppImage')),stdout=open(d/(step+'.log'),'w'),stderr=subprocess.STDOUT,start_new_session=True);(d/(step+'.pid')).write_text(str(p.pid))
 for i in range(100):
  if sock.exists() and (ext/'strings.js').exists():break
  if p.poll()!=None:break
  time.sleep(.2)
 time.sleep(2)
 def digest():return {f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in ext.iterdir() if f.is_file()}
 proof[step]=digest();print(step,proof[step],flush=True)
 # Find the running mount through the resident's own executable, never guess a mount name.
 residents=[]
 for q in pathlib.Path('/proc').iterdir():
  if q.name.isdigit():
   try:
    exe=(q/'exe').resolve();env=(q/'environ').read_bytes()
    if exe.name=='putgd' and (b'XDG_RUNTIME_DIR='+os.fsencode(str(d/'runtime'))+b'\0') in env:residents.append(exe)
   except OSError:pass
 assert len(residents)==1,residents
 cli=residents[0].parent/'putgd-cli';lib=cli.parent.parent/'lib';ce=dict(e,LD_LIBRARY_PATH=str(lib)+':'+str(lib/'putgd'))
 x=subprocess.run([str(cli),'diagnostics'],env=ce,capture_output=True,text=True);(d/(step+'-diagnostics.json')).write_text(x.stdout)
 subprocess.run([str(cli),'ui.quit'],env=ce,capture_output=True,timeout=15);p.wait(timeout=20)
 if step=='first':
  bundled=r/'squashfs-root/usr/share/gnome-shell/extensions/putgd@put.gd/strings.js';bundled.write_text(bundled.read_text()+'\n// synthetic bundled catalog-only change PR2482\n');proof['bundledEditedSha256']=hashlib.sha256(bundled.read_bytes()).hexdigest()
proof['pass']=proof['bundledEditedSha256']==proof['refresh']['strings.js'] and proof['first']['strings.js']!=proof['refresh']['strings.js'] and all(proof['first'][f]==proof['refresh'][f] for f in ['extension.js','metadata.json'])
(d/'refresh-proof.json').write_text(json.dumps(proof,indent=2));print('PASS',proof['pass'],flush=True)
x=subprocess.run([str(r/'putgd.AppImage'),'--remove-gnome-extension'],env=e,capture_output=True,text=True);(d/'remove.log').write_text(x.stdout+x.stderr);print('remove',x.returncode,flush=True)
