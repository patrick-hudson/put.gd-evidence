#!/usr/bin/env python3
"""Physical lab scrolling capture driver. Run on locked builder.
Start browser in separate test-only profile; visually verify rectangle before capture.
"""
import os, sys, subprocess as sp, json, time, pathlib, shutil
P=pathlib.Path
root=P(__file__).resolve().parent
label=sys.argv[2] if len(sys.argv)>2 else ''
runtime_base=P('/run/user') / str(os.getuid())
session='scroll-colour-votes-2440'
def check_lock():
    data=(P.home()/'putgd-lab/locks/desktop.lock').read_text()
    if f'session: {session}' not in data:
        raise SystemExit('desktop lease not held')
def shell_env():
    for desktop in ('plasmashell','cinnamon'):
        pids=sp.run(['pgrep','-u',str(os.getuid()),'-x',desktop],capture_output=True,text=True).stdout.split()
        if pids: break
    else: raise RuntimeError('no physical desktop session')
    raw=dict(x.split('=',1) for x in P(f'/proc/{pids[0]}/environ').read_bytes().decode(errors='replace').split('\0') if '=' in x)
    keys='DISPLAY XAUTHORITY DBUS_SESSION_BUS_ADDRESS XDG_SESSION_TYPE XDG_CURRENT_DESKTOP WAYLAND_DISPLAY XDG_SESSION_DESKTOP DESKTOP_SESSION KDE_FULL_SESSION KDE_SESSION_VERSION XDG_CONFIG_DIRS XDG_DATA_DIRS'.split()
    env={k:v for k,v in raw.items() if k in keys}
    env.update(HOME=str(P.home()),USER=os.environ['USER'],PATH=os.environ['PATH'],LANG='C.UTF-8',XDG_RUNTIME_DIR=str(runtime_base))
    env.setdefault('DBUS_SESSION_BUS_ADDRESS','unix:path='+str(runtime_base/'bus'))
    if env.get('XDG_SESSION_TYPE')=='wayland':
        if 'WAYLAND_DISPLAY' not in env:
            env['WAYLAND_DISPLAY']=next(x.name for x in runtime_base.glob('wayland-*') if x.is_socket())
        env['WAYLAND_DISPLAY']=str(runtime_base/env['WAYLAND_DISPLAY'])
        env['QT_QPA_PLATFORM']='wayland'
    else: env['QT_QPA_PLATFORM']='xcb'
    return env
def unit_start(unit, env, args):
    sp.run(['systemd-run','--user','--collect','--unit='+unit,*['--setenv='+k+'='+v for k,v in env.items()],*map(str,args)],check=True,timeout=30)
def save(name, val):
    (root/name).write_text(json.dumps(val,indent=2)+'\n')
def environment(label):
    base=root/label
    env=shell_env()
    rt=runtime_base/('sp-'+label)
    assert len(os.fsencode(rt/'putgd/session.sock'))<=107
    env.update(XDG_RUNTIME_DIR=str(rt),PIPEWIRE_RUNTIME_DIR=str(runtime_base),**{'XDG_'+k.upper()+'_HOME':str(base/k) for k in ('config','data','cache','state')})
    return base,rt,env
def cli(label, method, args=None, timeout=55):
    base,rt,env=environment(label)
    appdir=base/'squashfs-root'
    env.update(APPDIR=str(appdir),LD_LIBRARY_PATH=str(appdir/'usr/lib')+':'+str(appdir/'usr/lib/putgd'),QT_PLUGIN_PATH=str(appdir/'usr/plugins'))
    r=sp.run([str(appdir/'usr/bin/putgd-cli'),'--socket',str(rt/'putgd/session.sock'),method,json.dumps(args or {})],env=env,capture_output=True,text=True,timeout=timeout)
    try: reply=json.loads(r.stdout)
    except ValueError: raise RuntimeError(f'{method}: no JSON (exit {r.returncode})')
    if not reply.get('ok'): raise RuntimeError(f'{method}: '+json.dumps(reply.get('error',{})))
    return reply['result']
def start(label, image):
    base,rt,env=environment(label)
    base.mkdir(mode=0o700,exist_ok=False); rt.mkdir(mode=0o700,exist_ok=False)
    for k in ('config','data','cache','state','archive'): (base/k).mkdir(mode=0o700)
    # KWin reads AppImage's temporary permission entries from the desktop user's
    # application directory; only the ephemeral entries go there, as in multi_output_native.py.
    if env.get('XDG_SESSION_TYPE')=='wayland':
        applications=P.home()/'.local/share/applications'
        if not applications.is_dir(): raise RuntimeError('desktop applications directory does not exist')
        (base/'data/applications').symlink_to(applications)
    # Keep Qt/Wayland and PipeWire connected to the real session, but the put.gd
    # socket and all application data private.
    img=P(image).resolve(); img.chmod(0o700)
    sp.run([str(img),'--appimage-extract'],cwd=base,stdout=sp.DEVNULL,check=True,timeout=180)
    save(label+'-identity.json',json.loads(sp.check_output([str(img),'--version-json'],env=env,timeout=30)))
    unit_start('sp-resident-'+label,env,[img,'--background'])
    deadline=time.monotonic()+45
    while time.monotonic()<deadline:
        try: s=cli(label,'settings.get',timeout=5); break
        except Exception: time.sleep(1)
    else: raise RuntimeError('resident unavailable')
    patch={'archive':{'keepUploads':True,'root':str(base/'archive')},'actions':{'scroll':{'destination':'local','profileId':None}},'preferences':{'notifications':False,'scrollCaptureFromTop':False,'fileManagerMenu':False,'unlockCredentialsAtStartup':False}}
    cli(label,'settings.patch',{'patch':patch,'expectedRevision':s['metadata']['observedRevision']})
    deadline=time.monotonic()+30
    while time.monotonic()<deadline:
        caps=cli(label,'scroll.capabilities')
        if caps.get('available'): break
        time.sleep(1)
    save(label+'-capabilities.json',caps)
    print(caps)
def capture(label,name,rect):
    tag=label+'-'+name
    base,rt,env=environment(label)
    before=set((base/'archive').rglob('*.png'))
    result=cli(label,'scroll.prepare',{'rect':rect,'driver':'putgd','maxHeight':60000})
    ident={'id':result['id']}
    try:
        cli(label,'scroll.start',ident)
        time.sleep(1.5)
        try: cli(label,'scroll.autoScroll',dict(ident,on=True))
        except RuntimeError: pass
        deadline=time.monotonic()+240
        while time.monotonic()<deadline:
            result=cli(label,'scroll.inspect',ident)
            print({k:result.get(k) for k in ('state','height','placed','skipped','activity','pausedBy')},flush=True)
            if result['state'] not in ('capturing','finishing','preparing','ready'): break
            if result.get('height',0)>=11900 or result.get('pausedBy') in ('lost','no_movement','pointer'): break
            time.sleep(1)
        if result['state']=='capturing':
            cli(label,'scroll.stop',ident,timeout=55)
        deadline=time.monotonic()+40
        while time.monotonic()<deadline:
            result=cli(label,'scroll.inspect',ident)
            if result['state'] not in ('capturing','finishing','preparing','ready'): break
            time.sleep(1)
        save(tag+'-inspect.json',result)
        deadline=time.monotonic()+20
        while time.monotonic()<deadline:
            files=set((base/'archive').rglob('*.png'))-before
            if len(files)==1:
                f=next(iter(files))
                if f.stat().st_size<50*1024*1024:
                    shutil.copyfile(f,root/(tag+'.png'))
                    break
            time.sleep(1)
        print(json.dumps(result))
    except Exception as e:
        save(tag+'-error.json',{'error':str(e)})
        try: cli(label,'scroll.cancel',ident)
        except Exception: pass
        raise
def arm(label,name,rect):
    base,rt,env=environment(label)
    result=cli(label,'scroll.prepare',{'rect':rect,'driver':'user','maxHeight':60000})
    save(label+'-'+name+'-session.json',{'id':result['id'],'before':sorted(str(p) for p in (base/'archive').rglob('*.png')),'rect':rect})
    print(json.dumps(result))
def begin(label,name,rect):
    tag=label+'-'+name
    base,rt,env=environment(label)
    before=set(str(p) for p in (base/'archive').rglob('*.png'))
    result=cli(label,'scroll.prepare',{'rect':rect,'driver':'user','maxHeight':60000})
    ident={'id':result['id']}
    save(tag+'-session.json',{'id':result['id'],'before':sorted(before),'rect':rect})
    cli(label,'scroll.start',ident)
    deadline=time.monotonic()+12
    while time.monotonic()<deadline:
        status=cli(label,'scroll.inspect',ident)
        if status.get('height',0)>0: break
        time.sleep(.25)
    print(json.dumps(status))
def end(label,name):
    tag=label+'-'+name
    base,rt,env=environment(label)
    session=json.loads((root/(tag+'-session.json')).read_text())
    ident={'id':session['id']}
    result=cli(label,'scroll.inspect',ident)
    if result['state']=='capturing': cli(label,'scroll.stop',ident,timeout=55)
    deadline=time.monotonic()+40
    while time.monotonic()<deadline:
        result=cli(label,'scroll.inspect',ident)
        if result['state'] not in ('capturing','finishing','preparing','ready'): break
        time.sleep(1)
    save(tag+'-inspect.json',result)
    deadline=time.monotonic()+20
    while time.monotonic()<deadline:
        files=set(str(p) for p in (base/'archive').rglob('*.png'))-set(session['before'])
        if len(files)==1:
            f=P(next(iter(files)))
            if f.stat().st_size<50*1024*1024:
                shutil.copyfile(f,root/(tag+'.png'))
                break
        time.sleep(1)
    print(json.dumps(result))
def park(label):
    try: cli(label,'ui.quit',timeout=15)
    except Exception: pass
    sp.run(['systemctl','--user','stop','sp-resident-'+label],timeout=30,check=False)
def resume(label,image):
    base,rt,env=environment(label)
    if not (base/'squashfs-root').exists():
        return start(label,image)
    rt.mkdir(mode=0o700,exist_ok=True)
    unit_start('sp-resident-'+label,env,[P(image).resolve(),'--background'])
    deadline=time.monotonic()+45
    while time.monotonic()<deadline:
        try:
            caps=cli(label,'scroll.capabilities',timeout=5)
            if caps.get('available'): print(caps);return
        except Exception: pass
        time.sleep(.25)
    raise RuntimeError('resumed resident unavailable')
def stop(label):
    base,rt,env=environment(label)
    try: cli(label,'ui.quit',timeout=15)
    except Exception: pass
    sp.run(['systemctl','--user','stop','sp-resident-'+label],timeout=30,check=False)
    # Keep archived evidence in root; remove only the private resident's runtime and data tree.
    if rt.exists(): shutil.rmtree(rt)
    if base.exists(): shutil.rmtree(base)
def browser(url=None):
    # Optional campaign cap: stop before launching a ninth BEFORE crawl.
    if (root/'stop-after-before8').exists() and (root/'before-crawl-8-inspect.json').exists():
        raise SystemExit('Requested eight-capture BEFORE sample is complete')
    prof=root/'browser-profile'; prof.mkdir(mode=0o700,exist_ok=True)
    (prof/'user.js').write_text('user_pref("browser.shell.checkDefaultBrowser", false);\nuser_pref("browser.startup.homepage_override.mstone", "ignore");\nuser_pref("browser.aboutwelcome.enabled", false);\nuser_pref("datareporting.policy.dataSubmissionEnabled", false);\nuser_pref("general.smoothScroll", false);\n')
    browser=shutil.which('firefox') or shutil.which('firefox-esr')
    if browser: args=[browser]
    else:
        args=['flatpak','run','--filesystem='+str(root),'org.mozilla.firefox']
    unit_start('sp-browser',shell_env(),[*args,'--no-remote','--profile',prof,'--new-window',url or (root/'three-pane-chat.html').as_uri()])
if __name__=='__main__':
    check_lock()
    cmd=sys.argv[1]
    if cmd=='start': start(label,sys.argv[3])
    elif cmd=='capture': capture(label,sys.argv[3],list(map(int,sys.argv[4:8])))
    elif cmd=='arm': arm(label,sys.argv[3],list(map(int,sys.argv[4:8])))
    elif cmd=='begin': begin(label,sys.argv[3],list(map(int,sys.argv[4:8])))
    elif cmd=='end': end(label,sys.argv[3])
    elif cmd=='park': park(label)
    elif cmd=='resume': resume(label,sys.argv[3])
    elif cmd=='stop': stop(label)
    elif cmd=='browser': browser(sys.argv[2] if len(sys.argv)>2 else None)
    elif cmd=='browser-stop': sp.run(['systemctl','--user','stop','sp-browser'],timeout=30,check=False)
    elif cmd=='cli': print(json.dumps(cli(label,sys.argv[3],json.loads(sys.argv[4]) if len(sys.argv)>4 else None)))
