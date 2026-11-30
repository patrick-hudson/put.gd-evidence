#!/usr/bin/env python3
"""On-builder Tier 1 step tool: t1.py NAME SESSION CMD [args]. Prints one JSON object per call. Never prints credentials."""
import base64, json, os, shutil, socket, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import labk, dl
name, session, cmd, *args = sys.argv[1:]
appimage = os.environ.get('DL_APPIMAGE') or None
L = labk.Lab(name, appimage=appimage)
env = L.r.env()


def run(argv, **kw):
    return subprocess.run(argv, env=env, capture_output=True, **kw)


def clip_get(mime=None, timeout=15):
    if session == 'x11':
        argv = ['xclip', '-selection', 'clipboard', '-o'] + (['-t', mime] if mime else [])
    else:
        argv = ['wl-paste', '--no-newline'] + (['-t', mime] if mime else [])
    p = run(argv, timeout=timeout)
    return p.returncode, p.stdout


def clip_targets():
    if session == 'x11':
        p = run(['xclip', '-selection', 'clipboard', '-o', '-t', 'TARGETS'], timeout=10)
    else:
        p = run(['wl-paste', '--list-types'], timeout=10)
    return p.stdout.decode(errors='replace').split()


def clip_set(path, mime):
    argv = (['xclip', '-selection', 'clipboard', '-t', mime, '-i', path] if session == 'x11' else ['wl-copy', '-t', mime])
    stdin = None if session == 'x11' else open(path, 'rb')
    p = subprocess.Popen(argv, env=env, stdin=stdin, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    time.sleep(.8)
    return p.pid


def out(**kw):
    print(json.dumps(kw, default=str), flush=True)


def summarize(rec):
    keep = ('id', 'name', 'bytes', 'sha256', 'link', 'phase', 'profileId', 'operationId', 'created', 'mime')
    d = {k: rec.get(k) for k in keep}
    d['local'] = (rec.get('local') or {}).get('path')
    d['objectKey'] = (rec.get('objectReference') or {}).get('key')
    return d


def link_and_sha(rec):
    status, body = labk.http_get(rec['link'])
    return status, labk.sha(body) if status == 200 else None


def after_op(res):
    items = res.get('items') or []
    return dict(state=res.get('state'), items=len(items), phases=[i.get('phase') for i in items], err=[(i.get('error') or {}).get('code') for i in items])


def diag():
    try:
        d = L.call('ui.diagnostics', dict(action='inspect'))['desktopSupport']['details']
    except dl.CallError as e:
        if e.code != 'ui_view_closed':
            raise
        L.call('ui.show', dict(view='settings'))
        time.sleep(2)
        d = L.call('ui.diagnostics', dict(action='inspect'))['desktopSupport']['details']
    sn = L.call('ui.snapshot', {})
    return d, sn


if cmd == 'start':
    pid = L.r.start()
    d, sn = diag()
    out(pid=pid, build=d['build'], qt=d['qtVersion'], trayAvailable=d['trayAvailable'], trayIcon=d['trayIcon'].get('shown'),
        loginSession=d['loginSession'], shell=dl.desktop_env().get('_shell'), session=session, backend=d['backend'])
elif cmd == 'restart':
    try:
        L.r.call('ui.quit', timeout=15)
    except Exception:
        pass
    time.sleep(3)
    sk = L.r.sock
    for _ in range(20):
        if not os.path.exists(sk):
            break
        time.sleep(.5)
    pid = L.r.start()
    d, sn = diag()
    out(pid=pid, build=d['build'], qt=d['qtVersion'], trayAvailable=d['trayAvailable'], trayIcon=d['trayIcon'].get('shown'), loginSession=d['loginSession'],
        shell=dl.desktop_env().get('_shell'), session=session, backend=d['backend'])
elif cmd == 'openlink':
    import glob
    def browsers():
        res = {}
        for d in glob.glob('/proc/[0-9]*'):
            try:
                comm = open(d + '/comm').read().strip()
                if os.stat(d).st_uid == os.getuid() and comm in ('firefox', 'firefox-bin', 'chrome', 'chromium', 'brave', 'epiphany', 'chatgpt', 'codex', 'konqueror', 'falkon', 'librewolf'):
                    res[int(d.split('/')[-1])] = comm
            except OSError:
                pass
        return res
    rec = L.latest(1)[0]
    before = browsers()
    t0 = time.time()
    try:
        r = L.call('history.openLink', dict(id=rec['id']), timeout=60)
        res = dict(opened=r.get('opened'), route=r.get('route'), fallbackFrom=r.get('fallbackFrom'))
    except dl.CallError as e:
        res = dict(error=e.code, message=e.message)
    time.sleep(float(args[0]) if args else 8)
    after = browsers()
    alive = os.path.exists('/proc/%d' % int(open(L.r.root / 'resident.pid').read()))
    try:
        L.call('ui.snapshot', {}); responsive = True
    except Exception:
        responsive = False
    out(link=rec['link'], secs=round(time.time() - t0, 2), residentAlive=alive, residentResponsive=responsive, newBrowserPids=[[k, v] for k, v in after.items() if k not in before],
        browsersBefore=len(before), **res)
elif cmd == 'kill_pids':
    done = []
    for a in args:
        try:
            os.kill(int(a), 15); done.append(int(a))
        except OSError as e:
            done.append('%s:%s' % (a, e.errno))
    time.sleep(1.5)
    out(signalled=done)
elif cmd == 'tray_quit':
    import re, glob
    def mine():
        res = {}
        for d in glob.glob('/proc/[0-9]*'):
            try:
                if os.stat(d).st_uid != os.getuid():
                    continue
                env = open(d + '/environ', 'rb').read().split(b'\0')
                if ('XDG_RUNTIME_DIR=' + str(L.r.rt)).encode() in env:
                    res[int(d.split('/')[-1])] = open(d + '/comm').read().strip()
            except OSError:
                pass
        return res
    before = mine()
    pid = int(open(L.r.root / 'resident.pid').read())
    def gd(*a):
        return run(['gdbus', 'call', '--session'] + list(a), timeout=15)
    p = gd('--dest', 'org.kde.StatusNotifierWatcher', '--object-path', '/StatusNotifierWatcher', '--method', 'org.freedesktop.DBus.Properties.Get', 'org.kde.StatusNotifierWatcher', 'RegisteredStatusNotifierItems')
    svc = re.findall(r"org\.kde\.StatusNotifierItem\.putgd_[0-9a-f]+", p.stdout.decode())
    svc = [x for x in svc]
    d, sn = diag()
    rid = [r['id'] for r in d['trayMenu']['rows'] if r['name'] == 'trayQuit'][0]
    t0 = time.time()
    r = gd('--dest', svc[0], '--object-path', '/Menu', '--method', 'com.canonical.dbusmenu.Event', str(rid), 'clicked', '<0>', 'uint32 ' + str(int(time.time()) % 4000000000))
    gone_at = None
    while time.time() - t0 < 40:
        if not os.path.exists('/proc/%d' % pid) or open('/proc/%d/stat' % pid).read().split()[2] == 'Z':
            gone_at = time.time() - t0; break
        time.sleep(.1)
    time.sleep(1)
    after = mine()
    out(clicked='trayQuit', rowId=rid, exitedAfterSecs=(round(gone_at, 2) if gone_at else None), hung=(gone_at is None), procsBefore=len(before), procsAfter=len(after), leftover=sorted(set(after.values())), socketGone=not os.path.exists(L.r.sock))
elif cmd == 'creds':  # re-store session credentials for an existing deps-<kind> profile (after a resident restart)
    kind = args[0]
    keys = {'s3': labk.s3_set2, 'r2': labk.r2_scoped, 'b2': labk.b2_scoped}[kind]()[0]
    L.secrets += tuple(keys.values())
    st = L.setup('setup.storeCredentials', 'deps-' + kind, credentials=keys)
    out(kind=kind, state=st['state'])
elif cmd == 'ocr_row':
    import pointer, re as _re
    P = pointer.make(session, env)
    fx = subprocess.Popen(['python3', os.path.expanduser('~/work/deps1130/lib/fixture.py')], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    lay = json.loads(fx.stdout.readline()); time.sleep(2)
    root = str(L.r.root)
    L.patch(archive=dict(keepUploads=True, root=root + '/files'), preferences=dict(notifications=False, launchAtLogin=False))
    lines = lay['lines']
    res = dict(engine=os.environ.get('DL_APPIMAGE') or 'native')
    try:
        def norm(t):
            return ' '.join(t.split())
        # 1) Copy text from a region
        before = clip_get()[1]
        op = L.call('action.invoke', dict(action='text'))
        time.sleep(2.0)
        P.drag(90, 95, 1250, 95 + 80 + 70)
        st = None
        for _ in range(60):
            st = L.call('text.inspect', dict(id=op['operationId']))
            if st.get('state') in ('completed', 'failed', 'cancelled'):
                break
            time.sleep(.5)
        time.sleep(.6)
        got = clip_get()[1].decode(errors='replace')
        want = norm(' '.join(lines[:2]))
        res['copyText'] = dict(state=st.get('state'), copyStatus=st.get('copyStatus'), clipboard=got, expected=lines[:2], equalNormalized=(norm(got) == want), languages=st.get('languagesUsed'), timings=st.get('timings'))
        # 2) editor: capture the secrets region, Copy text tool, Quick redact
        op = L.call('action.invoke', dict(action='edit'))
        eid = op['operationId']
        time.sleep(2.0)
        rect = (90, 250, 1250, 735)
        P.drag(*rect)
        for _ in range(60):
            try:
                ins = L.call('editor.inspect', dict(id=eid))
                if ins.get('phase') == 'editing':
                    break
            except dl.CallError:
                pass
            time.sleep(.5)
        res['editor'] = dict(size=[ins.get('width'), ins.get('height')])
        rc = L.call('editor.recognize', dict(id=eid))
        for _ in range(60):
            ins = L.call('editor.inspect', dict(id=eid))
            if ins['text']['state'] in ('completed', 'failed'):
                break
            time.sleep(.5)
        txt = ins['text']
        words = [dict(i=i, text=w.get('text'), rect=w.get('rect')) for i, w in enumerate(txt.get('words') or [])]
        L.call('editor.selectText', dict(id=eid, result=txt.get('result'), all=True)) if False else None
        L.call('editor.selectText', dict(id=eid, result=txt['result'], **{'from': 0, 'to': max(0, len(words) - 1)}))
        cp = L.call('editor.copyText', dict(id=eid, result=txt['result'], all=True))
        time.sleep(.6)
        clip2 = clip_get()[1].decode(errors='replace')
        res['textTool'] = dict(state=txt['state'], wordCount=len(words), copyStatus=cp.get('copyStatus'), characters=cp.get('characters'), clipboard=clip2, expected=lines[2:8], equalNormalized=(norm(clip2) == norm(' '.join(lines[2:8]))), words=words)
        applied = L.call('editor.apply', dict(id=eid, commands=[dict(op='redactText', categories=['email', 'phone', 'ip', 'card', 'key'])]))
        ins = L.call('editor.inspect', dict(id=eid))
        shapes = [dict(kind=sh.get('kind') or sh.get('type'), rect=sh.get('rect') or sh.get('bounds'), raw=(None if (sh.get('rect') or sh.get('bounds')) else sh)) for sh in ins.get('shapes') or []]
        outp = str(L.out / 'quick-redact-out.png')
        if os.path.exists(outp):
            os.unlink(outp)
        L.call('editor.saveCopy', dict(id=eid, path=outp, overwrite=False))
        res['quickRedact'] = dict(applied={k: v for k, v in applied.items() if k != 'created'}, created=len(applied.get('created') or []), shapeCount=len(shapes), shapes=shapes, saved=outp, imageSize=[ins.get('width'), ins.get('height')])
        L.call('editor.cancel', dict(id=eid))
    finally:
        try:
            fx.stdin.close(); fx.wait(10)
        except Exception:
            pass
    out(**res)
elif cmd == 'record':
    # record SECONDS FORMAT [still]: records the whole monitor while the motion fixture runs; analyzer = extracted AppImage dir ($DL_ANALYZER)
    secs = float(args[0]); fmt = args[1]; still = len(args) > 2 and args[2] == 'still'
    analyzer = os.environ.get('DL_ANALYZER')
    fxa = ['python3', os.path.expanduser('~/work/deps1130/lib/fixture_motion.py')] + (['--still'] if still else [])
    fx = subprocess.Popen(fxa, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    fx.stdout.readline(); time.sleep(1.5)
    root = str(L.r.root)
    L.patch(archive=dict(keepUploads=True, root=root + '/files'), preferences=dict(notifications=False, launchAtLogin=False))
    res = dict(still=still, format=fmt)
    try:
        prep = L.call('recording.prepare', dict(target=dict(kind='monitor'), format=fmt, fps=30, audio=dict(system=False)))
        rid = prep['recordingId']
        st = None
        for _ in range(240):
            st = L.call('recording.inspect', dict(id=rid))
            if st.get('state') in ('ready', 'failed', 'reviewing', 'idle'):
                break
            time.sleep(.5)
        res['readyState'] = st.get('state'); res['readyError'] = st.get('error')
        try:
            L.call('recording.overlay', dict(id=rid, visible=False))
        except Exception:
            pass
        time.sleep(1.5)
        L.call('recording.start', dict(id=rid))
        t0 = time.time()
        time.sleep(secs)
        stopped = L.call('recording.stop', dict(id=rid), timeout=90)
        res['durationUs'] = stopped.get('durationUs')
        outp = str(L.out / ('rec-%s.%s' % ('still' if still else 'moving', fmt)))
        if os.path.exists(outp):
            os.unlink(outp)
        L.call('recording.saveCopy', dict(id=rid, path=outp, overwrite=True))
        for _ in range(240):
            st = L.call('recording.inspect', dict(id=rid))
            if st.get('state') == 'reviewing' and (st.get('lastExport') or {}).get('status') in ('saved', 'failed'):
                break
            time.sleep(.5)
        res['export'] = (st.get('lastExport') or {}).get('status')
        res['clip'] = outp
        res['bytes'] = os.path.getsize(outp) if os.path.exists(outp) else None
        L.call('recording.cancel', dict(id=rid))
        if analyzer and os.path.exists(outp):
            m = subprocess.run([analyzer + '/usr/bin/putgd-record', '--motion', outp], capture_output=True, text=True, timeout=120)
            res['motionRaw'] = (m.stdout.strip() or m.stderr.strip())[:400]
            vi = subprocess.run([analyzer + '/usr/bin/putgd-record', '--version-json'], capture_output=True, text=True, timeout=30)
        # clip probe with ffprobe if present
        pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,nb_frames,duration', '-of', 'json', outp], capture_output=True, text=True) if os.path.exists(outp) and shutil.which('ffprobe') else None
        if pr and pr.returncode == 0:
            res['ffprobe'] = json.loads(pr.stdout)
    finally:
        try:
            fx.stdin.close(); fx.wait(10)
        except Exception:
            pass
    out(**res)
elif cmd == 'proton':
    host = args[0]
    ref = 'putgd/proton/lab-' + ('aurora-amd' if host == 'aurora' else host)
    root = str(L.r.root)
    L.patch(archive=dict(keepUploads=True, root=root + '/files'), preferences=dict(notifications=False, launchAtLogin=False))
    stamp = time.strftime('%Y%m%d%H%M%S', time.gmtime())
    pro = dict(id='deps-proton', label='deps1130 Proton', provider='proton-drive', credentials=dict(mode='keychain', reference=ref),
               settings=dict(accountRootUid='', folderUid='', shareByDefault=True, linkExpirationDays=0, sharePasswordReference=None, requestTimeoutMs=120000))
    cur = L.settings()['document']['profiles']
    L.patch(profiles=[p for p in cur if p['id'] != 'deps-proton'] + [pro])
    steps = {}
    acct = L.setup('setup.inspectAccount', 'deps-proton')
    steps['inspectAccount'] = acct['state']
    if acct['state'] != 'completed':
        out(steps=steps, error=acct.get('error'), result=acct); sys.exit(0)
    pro['settings']['accountRootUid'] = acct['result']['accountRootUid']
    L.patch(profiles=[p for p in L.settings()['document']['profiles'] if p['id'] != 'deps-proton'] + [pro])
    fold = L.setup('setup.createFolder', 'deps-proton', input=dict(name='deps1130-' + stamp))
    steps['createFolder'] = fold['state']
    if fold['state'] != 'completed':
        out(steps=steps, error=fold.get('error')); sys.exit(0)
    pro['settings'].update(folderUid=fold['result']['uid'], folderName=fold['result'].get('name', 'deps1130-' + stamp))
    L.patch(profiles=[p for p in L.settings()['document']['profiles'] if p['id'] != 'deps-proton'] + [pro])
    test = L.setup('setup.testDestination', 'deps-proton')
    steps['testDestination'] = dict(state=test['state'], scope=(test.get('result') or {}).get('testScope'))
    L.patch(actions={n: dict(destination='upload', profileId='deps-proton', publicationMode='share') for n in ('region', 'window', 'desktop', 'monitor', 'clipboard', 'edit')})
    t0 = time.time()
    op = L.call('action.invoke', dict(action='desktop'))['operationId']
    res = L.wait_op(op, timeout=300)
    rec = L.latest(1)[0]
    d = L.call('history.detail', dict(id=rec['id']))
    link = rec.get('link') or ''
    from urllib.parse import urlsplit
    sp = urlsplit(link)
    out(steps=steps, secs=round(time.time() - t0, 1), op=after_op(res), rec=summarize(rec), linkHost=sp.hostname, linkScheme=sp.scheme, linkHasFragment=bool(sp.fragment), linkPathPrefix=sp.path[:8],
        shareStatus=d.get('shareStatus'), keys=sorted(k for k in d.keys())[:60])
elif cmd == 'proton_check':
    rec = L.latest(1)[0]
    try:
        r = L.call('history.inspectLink', dict(id=rec['id']), timeout=120)
    except dl.CallError as e:
        r = dict(error=e.code, message=e.message)
    sid = r.get('shareOperationId')
    final = None
    for _ in range(120):
        final = L.call('share.inspect', dict(id=sid))
        if final.get('state') not in ('accepted', 'running'):
            break
        time.sleep(1)
    out(shareState=final.get('state'), status=final.get('status'), error=final.get('error'), keys=sorted(final.keys())[:20])
elif cmd == 'proton_revoke':
    rec = L.latest(1)[0]
    try:
        r = L.call('history.revokeLink', dict(id=rec['id']), timeout=120)
    except dl.CallError as e:
        out(error=e.code, message=e.message); sys.exit(0)
    sid = r.get('shareOperationId') or r.get('revokeOperationId') or r.get('operationId')
    final = None
    for _ in range(120):
        final = L.call('share.inspect', dict(id=sid)) if sid else r
        if final.get('state') not in ('accepted', 'running', None):
            break
        time.sleep(1)
    d = L.call('history.detail', dict(id=rec['id']))
    out(replyKeys=sorted(r.keys())[:12], state=final.get('state'), status=final.get('status'), shareStatus=d.get('shareStatus'), linkAvailable=d.get('linkAvailable'))
elif cmd == 'quit':
    try:
        L.r.call('ui.quit', timeout=15)
    except Exception as e:
        out(error=str(e))
    time.sleep(2)
    out(socketGone=not os.path.exists(L.r.sock))
elif cmd == 'diag':
    d, sn = diag()
    out(build=d['build'], qt=d['qtVersion'], trayAvailable=d['trayAvailable'], shortcuts={k: v.get('bound') for k, v in d['shortcuts']['bindings'].items()},
        memory=d['memory'], backend=d['backend'])
elif cmd == 'setup':
    kind, tag = args[0], args[1]
    root = str(L.r.root)
    L.patch(archive=dict(keepUploads=True, root=root + '/files'), preferences=dict(notifications=False, launchAtLogin=False))
    p = L.add_profile(kind, 'deps-' + kind, tag)
    L.route('deps-' + kind)
    out(kind=kind, prefix=p['prefix'], origin=p['origin'], ok=True)
elif cmd == 'capture':  # capture desktop|monitor|clipboard (no input needed)
    action = args[0]
    t0 = time.time()
    op = L.call('action.invoke', dict(action=action))['operationId']
    res = L.wait_op(op)
    rec = L.latest(1)[0]
    out(action=action, secs=round(time.time() - t0, 2), op=after_op(res), rec=summarize(rec))
elif cmd == 'region':
    x1, y1, x2, y2 = map(int, args[:4])
    import pointer
    P = pointer.make(session, env)
    t0 = time.time()
    op = L.call('action.invoke', dict(action='region'))['operationId']
    time.sleep(float(args[4]) if len(args) > 4 else 2.0)
    P.drag(x1, y1, x2, y2)
    res = L.wait_op(op)
    rec = L.latest(1)[0]
    out(action='region', rect=[x1, y1, x2, y2], secs=round(time.time() - t0, 2), op=after_op(res), rec=summarize(rec))
elif cmd == 'verify_link':
    rec = L.latest(int(args[0]) if args else 1)
    res = []
    for r in rec:
        status, h = link_and_sha(r)
        res.append(dict(id=r['id'], name=r['name'], status=status, linkSha=h, sha=r.get('sha256'), match=(h == r.get('sha256'))))
    out(results=res)
elif cmd == 'clipcheck':  # does the clipboard hold the newest record's link?
    rec = L.latest(1)[0]
    rc, data = clip_get()
    out(rc=rc, targets=clip_targets(), clipEqualsLink=(data.decode(errors='replace').strip() == rec['link']), linkLen=len(rec['link']), clipLen=len(data))
elif cmd == 'copylink':
    rec = L.latest(1)[0]
    L.call('history.copyLink', dict(id=rec['id']))
    time.sleep(.8)
    rc, data = clip_get()
    out(rc=rc, equal=(data.decode(errors='replace').strip() == rec['link']))
elif cmd == 'copyimage':
    rec = L.latest(1)[0]
    L.call('history.copyImage', dict(id=rec['id']))
    time.sleep(1.0)
    rc, data = clip_get('image/png')
    p = L.out / 'clip-copyimage.png'
    p.write_bytes(data)
    out(rc=rc, bytes=len(data), path=str(p), recSha=rec.get('sha256'), local=(rec.get('local') or {}).get('path'), clipSha=labk.sha(data))
elif cmd == 'clipboard_upload':
    # synthetic PNG -> clipboard -> action clipboard
    import struct, zlib
    w, h = 160, 96
    seed = int(time.time()) % 200
    raw = b''.join(b'\0' + b''.join(bytes(((x * 3 + seed) % 256, (y * 5 + seed) % 256, (x ^ y) % 256)) for x in range(w)) for y in range(h))
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b'')
    p = L.out / 'clipboard-input.png'
    p.write_bytes(png)
    clip_set(str(p), 'image/png')
    op = L.call('action.invoke', dict(action='clipboard'))['operationId']
    res = L.wait_op(op)
    rec = L.latest(1)[0]
    status, h2 = link_and_sha(rec)
    out(action='clipboard', op=after_op(res), rec=summarize(rec), inputSha=labk.sha(png), linkStatus=status, linkSha=h2)
elif cmd == 'history_open':
    cmdv = [appimage, '--history'] if appimage else ['putgd', '--history']
    p = subprocess.run(cmdv, env=env, capture_output=True, timeout=40)
    time.sleep(2.5)
    st = L.call('ui.history', dict(action='inspect'))
    out(launcherRc=p.returncode, total=st.get('total'), heading=st.get('heading'), countLabel=st.get('countLabel'), layout=st.get('layout'), rows=st.get('rows'))
elif cmd == 'history_list':
    recs = L.call('history.list', dict(limit=50))['records']
    out(count=len(recs), items=[summarize(r) for r in recs])
elif cmd == 'delete_all':
    kind = args[0] if args else 's3'
    rem = labk.Remote(kind)
    L.secrets += rem.secrets
    prefix = [p for p in L.settings()['document']['profiles'] if p['id'] == 'deps-' + kind][0]['settings']['objectPrefix']
    recs = [r for r in L.call('history.list', dict(limit=100))['records'] if r.get('phase') == 'uploaded' and ((r.get('objectReference') or {}).get('key') or '').startswith(prefix)]
    ids = [r['id'] for r in recs]
    before = [dict(status=rem.head(r['objectReference']['key']), bytes=r.get('bytes')) for r in recs]
    if not ids:
        out(deleted=0)
    else:
        prep = L.call('delete.prepare', dict(ids=ids))
        did = L.call('delete.confirm', dict(ids=ids, acknowledgement=prep['acknowledgement']))['deleteOperationId']
        end = time.monotonic() + 180
        while time.monotonic() < end:
            doc = L.call('delete.inspect', dict(id=did))
            if doc['state'] not in ('accepted', 'running'):
                break
            time.sleep(.5)
        time.sleep(2)
        after = []
        for r in recs:
            key = r['objectReference']['key']
            link = r.get('link') or ''
            lk = labk.http_get(link)[0] if link else None
            after.append(dict(head=rem.head(key), publicLink=lk))
        out(deleted=len(ids), state=doc['state'], itemStates=[i.get('status') for i in doc['items']],
            presentBefore=[b['status'] == [200, b['bytes']] or (b['status'][0] == 200 and b['status'][1] == b['bytes']) for b in before],
            absentAfter=[a['head'][0] == 404 for a in after], publicLinkAfter=[a['publicLink'] for a in after])
elif cmd == 'tray':
    import re
    def gd(*a, timeout=15):
        p = run(['gdbus', 'call', '--session'] + list(a), timeout=timeout)
        return p.returncode, p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')[:200]
    rc, o, e = gd('--dest', 'org.kde.StatusNotifierWatcher', '--object-path', '/StatusNotifierWatcher', '--method', 'org.freedesktop.DBus.Properties.Get',
                  'org.kde.StatusNotifierWatcher', 'RegisteredStatusNotifierItems')
    items = re.findall(r"'([^']+)'", o)
    rc2, o2, _ = gd('--dest', 'org.kde.StatusNotifierWatcher', '--object-path', '/StatusNotifierWatcher', '--method', 'org.freedesktop.DBus.Properties.Get',
                    'org.kde.StatusNotifierWatcher', 'IsStatusNotifierHostRegistered')
    ours = None
    for it in items:
        svc, sep, path = it.partition('/')
        path = '/' + path if sep else '/StatusNotifierItem'
        rc3, o3, _ = gd('--dest', svc, '--object-path', path, '--method', 'org.freedesktop.DBus.Properties.GetAll', 'org.kde.StatusNotifierItem')
        if 'putgd' in o3.lower() or 'put.gd' in o3.lower():
            m = re.search(r"'Menu': <objectpath '([^']+)'>", o3)
            ours = dict(service=svc, path=path, menu=m.group(1) if m else None, id=(re.search(r"'Id': <'([^']*)'>", o3) or [None, None])[1],
                        title=(re.search(r"'Title': <'([^']*)'>", o3) or [None, None])[1], iconName=(re.search(r"'IconName': <'([^']*)'>", o3) or [None, None])[1],
                        hasPixmap='IconPixmap' in o3)
            break
    d, sn = diag()
    rows = [(r['id'], r['name'], r['label']) for r in d['trayMenu']['rows'] if r.get('visible')]
    layout = []
    if ours and ours['menu']:
        rc4, o4, e4 = gd('--dest', ours['service'], '--object-path', ours['menu'], '--method', 'com.canonical.dbusmenu.GetLayout', '0', '4', '@as []')
        layout = re.findall(r"'label': <'([^']*)'>", o4)
    res = dict(watcherItems=len(items), hostRegistered=('true' in o2), ours=ours, diagVisibleRows=rows, dbusmenuLabels=layout)
    if len(args) > 0 and args[0] == 'click' and ours:
        rid = [r[0] for r in rows if r[1] == args[1]][0]
        t0 = time.time()
        before = L.latest(1)[0]['id'] if L.latest(1) else None
        gd('--dest', ours['service'], '--object-path', ours['menu'], '--method', 'com.canonical.dbusmenu.Event', str(rid), 'clicked', '<0>', 'uint32 ' + str(int(time.time()) % 4000000000))
        res['clicked'] = args[1]
        if args[1] == 'region':
            import pointer
            P = pointer.make(session, env)
            time.sleep(2.0)
            x1, y1, x2, y2 = map(int, args[2:6])
            P.drag(x1, y1, x2, y2)
            end = time.monotonic() + 90
            rec = None
            while time.monotonic() < end:
                r0 = L.latest(1)
                if r0 and r0[0]['id'] != before and r0[0].get('phase') in ('uploaded', 'failed'):
                    rec = r0[0]; break
                time.sleep(.5)
            res['rec'] = summarize(rec) if rec else None
            res['secs'] = round(time.time() - t0, 2)
        else:
            time.sleep(2)
        d2, _ = diag()
        res['trayClicked'] = d2['trayMenu'].get('clicked')
    out(**res)
else:
    out(error='unknown cmd ' + cmd)
