#!/usr/bin/env python3
"""#2180 Link format / Copy as Markdown: the CLI-driven checks on a real desktop session.

Runs on the desktop's own host, under its desktop lock, with the package under test
installed. It starts a PRIVATE resident (own XDG folders, a short private runtime
folder, the session's own display and bus), configures a live S3 destination with
presigned links under a unique acceptance prefix, stores key set 2 as SESSION
credentials in-process (the key never goes through a command line, a log or this
script's output), and drives put.gd through putgd-cli as an agent would.

  desk2180.py --desktop kde|gnome|cinnamon --run DIR STAGE

Stages: start, uploads, history, cleanup. Every clipboard text is read back with a
client that is not put.gd (wl-paste / xclip). Presigned links are never printed in
full: a link is shown as its address up to the query, then an ellipsis.
"""
import argparse
import socket
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

LEADERS = {'kde': ['plasmashell', 'kwin_wayland'], 'gnome': ['gsd-media-keys', 'gnome-shell'], 'cinnamon': ['cinnamon']}
SESSION_KEYS = ('DISPLAY', 'XAUTHORITY', 'WAYLAND_DISPLAY', 'XDG_RUNTIME_DIR', 'DBUS_SESSION_BUS_ADDRESS', 'XDG_CURRENT_DESKTOP', 'XDG_SESSION_TYPE',
                'XDG_SESSION_DESKTOP', 'DESKTOP_SESSION', 'KDE_FULL_SESSION', 'KDE_SESSION_VERSION', 'XDG_SESSION_ID', 'XDG_SEAT', 'XDG_VTNR', 'LANG', 'PATH',
                'HOME', 'USER', 'LOGNAME', 'SHELL', 'GDMSESSION', 'XDG_DATA_DIRS', 'XDG_CONFIG_DIRS')


def parse():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--desktop', required=True, choices=sorted(LEADERS))
    parser.add_argument('--run', required=True)
    parser.add_argument('--build', default='/usr/bin')
    parser.add_argument('stage', choices=['start', 'uploads', 'history', 'cleanup', 'clipcheck', 'clipsentinel', 'one', 'notify'])
    parser.add_argument('--before', action='store_true', help='a build without Link format: leave preferences.linkFormat out')
    parser.add_argument('--format', default='markdown')
    parser.add_argument('--row', default='singleId', help='state key of the History row id to compare with')
    parser.add_argument('--label', default='ui')
    return parser.parse_args()


args = parse()
RUN = Path(args.run)
STATE = RUN / 'state.json'
RT = Path('/run/user/%d/pg2180' % os.getuid())


def say(*parts):
    line = ' '.join(str(p) for p in parts)
    print(line, flush=True)
    with open(RUN / 'driver.log', 'a') as log:
        log.write(line + '\n')


def session_environment():
    for name in LEADERS[args.desktop]:
        for pid in subprocess.run(['pgrep', '-u', str(os.getuid()), '-x', name], capture_output=True, text=True).stdout.split():
            try:
                raw = Path('/proc/%s/environ' % pid).read_bytes().split(b'\0')
            except OSError:
                continue
            found = dict(item.decode(errors='replace').split('=', 1) for item in raw if b'=' in item)
            if found.get('XDG_RUNTIME_DIR') and (found.get('DISPLAY') or found.get('WAYLAND_DISPLAY')):
                return {key: found[key] for key in SESSION_KEYS if key in found}
    raise SystemExit('no desktop session process found')


SESSION = session_environment()
WAYLAND = bool(SESSION.get('WAYLAND_DISPLAY'))
PRIVATE = dict(SESSION, XDG_CONFIG_HOME=str(RUN / 'cfg'), XDG_DATA_HOME=str(RUN / 'data'), XDG_STATE_HOME=str(RUN / 'state'), XDG_CACHE_HOME=str(RUN / 'cache'),
               XDG_RUNTIME_DIR=str(RT))
if WAYLAND:  # the private runtime folder holds no compositor socket: name the real one by path
    PRIVATE['WAYLAND_DISPLAY'] = str(Path(SESSION['XDG_RUNTIME_DIR']) / SESSION['WAYLAND_DISPLAY'])
    PRIVATE['PIPEWIRE_RUNTIME_DIR'] = SESSION['XDG_RUNTIME_DIR']
SOCKET = RT / 'putgd/session.sock'


def state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save(**values):
    current = state()
    current.update(values)
    STATE.write_text(json.dumps(current, indent=1))


def cli(method, params=None, timeout=120):
    out = subprocess.run([str(Path(args.build) / 'putgd-cli'), '--params-stdin', method], input=json.dumps(params or {}), capture_output=True, text=True,
                         env=PRIVATE, timeout=timeout)
    try:
        return json.loads(out.stdout)
    except ValueError:
        return {'ok': False, 'error': {'code': 'no_reply', 'message': (out.stdout + out.stderr)[:200]}, 'result': {}}


def sock_call(method, params, timeout=60):
    """One request straight on the session socket (putgd-cli refuses credential methods: they are typed in Destinations)."""
    request = json.dumps({'schemaVersion': 1, 'requestId': 'f2180', 'session': str(SOCKET), 'method': method, 'params': params}).encode() + b'\n'
    client = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    client.settimeout(timeout)
    client.connect(str(SOCKET))
    client.sendall(request)
    data = b''
    while not data.endswith(b'\n'):
        chunk = client.recv(1 << 20)
        if not chunk:
            break
        data += chunk
    client.close()
    return json.loads(data)


def must(method, params=None, **kw):
    reply = cli(method, params, **kw)
    if not reply['ok']:
        raise SystemExit('%s failed: %s %s' % (method, reply['error'].get('code'), str(reply['error'].get('message'))[:200]))
    return reply['result']


def until(check, seconds=30, step=0.3):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        value = check()
        if value:
            return value
        time.sleep(step)
    return None


def short(text):
    """A copied text with every link cut at its query: presigned links hold an access key id."""
    return re.sub(r'(https?://[^\s"\')<>?]+)\?[^\s"\')<>]*', r'\1?…', text)


# --- the clipboard, through a client that is not put.gd

def clip_put(text):
    """A sentinel, so a stale clipboard is never read as the answer. GNOME's wl-copy needs a focused surface it cannot get from a script: best effort there."""
    argv = ['wl-copy'] if WAYLAND else ['xclip', '-selection', 'clipboard', '-i']
    try:
        subprocess.run(argv, input=text.encode(), env=SESSION, timeout=6, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
        return False


def clip_get():
    argv = ['wl-paste', '-n'] if WAYLAND else ['xclip', '-selection', 'clipboard', '-o']
    result = subprocess.run(argv, env=SESSION, capture_output=True, timeout=15)
    return result.stdout.decode(errors='replace')


def credentials():
    """Key set 2 from ~/Documents/creds.txt, parsed in memory. Never printed."""
    lines = (Path.home() / 'Documents/creds.txt').read_text().split('\n')
    found = None
    for line in lines:
        parts = line.split()
        if len(parts) == 2 and re.fullmatch(r'AKIA[A-Z0-9]{16}', parts[0]) and len(parts[1]) == 40:
            found = (parts[0], parts[1])
    if not found:
        raise SystemExit('key set 2 not found')
    return {'accessKey': found[0], 'secretKey': found[1]}


def revision():
    return must('settings.get')['metadata']['observedRevision']


def patch(body):
    reply = cli('settings.patch', {'patch': body, 'expectedRevision': revision()})
    if not reply['ok']:
        raise SystemExit('settings.patch refused: %s %s' % (reply['error'].get('code'), str(reply['error'].get('message'))[:300]))


def png(path, label, hue):
    image = Image.new('RGB', (640, 360))
    for y in range(360):
        for x in range(640):
            image.putpixel((x, y), ((30 + x * 180 // 640 + hue) % 256, 60 + y * 150 // 360, 150 - x * 80 // 640))
    ImageDraw.Draw(image).text((24, 20), label, fill=(255, 255, 255))
    image.save(path)


def upload(paths, label):
    accepted = until(lambda: (lambda r: r if r['ok'] or r['error'].get('code') != 'initializing' else None)(cli('upload.files', {'paths': [str(p) for p in paths], 'profileId': state()['profile']})), 20, 0.5)
    if not accepted or not accepted['ok']:
        raise SystemExit('upload.files refused: %s' % json.dumps(accepted)[:300])
    operation = accepted['result']['operationId']
    until(lambda: cli('operation.inspect', {'id': operation})['result'].get('state') in ('completed', 'partial', 'failed'), 90)
    records = [r for r in cli('history.list', {'limit': 50})['result']['records'] if r['operationId'] == operation]
    detail = {}
    for record in records:
        d = must('history.detail', {'id': record['id']})
        detail[record['id']] = d
    say('upload', label, 'operation', operation[:8], 'files', len(records), [r['uploadStatus'] for r in records])
    return operation, records, detail


# --- expected texts, written here independently of put.gd (docs/automation: Markdown and HTML forms)

IMAGE_MIMES = ('image/png', 'image/jpeg', 'image/gif', 'image/webp', 'image/avif', 'image/bmp', 'image/svg+xml')


def md_escape(text):
    return ''.join('\\' + c if c in '\\`*_[]<>&!|~#' else c for c in text)


def expect(detail, fmt):
    link, name = detail['link'], detail['name']
    image = detail['mime'].lower() in IMAGE_MIMES and not detail.get('encrypted')
    if fmt == 'link':
        return link
    if fmt == 'markdown':
        return ('![' if image else '[') + md_escape(name) + '](' + link + ')'
    esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#39;')
    return '<img src="%s" alt="%s">' % (esc(link), esc(name)) if image else '<a href="%s">%s</a>' % (esc(link), esc(name))


def check_upload(label, paths, fmt, results):
    clip_put('sentinel-%s-%d' % (label, int(time.time())))
    time.sleep(0.5)
    before = clip_get()
    operation, records, detail = upload(paths, label)
    ranked = sorted(records, key=lambda r: detail[r['id']]['name'].endswith('.txt'))  # the request lists the PNG first
    wanted = '\n'.join(expect(detail[r['id']], fmt) for r in ranked)
    got = until(lambda: (lambda t: t if t != before else None)(clip_get()), 25, 0.5) or clip_get()
    ok = got == wanted
    entry = {'check': label, 'format': fmt, 'files': [detail[r['id']]['name'] for r in ranked], 'pass': ok, 'operation': operation,
             'clipboard': short(got), 'expected': short(wanted), 'ids': [r['id'] for r in ranked]}
    say('CHECK', label, 'PASS' if ok else 'FAIL', '\n   clipboard:', short(got).replace('\n', '\n              '))
    results.append(entry)
    return entry


def start():
    for folder in (RUN, RUN / 'cfg', RUN / 'data', RUN / 'state', RUN / 'cache', RUN / 'own', RUN / 'shots'):
        folder.mkdir(parents=True, exist_ok=True)
    os.chmod(RUN, 0o700)
    RT.mkdir(mode=0o700, exist_ok=True)
    if SOCKET.exists():
        raise SystemExit('a resident already owns %s' % SOCKET)
    (RT / 'putgd').mkdir(exist_ok=True)
    build = json.loads(subprocess.run([str(Path(args.build) / 'putgd-cli'), '--version-json'], capture_output=True, text=True).stdout)
    say('build', build.get('version'), build.get('gitCommit'))
    save(build=build, desktop=args.desktop, session={k: SESSION.get(k) for k in ('XDG_SESSION_TYPE', 'XDG_CURRENT_DESKTOP', 'WAYLAND_DISPLAY', 'DISPLAY')})
    process = subprocess.Popen([str(Path(args.build) / 'putgd'), '--background'], env=PRIVATE, stdin=subprocess.DEVNULL, stdout=open(RUN / 'resident.log', 'w'),
                               stderr=subprocess.STDOUT, start_new_session=True)
    save(pid=process.pid)
    if not until(lambda: SOCKET.exists(), 30):
        raise SystemExit('resident did not start')
    time.sleep(5)
    stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
    prefix = 'acceptance/f2180-%s-%s/' % (stamp, args.desktop)
    document = must('settings.get')['document']
    actions = {name: dict(action, shortcut='', **({'profileId': 's3-2180'} if 'profileId' in action else {})) for name, action in document['actions'].items()}  # no global shortcuts; every action routes here
    profile = {'id': 's3-2180', 'label': 'Acceptance S3', 'provider': 's3', 'credentials': {'mode': 'session', 'reference': None},
               'settings': {'endpoint': 'https://s3.us-east-2.amazonaws.com', 'bucket': 'put.gd', 'region': 'us-east-2', 'objectPrefix': prefix, 'storageClass': 'STANDARD',
                            'aclMode': 'omit', 'addressing': 'path', 'linkMode': 'presigned', 'linkValidityDays': 1, 'publicUrlBase': None,
                            'connectTimeoutMs': 5000, 'requestTimeoutMs': 60000, 'lowSpeedBytesPerSecond': 1, 'lowSpeedTimeSeconds': 30}}
    patch({'profiles': [profile], 'preferences': {'notifications': False} if args.before else {'notifications': False, 'linkFormat': 'link'}, 'archive': {'keepUploads': True, 'root': str(RUN / 'archive')}})
    patch({'actions': actions})
    time.sleep(3)
    reply = sock_call('setup.storeCredentials', {'profileId': 's3-2180', 'expectedRevision': revision(), 'credentials': credentials()})
    if not reply['ok']:
        raise SystemExit('storeCredentials: %s' % reply['error'].get('code'))
    setup = reply['result'].get('setupId')
    stateName = until(lambda: (lambda s: s if s in ('completed', 'failed') else None)((sock_call('setup.inspect', {'id': setup}).get('result') or {}).get('state')), 30, 0.2) if setup else None
    say('credentials', stateName)
    save(profile='s3-2180', prefix=prefix)
    say('resident pid', process.pid, 'prefix', prefix)


def uploads():
    st = state()
    own = RUN / 'own'
    png(own / 'f2180-one.png', 'put.gd #2180 synthetic one', 0)
    png(own / 'f2180-two.png', 'put.gd #2180 synthetic two', 40)
    png(own / 'f2180-three.png', 'put.gd #2180 synthetic three', 80)
    png(own / 'f2180-four.png', 'put.gd #2180 synthetic four', 120)
    (own / 'f2180-note.txt').write_text('put.gd #2180 synthetic note\n')
    results = []
    patch({'preferences': {'linkFormat': 'markdown'}})
    time.sleep(1)
    must('settings.get')
    say('linkFormat now', must('settings.get')['document']['preferences'].get('linkFormat'))
    check_upload('2-markdown-one-png', [own / 'f2180-one.png'], 'markdown', results)
    batch = check_upload('3-markdown-png-and-txt', [own / 'f2180-two.png', own / 'f2180-note.txt'], 'markdown', results)
    save(batchIds=batch['ids'], batchOperation=batch['operation'])
    patch({'preferences': {'linkFormat': 'html'}})
    time.sleep(1)
    check_upload('4a-html-one-png', [own / 'f2180-three.png'], 'html', results)
    patch({'preferences': {'linkFormat': 'link'}})
    time.sleep(1)
    last = check_upload('4b-link-one-png', [own / 'f2180-four.png'], 'link', results)
    save(singleId=results[0]['ids'][0], linkId=last['ids'][0], results=[{k: v for k, v in r.items()} for r in results])
    (RUN / 'shots/results-uploads.json').write_text(json.dumps(results, indent=1))
    say('uploads:', ', '.join('%s %s' % (r['check'], 'PASS' if r['pass'] else 'FAIL') for r in results))


def history():
    st = state()
    results = []
    # 5a: the batch row (png + txt), selected, copySelectedMarkdown
    must('ui.show', {'view': 'history'})
    time.sleep(2)
    ids = st['batchIds']
    must('ui.history', {'action': 'select', 'ids': ids})
    time.sleep(1.5)
    snap = must('ui.history', {'action': 'inspect'})
    say('selection actions', snap.get('selectionActions'), 'eligibleLinkIds', len(snap.get('eligibleLinkIds') or []))
    clip_put('sentinel-5a')
    time.sleep(0.5)
    before = clip_get()
    reply = cli('ui.history', {'action': 'copySelectedMarkdown'})
    say('copySelectedMarkdown', reply['ok'], reply['error'].get('code'))
    details = {i: must('history.detail', {'id': i}) for i in ids}
    ranked = sorted(ids, key=lambda i: details[i]['name'].endswith('.txt'))
    wanted = '\n'.join(expect(details[i], 'markdown') for i in ranked)
    got = until(lambda: (lambda t: t if t != before else None)(clip_get()), 20, 0.5) or clip_get()
    ok = sorted(got.split('\n')) == sorted(wanted.split('\n')) and len(got.split('\n')) == 2
    results.append({'check': '5a-batch-row-copySelectedMarkdown', 'pass': ok, 'clipboard': short(got), 'expected': short(wanted), 'lines': len(got.split('\n')),
                    'order': [('png' if '![' in l else 'txt') for l in got.split('\n')]})
    say('CHECK 5a', 'PASS' if ok else 'FAIL', '(two lines, one per file of the batch row)', '\n   clipboard:', short(got).replace('\n', '\n              '))
    # 5e: two rows (the single-PNG row and the batch row): Copy as Markdown lists them in the row order Copy links uses
    two = [st['singleId']] + ids
    must('ui.history', {'action': 'select', 'ids': two})
    time.sleep(1.5)
    snap = must('ui.history', {'action': 'inspect'})
    say('two-row selection actions', snap.get('selectionActions'))
    details.update({i: must('history.detail', {'id': i}) for i in two})
    clip_put('sentinel-5e-links')
    time.sleep(0.4)
    before_links = clip_get()
    r5 = cli('ui.history', {'action': 'copySelectedLinks'})
    bare = until(lambda: (lambda t: t if t != before_links else None)(clip_get()), 20, 0.5) or clip_get()
    clip_put('sentinel-5e-md')
    time.sleep(0.4)
    before_md = clip_get()
    r6 = cli('ui.history', {'action': 'copySelectedMarkdown'})
    got2 = until(lambda: (lambda t: t if t != before_md else None)(clip_get()), 20, 0.5) or clip_get()
    by_link = {details[i]['link']: i for i in two}
    in_order = '\n'.join(expect(details[by_link[url]], 'markdown') for url in bare.split('\n') if url in by_link)
    ok2 = r5['ok'] and r6['ok'] and got2 == in_order and len(got2.split('\n')) == 3
    results.append({'check': '5e-two-rows-copySelectedMarkdown', 'pass': ok2, 'clipboard': short(got2), 'expected': short(in_order), 'lines': len(got2.split('\n'))})
    say('CHECK 5e', 'PASS' if ok2 else 'FAIL', '\n   clipboard:', short(got2).replace('\n', '\n              '))
    # 5c: history.copyLink with each format on the single png row, CLI side
    one = st['singleId']
    d = must('history.detail', {'id': one})
    for fmt in ('markdown', 'html', 'link'):
        clip_put('sentinel-5c-' + fmt)
        time.sleep(0.4)
        before = clip_get()
        reply = cli('history.copyLink', {'id': one, 'format': fmt})
        got = until(lambda: (lambda t: t if t != before else None)(clip_get()), 20, 0.5) or clip_get()
        ok = got == expect(d, fmt)
        results.append({'check': '5c-history.copyLink-' + fmt, 'pass': ok, 'clipboard': short(got), 'expected': short(expect(d, fmt))})
        say('CHECK 5c', fmt, 'PASS' if ok else 'FAIL', short(got))
    # history.copyLinks on the batch
    clip_put('sentinel-5d')
    time.sleep(0.4)
    before = clip_get()
    cli('history.copyLinks', {'ids': ranked, 'format': 'markdown'})
    got = until(lambda: (lambda t: t if t != before else None)(clip_get()), 20, 0.5) or clip_get()
    results.append({'check': '5d-history.copyLinks-markdown', 'pass': got == wanted, 'clipboard': short(got), 'expected': short(wanted)})
    say('CHECK 5d', 'PASS' if got == wanted else 'FAIL', '\n   clipboard:', short(got).replace('\n', '\n              '))
    (RUN / 'shots/results-history.json').write_text(json.dumps(results, indent=1))


def cleanup():
    st = state()
    ids = []
    for r in cli('history.list', {'limit': 100})['result'].get('records', []):
        if r.get('remoteStatus') not in ('removed',) and r.get('uploadStatus') == 'uploaded':
            ids.append(r['id'])
    if ids:
        prepared = cli('delete.prepare', {'ids': ids})
        if prepared['ok']:
            cli('delete.confirm', {'ids': ids, 'acknowledgement': prepared['result']['acknowledgement']})
            until(lambda: all(cli('history.detail', {'id': i})['result'].get('remoteStatus') == 'removed' for i in ids), 90, 1)
            say('deleted through put.gd:', len(ids), [cli('history.detail', {'id': i})['result'].get('remoteStatus') for i in ids])
        else:
            say('delete.prepare refused', prepared['error'])
    save(deleted=len(ids))


def one():
    """One PNG upload and its History row, for the before pictures (a build without Link format)."""
    own = RUN / 'own'
    png(own / 'f2180-one.png', 'put.gd #2180 synthetic one', 0)
    operation, records, detail = upload([own / 'f2180-one.png'], 'before-one-png')
    save(singleId=records[0]['id'])


def notify():
    """Check 3: upload one PNG with linkFormat markdown and notifications ON; record the Notify calls on the session bus (dbus-monitor) and frames of the popup."""
    sys.path.insert(0, str(Path(__file__).parent))
    import rfb
    own = RUN / 'own'
    png(own / 'f2180-notice.png', 'put.gd #2180 synthetic notice', 100)
    fmt = args.format
    patch({'preferences': {'linkFormat': fmt, 'notifications': True}})
    time.sleep(1.5)
    log = RUN / 'shots/notify-monitor.log'
    monitor = subprocess.Popen(['dbus-monitor', '--session', "interface='org.freedesktop.Notifications',member='Notify'"], env=SESSION, stdout=open(log, 'w'), stderr=subprocess.STDOUT)
    time.sleep(1)
    clip_put('sentinel-notify')
    time.sleep(0.4)
    before = clip_get()
    accepted = cli('upload.files', {'paths': [str(own / 'f2180-notice.png')], 'profileId': state()['profile']})
    if not accepted['ok']:
        monitor.terminate()
        raise SystemExit('upload.files refused: %s' % json.dumps(accepted)[:300])
    operation = accepted['result']['operationId']
    frames = []
    end = time.monotonic() + 14
    i = 0
    while time.monotonic() < end:
        try:
            client = rfb.RFB(5901)
            path = RUN / ('shots/notify-%02d.png' % i)
            client.screenshot(str(path))
            client.close()
            frames.append(path.name)
        except Exception as error:
            say('frame failed', error)
        i += 1
        time.sleep(0.5)
    monitor.terminate()
    monitor.wait(10)
    got = clip_get()
    text = log.read_text(errors='replace')
    strings = re.findall(r'string "([^"]*)"', text)
    say('notify strings (short)', [short(x)[:140] for x in strings])
    records = [r for r in cli('history.list', {'limit': 50})['result']['records'] if r['operationId'] == operation]
    d = must('history.detail', {'id': records[0]['id']})
    ok_clip = got == expect(d, fmt)
    ok_note = any(('Link copied as ' + ('Markdown' if fmt == 'markdown' else 'HTML') + '.') in x for x in strings)
    say('CHECK 3-notification', 'PASS' if ok_clip and ok_note else 'FAIL', 'clipboard ok' if ok_clip else 'clipboard BAD', 'notice ok' if ok_note else 'notice BAD')
    rows = json.loads((RUN / 'shots/results-ui.json').read_text()) if (RUN / 'shots/results-ui.json').exists() else []
    rows.append({'check': '3-notification-' + fmt, 'pass': bool(ok_clip and ok_note), 'strings': [short(x)[:200] for x in strings], 'clipboard': short(got), 'frames': frames})
    (RUN / 'shots/results-ui.json').write_text(json.dumps(rows, indent=1))
    patch({'preferences': {'notifications': False}})
    save(noticeId=records[0]['id'])


def clipsentinel():
    say('sentinel set', clip_put('sentinel-real-ui-%d' % int(time.time())))


def clipcheck():
    """What a real click on a History menu item copied, against what the format must write for that row."""
    st = state()
    key, _, index = args.row.partition(':')
    rowid = st[key][int(index)] if index else st[key]
    d = must('history.detail', {'id': rowid})
    wanted = expect(d, args.format)
    got = clip_get()
    ok = got == wanted
    say('CHECK', args.label, 'PASS' if ok else 'FAIL', '\n   clipboard:', short(got))
    path = RUN / 'shots/results-ui.json'
    rows = json.loads(path.read_text()) if path.exists() else []
    rows.append({'check': args.label, 'format': args.format, 'pass': ok, 'clipboard': short(got), 'expected': short(wanted)})
    path.write_text(json.dumps(rows, indent=1))


{'start': start, 'one': one, 'clipcheck': clipcheck, 'clipsentinel': clipsentinel, 'uploads': uploads, 'history': history, 'cleanup': cleanup, 'notify': notify}[args.stage]()
