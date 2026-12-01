#!/usr/bin/env python3
"""A lab put.gd resident for #2182 (History drag-out), adapted from #1548's lres.py: its own
config, data, cache and runtime directory, in its own systemd user scope, with the session
environment taken from the desktop's own process.

dragres.py ROOT start APP [--expect-tree TREE]   start the packaged resident (APP = /usr/bin/putgd or an AppRun)
dragres.py ROOT seed                              three History rows: an image with a local copy,
                                                  an image with only a link, a text file with a local copy
dragres.py ROOT rpc METHOD [JSON]
dragres.py ROOT stop
The link row uploads to rx.py on 127.0.0.1:18399 (start it first).
"""
import json, os, struct, subprocess, sys, time, zlib
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
UNIT = 'f2182-res'
RUNTIME = Path('/run/user/%d/f82' % os.getuid())


def session_env():
    uid = os.getuid()
    run = f'/run/user/{uid}'
    pid = None
    for n in ['plasmashell', 'gnome-shell', 'cinnamon', 'labwc', 'kwin_wayland', 'Hyprland']:
        out = subprocess.run(['pgrep', '-u', str(uid), '-x', n], capture_output=True, text=True).stdout.split()
        if out:
            pid = out[0]
            break
    if not pid:
        raise SystemExit('no desktop process found')
    raw = (Path('/proc') / pid / 'environ').read_bytes().split(b'\0')
    env = dict(x.decode(errors='replace').split('=', 1) for x in raw if b'=' in x)
    keep = ['DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY', 'XDG_SESSION_TYPE', 'XDG_CURRENT_DESKTOP', 'XDG_SESSION_DESKTOP', 'DESKTOP_SESSION',
            'DBUS_SESSION_BUS_ADDRESS', 'LANG']
    e = {k: env[k] for k in keep if k in env}
    e.setdefault('DBUS_SESSION_BUS_ADDRESS', f'unix:path={run}/bus')
    if e.get('XDG_SESSION_TYPE') == 'wayland' and not e.get('WAYLAND_DISPLAY'):
        sockets = sorted(n for n in os.listdir(run) if n.startswith('wayland-') and not n.endswith('.lock'))
        if sockets:
            e['WAYLAND_DISPLAY'] = sockets[0]
    if e.get('WAYLAND_DISPLAY') and not e['WAYLAND_DISPLAY'].startswith('/'):
        e['WAYLAND_DISPLAY'] = f'{run}/' + e['WAYLAND_DISPLAY']
    if e.get('XDG_SESSION_TYPE') == 'x11' and 'DISPLAY' not in e:
        e['DISPLAY'] = ':0'
    return e, run


def resident_env():
    e, run = session_env()
    e.update(XDG_RUNTIME_DIR=str(RUNTIME), XDG_CONFIG_HOME=str(ROOT / 'c'), XDG_DATA_HOME=str(ROOT / 'd'), XDG_STATE_HOME=str(ROOT / 's'),
             XDG_CACHE_HOME=str(ROOT / 'cache'))
    if e.get('XDG_SESSION_TYPE') == 'wayland':
        e['QT_QPA_PLATFORM'] = 'wayland'
    return e, run


def rpc(method, params=None, check=True):
    e = json.loads((ROOT / 'env.json').read_text())
    cli = json.loads((ROOT / 'cli.json').read_text())
    r = subprocess.run([*cli, method, '--params-stdin'], input=json.dumps(params or {}), env=dict(os.environ, **e), capture_output=True, text=True, timeout=100)
    try:
        o = json.loads(r.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(r.stdout + r.stderr)
    if check and not o.get('ok'):
        raise RuntimeError(json.dumps(o))
    return o.get('result') if check else o


def until(method, params, test, seconds):
    end = time.time() + seconds
    while True:
        result = rpc(method, params)
        if test(result):
            return result
        if time.time() > end:
            raise SystemExit(f'{method} did not settle: {json.dumps(result)[:400]}')
        time.sleep(0.3)


def png(path, width, height, top, bottom):
    rows = b''.join(b'\0' + bytes([round(top[c] + (bottom[c] - top[c]) * y / height) for _ in range(width) for c in range(3)]) for y in range(height))
    chunk = lambda kind, data: struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
    Path(path).write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b''))


def start(app, expect_tree=None):
    for n in ['c', 'd', 's', 'cache', 'archive', 'in']:
        (ROOT / n).mkdir(mode=0o700, parents=True, exist_ok=True)
    if not RUNTIME.exists():
        RUNTIME.mkdir(mode=0o700)
    e, run = resident_env()
    for name in os.listdir(run):
        link = RUNTIME / name
        try:
            if name not in ('putgd', 'f82') and not link.is_symlink() and not link.exists():
                link.symlink_to(Path(run) / name)
        except OSError:
            pass  # a stale FUSE mount (gvfs) can't be checked; the resident doesn't need it
    (ROOT / 'env.json').write_text(json.dumps(e))
    app = [app]
    cli = [str(Path(app[0]).with_name('putgd-cli'))]
    if Path(app[0]).name == 'AppRun':
        base = Path(app[0]).parent
        cli = ['env', f'LD_LIBRARY_PATH={base}/usr/lib:{base}/usr/lib/putgd', str(base / 'usr/bin/putgd-cli')]
    (ROOT / 'cli.json').write_text(json.dumps(cli))
    pass_env = [f'{k}={v}' for k, v in e.items()]
    subprocess.Popen(['systemd-run', '--user', '--scope', f'--unit={UNIT}', 'env', *pass_env, *app, '--background'],
                     env=dict(os.environ, XDG_RUNTIME_DIR=run), stdout=open(ROOT / 'resident.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True)
    last = None
    for _ in range(300):
        try:
            s = rpc('settings.get')
            break
        except Exception as err:
            last = err
            time.sleep(0.1)
    else:
        raise SystemExit(f'resident did not answer: {last}')
    t = rpc('settings.developmentTemplate')
    d = t.get('document', t)
    for v in d['actions'].values():
        if isinstance(v, dict) and 'destination' in v:
            v.update(destination='local', profileId=None)
    d['archive'].update(keepUploads=True, root=str(ROOT / 'archive'))
    d['preferences']['updates'] = {'check': False}
    rpc('settings.save', {'document': d, 'expectedRevision': s['metadata']['observedRevision']})
    rpc('settings.reload')
    diag = rpc('diagnostics')
    (ROOT / 'diagnostics.json').write_text(json.dumps(diag, indent=1))
    if expect_tree and diag['build'].get('gitTree') != expect_tree:
        raise SystemExit(f"wrong build: {diag['build']}")
    print(json.dumps({'build': diag['build']}), flush=True)


def upload(path, profile=None):
    params = {'paths': [str(path)]}
    if profile:
        params['profileId'] = profile
    operation = rpc('upload.files', params)['operationId']
    until('operation.inspect', {'id': operation}, lambda r: r['state'] in ('completed', 'partial', 'failed', 'cancelled'), 120)
    return next(r for r in rpc('history.list', {'limit': 50})['records'] if r['operationId'] == operation)


def seed():
    inbox = ROOT / 'in'
    png(inbox / 'Dashboard bug 2026-11-30.png', 960, 600, (47, 111, 159), (232, 182, 109))
    png(inbox / 'Shared mockup.png', 960, 600, (120, 60, 160), (60, 180, 140))
    (inbox / 'release-notes.txt').write_text('put.gd #2182 drag-out lab file\n')
    sxcu = inbox / 'drag-lab.sxcu'
    sxcu.write_text(json.dumps({'Version': '16.0.0', 'Name': 'Drag lab', 'DestinationType': 'ImageUploader, FileUploader', 'RequestMethod': 'POST',
                                'RequestURL': 'http://127.0.0.1:18399/upload', 'Body': 'MultipartFormData', 'FileFormName': 'file', 'URL': '{json:url}'}))
    current = rpc('settings.get')
    revision = current['metadata']['observedRevision']
    if not any(p['id'] == 'rx-drag' for p in current['document']['profiles']):
      rpc('settings.importUploader', {'path': str(sxcu), 'expectedRevision': revision, 'profileId': 'rx-drag', 'credentialMode': 'session', 'allowInsecureHttp': True})
    until('settings.get', {}, lambda r: any(p['id'] == 'rx-drag' for p in r['document']['profiles']), 30)
    notes = upload(inbox / 'release-notes.txt', 'rx-drag')
    linked = upload(inbox / 'Shared mockup.png', 'rx-drag')
    # The link-only row: a user deleted the local copy after sharing it.
    local = (linked.get('local') or {}).get('path')
    if local and Path(local).is_file():
        Path(local).unlink()
    image = upload(inbox / 'Dashboard bug 2026-11-30.png', 'rx-drag')
    out = {}
    for name, r in (('image', image), ('link', linked), ('notes', notes)):
        out[name] = {'id': r['id'], 'uploadStatus': r['uploadStatus'], 'local': (r.get('local') or {}).get('status'), 'path': (r.get('local') or {}).get('path'),
                     'linkAvailable': r.get('linkAvailable'), 'link': r.get('link')}
    (ROOT / 'seed.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


def stop():
    subprocess.run(['systemctl', '--user', 'stop', f'{UNIT}.scope'], env=dict(os.environ, XDG_RUNTIME_DIR=f'/run/user/{os.getuid()}'))


if __name__ == '__main__':
    cmd = sys.argv[2]
    if cmd == 'start':
        args = sys.argv[3:]
        start(args[0], args[args.index('--expect-tree') + 1] if '--expect-tree' in args else None)
    elif cmd == 'seed':
        seed()
    elif cmd == 'stop':
        stop()
    elif cmd == 'rpc':
        print(json.dumps(rpc(sys.argv[3], json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}, check=False), indent=1))
