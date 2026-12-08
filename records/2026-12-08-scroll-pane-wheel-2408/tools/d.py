#!/usr/bin/env python3
"""#2408 repro on k72 with the installed putgd package. Private resident, debug log."""
import os, sys, subprocess as sp, json, time, pathlib, shutil
P=pathlib.Path
root=P(__file__).resolve().parent
runtime_base=P('/run/user')/str(os.getuid())
def check_lock():
    if 'session: c1d8cc06' not in (P.home()/'putgd-lab/locks/desktop.lock').read_text(): raise SystemExit('lock not held')
def shell_env():
    pids=sp.run(['pgrep','-u',str(os.getuid()),'-x','plasmashell'],capture_output=True,text=True).stdout.split()
    raw=dict(x.split('=',1) for x in P(f'/proc/{pids[0]}/environ').read_bytes().decode(errors='replace').split('\0') if '=' in x)
    keys='DISPLAY XAUTHORITY DBUS_SESSION_BUS_ADDRESS XDG_SESSION_TYPE XDG_CURRENT_DESKTOP WAYLAND_DISPLAY XDG_SESSION_DESKTOP DESKTOP_SESSION KDE_FULL_SESSION KDE_SESSION_VERSION XDG_CONFIG_DIRS XDG_DATA_DIRS'.split()
    env={k:v for k,v in raw.items() if k in keys}
    env.update(HOME=str(P.home()),USER=os.environ['USER'],PATH=os.environ['PATH'],LANG='C.UTF-8',XDG_RUNTIME_DIR=str(runtime_base))
    env.setdefault('DBUS_SESSION_BUS_ADDRESS','unix:path='+str(runtime_base/'bus'))
    env.setdefault('WAYLAND_DISPLAY','wayland-0')
    env['WAYLAND_DISPLAY']=str(runtime_base/env['WAYLAND_DISPLAY'])
    env['QT_QPA_PLATFORM']='wayland'
    return env
def environment(label):
    base=root/label; env=shell_env(); rt=runtime_base/('p24-'+label)
    env.update(XDG_RUNTIME_DIR=str(rt),PIPEWIRE_RUNTIME_DIR=str(runtime_base),**{'XDG_'+k.upper()+'_HOME':str(base/k) for k in ('config','data','cache','state')})
    return base,rt,env
def appenv(base,env):
    app=base/'squashfs-root'
    if app.is_dir():
        env.update(APPDIR=str(app),LD_LIBRARY_PATH=str(app/'usr/lib')+':'+str(app/'usr/lib/putgd'),QT_PLUGIN_PATH=str(app/'usr/plugins'))
        return str(app/'usr/bin/putgd-cli')
    return '/usr/bin/putgd-cli'
def cli(label,method,args=None,timeout=55):
    base,rt,env=environment(label)
    exe=appenv(base,env)
    r=sp.run([exe,'--socket',str(rt/'putgd/session.sock'),method,json.dumps(args or {})],env=env,capture_output=True,text=True,timeout=timeout)
    reply=json.loads(r.stdout)
    if not reply.get('ok'): raise RuntimeError(f'{method}: '+json.dumps(reply.get('error',{})))
    return reply['result']
def start(label,extra):
    base,rt,env=environment(label)
    base.mkdir(mode=0o700); rt.mkdir(mode=0o700)
    for k in ('config','data','cache','state','archive'): (base/k).mkdir(mode=0o700)
    env['PUTGD_RECORD_DEBUG_LOG']=str(base/'record.log')
    image=None
    for kv in extra:
        k,v=kv.split('=',1)
        if k=='APPIMAGE': image=v
        else: env[k]=v
    cmd=['/usr/bin/putgd','--background']
    if image:
        (base/'data/applications').symlink_to(P.home()/'.local/share/applications')
        img=P(image).resolve(); img.chmod(0o700)
        sp.run([str(img),'--appimage-extract'],cwd=base,stdout=sp.DEVNULL,check=True,timeout=180)
        (root/(label+'-identity.json')).write_bytes(sp.check_output([str(img),'--version-json'],env=env,timeout=30))
        cmd=[str(img),'--background']
    else:
        (root/(label+'-identity.json')).write_bytes(sp.check_output(['/usr/bin/putgd','--version-json'],env=env,timeout=30))
    sp.run(['systemd-run','--user','--collect','--unit=p24-resident-'+label,*['--setenv='+k+'='+v for k,v in env.items()],*cmd],check=True,timeout=30)
    deadline=time.monotonic()+45
    while time.monotonic()<deadline:
        try: s=cli(label,'settings.get',timeout=5); break
        except Exception: time.sleep(1)
    else: raise RuntimeError('resident unavailable')
    patch={'archive':{'keepUploads':True,'root':str(base/'archive')},'actions':{'scroll':{'destination':'local','profileId':None}},'preferences':{'notifications':False,'scrollCaptureFromTop':False,'fileManagerMenu':False,'unlockCredentialsAtStartup':False}}
    cli(label,'settings.patch',{'patch':patch,'expectedRevision':s['metadata']['observedRevision']})
    for _ in range(30):
        caps=cli(label,'scroll.capabilities')
        if caps.get('available'): break
        time.sleep(1)
    print(caps)
def capture(label,name,rect):
    base,rt,env=environment(label)
    r=cli(label,'scroll.prepare',{'rect':rect,'driver':'putgd','maxHeight':12000}); ident={'id':r['id']}
    try:
        cli(label,'scroll.start',ident); time.sleep(1.5)
        try: cli(label,'scroll.autoScroll',dict(ident,on=True))
        except RuntimeError as e: print('autoScroll:',e)
        deadline=time.monotonic()+120
        while time.monotonic()<deadline:
            r=cli(label,'scroll.inspect',ident)
            print({k:r.get(k) for k in ('state','height','placed','steps','pausedBy','pixelsPerNotch')},flush=True)
            if r['state'] not in ('capturing','finishing','preparing','ready'): break
            if r.get('height',0)>=11900 or r.get('pausedBy') in ('lost','no_movement','pointer'): break
            time.sleep(1)
        if r['state']=='capturing': cli(label,'scroll.stop',ident)
        for _ in range(40):
            r=cli(label,'scroll.inspect',ident)
            if r['state'] not in ('capturing','finishing','preparing','ready'): break
            time.sleep(1)
        (root/(label+'-'+name+'-inspect.json')).write_text(json.dumps(r,indent=1))
        for _ in range(20):
            files=sorted((base/'archive').rglob('*.png'),key=lambda f:f.stat().st_mtime)
            if files and files[-1].stat().st_size>0: shutil.copyfile(files[-1],root/(label+'-'+name+'.png')); break
            time.sleep(1)
        print(json.dumps({k:r.get(k) for k in ('endReason','height','placed','steps','pixelsPerNotch','scrolledBy')}))
    except Exception:
        try: cli(label,'scroll.cancel',ident)
        except Exception: pass
        raise
def stop(label):
    base,rt,env=environment(label)
    try: cli(label,'ui.quit',timeout=15)
    except Exception: pass
    sp.run(['systemctl','--user','stop','p24-resident-'+label],timeout=30,check=False)
def browser(url):
    prof=root/('ffprof-%d'%int(time.time())); prof.mkdir(mode=0o700)
    (prof/'user.js').write_text('user_pref("browser.shell.checkDefaultBrowser", false);\nuser_pref("browser.startup.homepage_override.mstone", "ignore");\nuser_pref("browser.aboutwelcome.enabled", false);\nuser_pref("datareporting.policy.dataSubmissionEnabled", false);\nuser_pref("general.smoothScroll", false);\nuser_pref("toolkit.startup.max_resumed_crashes", -1);\n')
    sp.run(['systemd-run','--user','--collect','--unit=p24-browser-%d'%int(time.time()),*['--setenv='+k+'='+v for k,v in shell_env().items()],'--setenv=P2408_BROWSER=1','/snap/bin/firefox','--no-remote','--profile',str(prof),'--kiosk',url],check=True)
def ours():
    out=[]
    for pd in P('/proc').iterdir():
        if not pd.name.isdigit(): continue
        try: env=(pd/'environ').read_bytes()
        except OSError: continue
        if b'\0P2408_BROWSER=1\0' in b'\0'+env: out.append(int(pd.name))
    return out
def browser_stop():
    for p in ours():
        try: os.kill(p,15)
        except OSError: pass
    for _ in range(30):
        pids=[p for p in ours() if p!=os.getpid()]
        if not pids: return
        time.sleep(.5)
    for p in pids:
        try: os.kill(p,9)
        except OSError: pass
    time.sleep(1)
if __name__=='__main__':
    check_lock(); c=sys.argv[1]
    if c=='start': start(sys.argv[2],sys.argv[3:])
    elif c=='capture': capture(sys.argv[2],sys.argv[3],list(map(int,sys.argv[4:8])))
    elif c=='stop': stop(sys.argv[2])
    elif c=='browser': browser(sys.argv[2])
    elif c=='browser-stop': browser_stop()
    elif c=='cli': print(json.dumps(cli(sys.argv[2],sys.argv[3],json.loads(sys.argv[4]) if len(sys.argv)>4 else None)))
