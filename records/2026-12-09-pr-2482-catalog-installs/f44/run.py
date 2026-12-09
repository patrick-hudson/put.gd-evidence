import os,subprocess,json,time,pathlib
r=pathlib.Path('/home/patrick/work/p2482');d=r/'native';d.mkdir(exist_ok=True)
for n in ['runtime','data','config','state','cache']:(d/n).mkdir(mode=0o700,exist_ok=True)
e=dict(os.environ,DISPLAY=':0',WAYLAND_DISPLAY='/run/user/1000/wayland-0',XDG_SESSION_TYPE='wayland',XDG_CURRENT_DESKTOP='GNOME',DBUS_SESSION_BUS_ADDRESS='unix:path=/run/user/1000/bus',XDG_RUNTIME_DIR=str(d/'runtime'),**{'XDG_'+k.upper()+'_HOME':str(d/k) for k in ['data','config','state','cache']})
sock=str(d/'runtime/putgd/session.sock');assert len(os.fsencode(sock))<=107;print('socket bytes',len(os.fsencode(sock)),flush=True)
p=subprocess.Popen(['/usr/bin/putgd'],env=e,stdout=open(d/'resident.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
(d/'pid').write_text(str(p.pid));(d/'env.json').write_text(json.dumps(e))
def cli(method,params={}):
 x=subprocess.run(['putgd-cli',method,json.dumps(params)],env=e,capture_output=True,text=True,timeout=30);(d/(method+'.json')).write_text(x.stdout);print(method,x.returncode,x.stdout[:500],flush=True);return json.loads(x.stdout).get('result',{})
for i in range(60):
 if pathlib.Path(sock).exists():break
 time.sleep(.25)
cli('diagnostics');cli('capabilities');s=cli('settings.get');cli('settings.patch',{'patch':{'archive':{'keepUploads':True,'root':str(d/'archive')}},'expectedRevision':s['metadata']['observedRevision']})
cli('ui.show',{'view':'settings'})
print('READY',flush=True)
while not (d/'record').exists():time.sleep(.3)
a=cli('recording.prepare',{'target':{'kind':'region','rect':{'x':300,'y':250,'width':900,'height':500}},'format':'mp4','fps':30,'audio':{'system':False}});(d/'recording-id').write_text(a.get('recordingId',''))
print('BAR READY',flush=True)
while not (d/'start').exists():time.sleep(.3)
cli('recording.start',{'id':a['recordingId']});time.sleep(3);cli('recording.stop',{'id':a['recordingId']})
print('RECORDED',flush=True)
while not (d/'quit').exists():time.sleep(.3)
cli('ui.quit');p.wait(timeout=20)
