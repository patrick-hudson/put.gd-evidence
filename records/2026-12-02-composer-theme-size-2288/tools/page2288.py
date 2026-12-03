#!/usr/bin/env python3
"""#2288 PR pictures: the Share as one page composer beside History, on a Wayland desktop (k72 Plasma, f44 GNOME).

Run on the desktop's own host while holding its desktop lock. It starts a PRIVATE resident of the build under test
(its own XDG folders and runtime folder, session credentials only, nothing of the desktop user's configuration or
keyring), drives it through putgd-cli as an agent would, and takes frames from the host's loopback wall VNC.
Each window is cropped by comparing a frame with it open and one with it closed, so no window geometry is needed.

  python3 page2288.py --build DIR --run DIR --phase before|after --desktop KDE|GNOME --vnc PORT

The destination is the restricted Backblaze B2 test bucket (testphputgd), under a run-only prefix. Its key is read
from ~/Documents/creds.txt inside this process only: never printed, logged or written. The items are synthetic
pictures drawn here; two of them are uploaded twice under the same name, as in the report, so the second copies
are stored under a UUID-suffixed name. Everything uploaded is deleted through put.gd at the end.
"""
import argparse
import json
import os
import re
import signal
import stat
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rfb import RFB  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('--build', required=True)
parser.add_argument('--run', required=True)
parser.add_argument('--phase', choices=('before', 'after'), required=True)
parser.add_argument('--desktop', choices=('KDE', 'GNOME'), required=True)
parser.add_argument('--vnc', type=int, required=True)
options = parser.parse_args()

HOME = Path.home()
BUILD = Path(options.build)
R = Path(options.run).resolve()
SHOTS = R / 'shots'
UID = os.getuid()
RT = Path('/run/user/%d/pg2288-%s' % (UID, options.phase))
SOCK = RT / 'putgd/session.sock'
for folder in (R, SHOTS, R / 'cfg', R / 'data', R / 'state', R / 'cache', R / 'own', R / 'own2'):
    folder.mkdir(parents=True, exist_ok=True)
os.chmod(R, 0o700)
RT.mkdir(mode=0o700, exist_ok=True)
ENV = dict(os.environ, WAYLAND_DISPLAY='/run/user/%d/wayland-0' % UID, QT_QPA_PLATFORM='wayland', XDG_SESSION_TYPE='wayland',
           XDG_CURRENT_DESKTOP=options.desktop, DBUS_SESSION_BUS_ADDRESS='unix:path=/run/user/%d/bus' % UID,
           XDG_CONFIG_HOME=str(R / 'cfg'), XDG_DATA_HOME=str(R / 'data'), XDG_STATE_HOME=str(R / 'state'),
           XDG_CACHE_HOME=str(R / 'cache'), XDG_RUNTIME_DIR=str(RT))
ENV.pop('DISPLAY', None)
log = open(R / 'page2288.log', 'a')
BUCKET = 'testphputgd'
PREFIX = 'acceptance/pages-2288-%s-%s-%s/' % (options.desktop.lower(), options.phase, time.strftime('%Y%m%d%H%M%S'))
secrets = ()
procs = {}


def say(*parts):
    text = ' '.join(str(p) for p in parts)
    for secret in secrets:
        if secret:
            text = text.replace(secret, '[removed]')
    print(text, flush=True)
    print(text, file=log, flush=True)


def b2_key():
    """The restricted B2 key, read in this process only. Never printed."""
    path = HOME / 'Documents/creds.txt'
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), encoding='utf8') as f:
        info = os.fstat(f.fileno())
        assert stat.S_ISREG(info.st_mode) and info.st_uid == UID and not info.st_mode & 0o077
        lines = f.read().splitlines()
    i = max(i for i, line in enumerate(lines) if line.strip() == 'B2 bucket-scoped (testphputgd, no ListBuckets)')
    labels = ('B2 keyID:', 'B2 applicationKey:', 'B2 bucket:')
    fields = [line.strip().removeprefix(label).strip() for line, label in zip(lines[i + 1:i + 4], labels) if line.strip().startswith(label)]
    assert len(fields) == 3 and fields[2] == BUCKET and all(re.fullmatch('[A-Za-z0-9+/=_-]+', x) for x in fields[:2])
    return fields[0], fields[1]


def cli(method, params=None, timeout=130):
    out = subprocess.run([str(BUILD / 'putgd-cli'), '--params-stdin', method], input=json.dumps(params or {}), capture_output=True, text=True, env=ENV, timeout=timeout)
    try:
        return json.loads(out.stdout)
    except ValueError:
        return {'ok': False, 'error': {'code': 'no_reply', 'message': (out.stdout + out.stderr)[:200]}, 'result': {}}


def socket_call(method, params):
    import socket
    import uuid
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as channel:
        channel.settimeout(15)
        channel.connect(str(SOCK))
        request = dict(schemaVersion=1, requestId=str(uuid.uuid4()), session=str(SOCK), method=method, params=params)
        channel.sendall(json.dumps(request).encode() + b'\n')
        with channel.makefile('rb') as stream:
            reply = json.loads(stream.readline(65536))
    return reply


def until(check, seconds=30, step=0.3):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        value = check()
        if value:
            return value
        time.sleep(step)
    return None


def frame(name):
    path = SHOTS / ('frame-%s.png' % name)
    wall = RFB(options.vnc)
    try:
        wall.pointer(wall.width - 2, wall.height // 2)  # the pointer off put.gd's windows
        time.sleep(0.6)
        wall.screenshot(str(path))
    finally:
        wall.close()
    return path


def window_box(with_window, without_window):
    """The window: what differs between the two frames, by rows and columns where most of the difference is."""
    a, b = Image.open(with_window).convert('RGB'), Image.open(without_window).convert('RGB')
    mask = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 24 else 0)
    w, h = mask.size
    pixels = mask.load()
    cols = [sum(1 for y in range(0, h, 2) if pixels[x, y]) for x in range(w)]
    rows = [sum(1 for x in range(0, w, 2) if pixels[x, y]) for y in range(h)]
    keep_c = [x for x, n in enumerate(cols) if n > max(cols) * 0.25]
    keep_r = [y for y, n in enumerate(rows) if n > max(rows) * 0.25]
    if not keep_c or not keep_r:
        return None
    return (keep_c[0], keep_r[0], keep_c[-1] + 1, keep_r[-1] + 1)


def settings():
    return cli('settings.get')['result']


def patch(**fields):
    reply = cli('settings.patch', {'patch': fields, 'expectedRevision': settings()['metadata']['observedRevision']})
    if not reply['ok']:
        say('settings.patch', reply['error'].get('code'), reply['error'].get('message'))
    return reply


def setup(method, profile, **extra):
    params = dict(profileId=profile, expectedRevision=settings()['metadata']['observedRevision'], **extra)
    reply = socket_call(method, params) if method.startswith('setup.store') else cli(method, params)
    if not reply['ok']:
        return {'state': 'refused', 'error': reply['error']}
    setup_id = reply['result']['setupId']
    return until(lambda: (lambda r: r if r.get('state') not in (None, 'running') else None)(cli('setup.inspect', {'id': setup_id})['result']), 120, 0.5) or {'state': 'timeout'}


def picture(path, title, hue):
    """A synthetic photo-like picture: a gradient and a few shapes, nothing of anyone's screen."""
    image = Image.new('RGB', (1600, 1000), hue)
    draw = ImageDraw.Draw(image)
    for i in range(0, 1000, 8):
        shade = tuple(max(0, min(255, c - i // 8)) for c in hue)
        draw.rectangle([0, i, 1600, i + 8], fill=shade)
    draw.ellipse([980, 160, 1360, 540], fill=(236, 220, 180))
    draw.polygon([(0, 1000), (520, 520), (980, 1000)], fill=(40, 46, 52))
    draw.polygon([(600, 1000), (1100, 600), (1600, 1000)], fill=(30, 34, 40))
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 64)
    except OSError:
        font = ImageFont.load_default()
    draw.text((60, 60), title, fill=(250, 250, 250), font=font)
    image.save(path, 'JPEG', quality=88)
    return path


ITEMS = [('image-100.jpg', (120, 140, 170)), ('image-1000.jpg', (170, 120, 90)), ('image-1001.jpg', (90, 150, 110)), ('image-1002.jpg', (150, 150, 160))]


def upload(path):
    accepted = until(lambda: (lambda r: r if r['ok'] or r['error'].get('code') != 'initializing' else None)(cli('upload.files', {'paths': [str(path)], 'profileId': 'team-bucket'})), 30, 0.5)
    assert accepted and accepted['ok'], accepted
    operation = accepted['result']['operationId']
    until(lambda: cli('operation.inspect', {'id': operation})['result'].get('state') in ('completed', 'partial', 'failed'), 120)
    record = next(entry for entry in cli('history.list', {'limit': 40})['result']['records'] if entry['operationId'] == operation)
    detail = cli('history.detail', {'id': record['id']})['result']
    say('uploaded', path.name, record['uploadStatus'], 'stored as', detail.get('candidate') or (detail.get('operation') or {}).get('candidate'))
    return record


def start():
    version = json.loads(subprocess.run([str(BUILD / 'putgd-cli'), '--version-json'], capture_output=True, text=True).stdout)
    (SHOTS / ('build-%s.json' % options.phase)).write_text(json.dumps(version, indent=1))
    say('build', version.get('version'), version.get('gitCommit'))
    (RT / 'putgd').mkdir(exist_ok=True)
    SOCK.unlink(missing_ok=True)
    procs['resident'] = subprocess.Popen([str(BUILD / 'putgd'), '--background'], env=ENV, stdout=open(R / 'resident.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True)
    assert until(lambda: SOCK.exists(), 30), 'resident did not start'
    time.sleep(4)


def destinations():
    document = settings()['document']
    actions = {name: dict(action, shortcut='') for name, action in document['actions'].items()}  # no global shortcuts from a private resident
    common = dict(apiUrl='https://api.backblazeb2.com', bucket=BUCKET, linkMode='public', linkValidityDays=7, publicUrlBase=None, connectTimeoutMs=10000, requestTimeoutMs=600000)
    team = dict(id='team-bucket', label='Team bucket', provider='backblaze-b2', credentials=dict(mode='session', reference=None), settings=dict(common, objectPrefix=PREFIX))
    reply = patch(profiles=[team], actions=actions, archive=dict(document.get('archive', {}), keepUploads=True),
                  captureDefaults=dict(document.get('captureDefaults', {}), destination='upload', profileId='team-bucket', publicationMode='default'),
                  preferences=dict(document.get('preferences', {}), notifications=False, launchAtLogin=False, unlockCredentialsAtStartup=False,
                                   appearance=dict((document.get('preferences', {}).get('appearance') or {'accent': None, 'overrides': {'dark': {}, 'light': {}}}), theme='dark')))
    assert reply['ok'], 'destinations'
    stored = setup('setup.storeCredentials', 'team-bucket', credentials=dict(accessKey=secrets[0], secretKey=secrets[1]))
    say('credentials', stored.get('state'))
    tested = setup('setup.testDestination', 'team-bucket')
    say('test', tested.get('state'), (tested.get('error') or {}).get('code'))


def cleanup():
    say('cleanup')
    ids = [record['id'] for record in cli('history.list', {'limit': 60})['result'].get('records', []) if record.get('uploadStatus') == 'uploaded']
    if ids:
        prepared = cli('delete.prepare', {'ids': ids})
        if prepared['ok']:
            confirmed = cli('delete.confirm', {'ids': ids, 'acknowledgement': prepared['result']['acknowledgement']})
            say('delete.confirm', confirmed['ok'], confirmed['error'].get('code'))
            until(lambda: all(cli('history.detail', {'id': i})['result'].get('remoteStatus') in ('removed', 'deleted') for i in ids), 120, 1.0)
        else:
            say('delete.prepare', prepared['error'].get('code'))
    cli('page.draft', {'action': 'discard'})
    patch(profiles=[], captureDefaults=dict(destination='local', profileId=None, publicationMode='default'))
    cli('ui.quit')
    time.sleep(2)
    process = procs.get('resident')
    if process and process.poll() is None:
        process.send_signal(signal.SIGTERM)
        try:
            process.wait(8)
        except subprocess.TimeoutExpired:
            process.kill()
    for leftover in (SOCK,):
        leftover.unlink(missing_ok=True)
    for folder in (RT / 'putgd', RT):
        try:
            folder.rmdir()
        except OSError:
            pass
    files = [str(p) for p in R.rglob('*') if p.is_file() and not p.is_symlink()]
    if files and secrets:
        found = subprocess.run(['grep', '-alF', '-f', '-', '--', *files], input=('\n'.join(secrets) + '\n').encode(), capture_output=True)
        matches = found.stdout.decode().splitlines()
        for name in matches:
            Path(name).unlink()
        say('secret file audit: scanned', len(files), 'files, removed', len(matches))


def run():
    destinations()
    records = [upload(picture(R / 'own' / name, name, hue)) for name, hue in ITEMS]
    # The same two names again: the destination already has them, so put.gd stores these under NAME-<UUID>.jpg.
    records += [upload(picture(R / 'own2' / name, name + ' (2)', tuple(255 - c for c in hue))) for name, hue in ITEMS[:2]]
    empty = frame('0-empty')
    cli('ui.show', {'view': 'history'})
    until(lambda: cli('ui.snapshot')['result'].get('diagnostics', {}).get('ui', {}).get('pid'), 30)
    time.sleep(3)
    cli('ui.history', {'action': 'select', 'ids': [r['id'] for r in records]})
    time.sleep(2)
    history = frame('1-history')
    opened = cli('ui.history', {'action': 'sharePage'})
    say('sharePage', opened['ok'], opened['error'].get('code'))
    until(lambda: cli('ui.page', {'action': 'inspect'})['result'].get('open'), 30)
    time.sleep(4)
    both = frame('2-composer')
    state = cli('ui.page', {'action': 'inspect'})['result']
    (SHOTS / 'composer-state.json').write_text(json.dumps({k: state.get(k) for k in ('rows', 'window', 'destination', 'total', 'shareEnabled', 'blocking', 'notes')}, indent=1))
    say('composer', state.get('window'), [r.get('name') for r in state.get('rows', [])])
    cli('ui.page', {'action': 'close'})
    time.sleep(2)
    history_after = frame('3-history-again')
    composer_box = window_box(both, history_after)
    history_box = window_box(history_after, empty)
    say('boxes', 'composer', composer_box, 'history', history_box)
    Image.open(both).crop(composer_box).save(SHOTS / 'composer.png')
    Image.open(history_after).crop(history_box).save(SHOTS / 'history.png')


try:
    secrets = b2_key()
    start()
    run()
finally:
    try:
        cleanup()
    finally:
        secrets = ()
