import os,subprocess,json,time,pathlib
root=pathlib.Path('/var/home/patrick/work/p2482'); app=root/'squashfs-root'; base=app/'usr'
env=dict(os.environ,DISPLAY=':0',WAYLAND_DISPLAY='/run/user/1000/wayland-1',XDG_SESSION_TYPE='wayland',XDG_CURRENT_DESKTOP='KDE',DBUS_SESSION_BUS_ADDRESS='unix:path=/run/user/1000/bus',LD_LIBRARY_PATH=str(base/'lib')+':'+str(base/'lib/putgd'),QT_PLUGIN_PATH=str(base/'plugins')+':'+str(base/'lib/qt6/plugins'))
for mode in ['normal','missing','flip','truncate']:
 d=root/mode; d.mkdir(exist_ok=True)
 for name in ['runtime','config','data','state','cache','strings']:(d/name).mkdir(mode=0o700,exist_ok=True)
 sock=str(d/'runtime/putgd/session.sock'); assert len(os.fsencode(sock))<=107; print('socket',len(os.fsencode(sock)),sock,flush=True)
 e=dict(env,**{'XDG_'+k.upper()+'_HOME':str(d/k) for k in ['config','data','state','cache']},XDG_RUNTIME_DIR=str(d/'runtime'))
 cat=(base/'share/putgd/strings/en.cat').read_bytes()
 if mode!='normal':
  e['PUTGD_STRINGS_DIR']=str(d/'strings')
  if mode=='flip':
   b=bytearray(cat); b[-1]^=1; (d/'strings/en.cat').write_bytes(b)
  if mode=='truncate':(d/'strings/en.cat').write_bytes(cat[:20])
 log=open(d/'resident.log','w'); proc=subprocess.Popen([str(app/'AppRun')],env=e,stdout=log,stderr=log,start_new_session=True)
 (d/'pid').write_text(str(proc.pid))
 for i in range(40):
  if pathlib.Path(sock).exists():break
  if proc.poll()!=None:break
  time.sleep(.25)
 def cli(*args):
  r=subprocess.run([str(base/'bin/putgd-cli'),*args],env=e,capture_output=True,text=True,timeout=20); (d/(args[0].replace('.','-')+'.out')).write_text(r.stdout); (d/(args[0].replace('.','-')+'.err')).write_text(r.stderr); print(mode,args[0],r.returncode,r.stdout[:400],r.stderr[:400],flush=True); return r
 cli('--version-json'); cli('--help'); cli('call','ui.show','{"view":"settings"}')
 time.sleep(3)
 print('READY',mode,flush=True)
 while not (d/'continue').exists():time.sleep(.5)
 cli('call','ui.quit')
 try:proc.wait(timeout=15)
 except subprocess.TimeoutExpired:proc.terminate();proc.wait(timeout=10)
 log.close()
 print(mode,'fallbacks', (d/'resident.log').read_text().count('English string catalog not used'),flush=True)
