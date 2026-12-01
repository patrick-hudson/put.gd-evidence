#!/usr/bin/env python3
"""Isolated physical desktop copyimage check. Only run inside the desktop lock."""
import json, os, sys, subprocess, time, socket, struct, re
from pathlib import Path
from text_proof import session_environment, Input
from rfb import RFB
R=Path(__file__).resolve().parent
host=sys.argv[1]
env,leader=session_environment({'f44':['w0vncserver','gnome-shell'],'k72':['plasmashell'],'m74':['cinnamon'],'aurora-amd':['plasmashell']}[host])
p=dict(env, XDG_CONFIG_HOME=str(R/'cfg'),XDG_DATA_HOME=str(R/'data'),XDG_STATE_HOME=str(R/'state'),XDG_CACHE_HOME=str(R/'cache'))
sock=str(Path(env['XDG_RUNTIME_DIR'])/'putgd/session.sock')
insock=str(R/'input.sock')
port=5901 if host=='f44' else 5900
def cli(method, params=None):
    r=subprocess.run(['putgd-cli','--socket',sock,method,json.dumps(params or {})],env=p,capture_output=True,text=True,timeout=25)
    try: return json.loads(r.stdout)
    except Exception: raise RuntimeError(method+': '+r.stderr)
def save(name,x):
    (R/(name+'.json')).write_text(json.dumps(x,indent=2)+'\n')
def start(argv,e,name):
    fd=open(R/(name+'.log'),'ab')
    pr=subprocess.Popen(argv,env=e,stdout=fd,stderr=fd,stdin=subprocess.DEVNULL,start_new_session=True)
    (R/(name+'.pid')).write_text(str(pr.pid));return pr
def rf():
    return RFB(port,timeout=20)
def inp():
    c=rf(); w,h=c.width,c.height;c.close();return Input(insock,w,h)
def frame(name,gate=True):
    c=rf()
    w,h,bgrx=c.screenshot(R/(name+'.png'));c.close()
    # Color token: source/paste page occupies most of the available desktop when maximized.
    # Gate before export; only our fixture and put.gd (opened over it) should be visible.
    target=b'\x52\x3d\x14'
    n=sum(bgrx[i:i+3]==target for i in range(0,len(bgrx),4))
    print(name,w,h,'fixture token fraction',round(n/(w*h),3),flush=True)
    if gate and n/(w*h)<.20:
        print('NOT EXPORTABLE without independent visual confirmation',flush=True)
    return w,h
def patch(doc):
    rev=cli('settings.get')['result']['metadata']['acceptedRevision']
    reply=cli('settings.patch',{'patch':doc,'expectedRevision':rev})
    print(json.dumps(reply),flush=True)
    if not reply['ok']: raise RuntimeError('patch failed')
def operations():return cli('operation.recent')['result']['operations']
def tray():
    names=subprocess.run(['gdbus','call','--session','--dest','org.freedesktop.DBus','--object-path','/org/freedesktop/DBus','--method','org.freedesktop.DBus.ListNames'],env=env,capture_output=True,text=True,check=True).stdout
    return re.findall(r"org\.kde\.StatusNotifierItem\.putgd_[0-9a-f]+",names)[0]
def check_terminal(id,name):
    end=time.monotonic()+35
    while time.monotonic()<end:
        result=cli('operation.inspect',{'id':id})
        d=result.get('result',{})
        if d.get('state') in ('completed','cancelled','failed'):
            save(name+'-operation',result); print(json.dumps(result),flush=True);return d
        time.sleep(.15)
    raise RuntimeError('operation not finished')
cmd=sys.argv[2];args=sys.argv[3:]
if cmd=='preflight':
    print('session',leader,env.get('XDG_SESSION_TYPE'),env.get('XDG_CURRENT_DESKTOP'))
    for s in [sock,insock]:print('socket bytes',len(s.encode()),s);assert len(s.encode())<=107
    assert not Path(sock).exists(), 'existing resident socket; do not disturb another session'
elif cmd=='start':
    for s in [sock,insock]:assert len(s.encode())<=107
    assert not Path(sock).exists()
    for folder in ['cfg','data','state','cache','archive','browser']:
        (R/folder).mkdir(mode=0o700,exist_ok=True)
    (R/'browser/user.js').write_bytes((R/'user.js').read_bytes())
    start(['sudo','-n','python3',str(R/'host_input.py'),'serve','--socket',insock,'--user','patrick'],env,'agent')
    end=time.monotonic()+10
    while not Path(insock).exists() and time.monotonic()<end:time.sleep(.1)
    start(['putgd','--background'],p,'resident')
    end=time.monotonic()+25
    while not Path(sock).exists() and time.monotonic()<end:time.sleep(.2)
    save('settings-before',cli('settings.get'))
    patch({'archive':{'keepUploads':False,'root':str(R/'archive')},'captureDefaults':{'destination':'local','profileId':None,'publicationMode':'default'},'preferences':{'notifications':True},'actions':{'region':{'destination':'local','profileId':None},'copyimage':{'shortcut':'Ctrl+Alt+Shift+I'}}})
    save('settings-configured',cli('settings.get'));save('capabilities',cli('capabilities'));save('build',cli('diagnostics')['result'].get('build'));save('history-before',cli('history.list'))
    start(['firefox','--no-remote','--profile',str(R/'browser'),str(R/'source.html'),str(R/'paste.html')],env,'browser')
    time.sleep(5);inp().chord(['alt','f10']);time.sleep(2);inp().chord(['ctrl','1']);time.sleep(1)
    frame('source')
elif cmd=='frame':frame(args[0])
elif cmd=='click':
    inp().click(*map(int,args));time.sleep(.6)
elif cmd=='right':
    i=inp();i.move(*map(int,args));time.sleep(.15)
    for down in (True, False):
        i.events([{'type':'btn','data':{'down':down,'button':'right'}}]);time.sleep(.06)
    time.sleep(.6)
elif cmd=='reset-tabs':
    i=inp();y=54 if host in ('f44','m74') else 22;i.click(320,y);time.sleep(.3);i.chord(['ctrl','r']);time.sleep(1);i.click(100,y);time.sleep(.4)
    frame('source-reset')
elif cmd=='key':inp().chord(args);time.sleep(.5)
elif cmd=='cli':print(json.dumps(cli(args[0],json.loads(args[1]) if len(args)>1 else None),indent=2))
elif cmd=='tray':
    print(tray())
    print(subprocess.run(['dbus-send','--session','--print-reply','--dest='+tray(),'/Menu','com.canonical.dbusmenu.Event','int32:51','string:clicked','variant:int32:0','uint32:0'],env=env,capture_output=True,text=True,check=True).stdout)
elif cmd=='trigger':
    def log_ids():
        ids=[]
        for log in sorted((R/'state/putgd/logs').glob('*.jsonl')):
            for line in log.read_text().splitlines():
                try: j=json.loads(line)
                except ValueError: continue
                if j.get('message')=='Operation accepted' and j.get('fields',{}).get('action')=='copyimage':ids.append(j['operationId'])
        return ids
    name=args[0];before=set(log_ids())
    if name=='resume':id=args[5];name='tray-ui'
    else:
        if name=='hotkey':inp().chord(['ctrl','alt','shift','i'])
        elif name=='tray':subprocess.run(['dbus-send','--session','--print-reply','--dest='+tray(),'/Menu','com.canonical.dbusmenu.Event','int32:51','string:clicked','variant:int32:0','uint32:0'],env=env,check=True)
        elif name=='cli':print(cli('action.invoke',{'action':'copyimage'}))
        else:inp().click(*map(int,args[5:7]))
        until=time.monotonic()+15
        while time.monotonic()<until:
            new=[o for o in log_ids() if o not in before]
            if new:break
            time.sleep(.2)
        else:raise RuntimeError('no copyimage operation')
        id=new[-1]
    print('operation',id,flush=True)
    time.sleep(1.5);frame(name+'-selector')
    coords=list(map(int,args[1:5]));inp().drag(coords[:2],coords[2:])
    d=check_terminal(id,name)
    frame(name+'-notification'); t=time.monotonic()
    time.sleep(10.5)
    inp().click(320,54 if host in ('f44','m74') else 22);time.sleep(1)
    inp().click(250,350);time.sleep(.4)
    inp().chord(['ctrl','v']);paste_delay=round(time.monotonic()-t,2)
    time.sleep(2);frame(name+'-paste')
    x11=not env.get('WAYLAND_DISPLAY')
    cmd=['xclip','-selection','clipboard','-t','TARGETS','-o'] if x11 else ['wl-paste','-l']
    targets=subprocess.run(cmd,env=env,capture_output=True,timeout=10)
    cmd=['xclip','-selection','clipboard','-t','image/png','-o'] if x11 else ['wl-paste','-t','image/png']
    png=subprocess.run(cmd,env=env,capture_output=True,timeout=10)
    dims=None
    if png.stdout.startswith(b'\x89PNG\r\n\x1a\n'):
        (R/(name+'-clipboard.png')).write_bytes(png.stdout);dims=struct.unpack('>II',png.stdout[16:24])
    save(name+'-clipboard',{'secondsAfterCompletionBeforePaste':paste_delay,'targets':targets.stdout.decode(errors='replace'),'clipboardPngSize':dims,'clipboardPngBytes':len(png.stdout),'error':png.stderr.decode(errors='replace'),'history':cli('history.list'),'archiveFiles':[str(f.relative_to(R/'archive')) for f in (R/'archive').rglob('*') if f.is_file()]})
    print('Clipboard',dims,'paste delay',paste_delay,flush=True)
elif cmd=='cleanup':
    try: patch({'actions':{'copyimage':{'shortcut':''}}});print(cli('ui.quit'))
    except Exception as e:print('quit',e)
    time.sleep(2)
    for name in ('resident','browser','agent'):
        f=R/(name+'.pid')
        if f.exists():
            pid=int(f.read_text()); q=Path(f'/proc/{pid}/cmdline')
            if q.exists():
                raw=q.read_bytes()
                if (name=='browser' and str(R/'browser').encode() in raw) or (name=='agent' and b'host_input.py' in raw and str(R).encode() in raw) or (name=='resident' and b'putgd\x00' in raw):
                    print('stopping owned process',name,pid)
                    subprocess.run(['kill',str(pid)] if name!='agent' else ['sudo','-n','kill',str(pid)])
