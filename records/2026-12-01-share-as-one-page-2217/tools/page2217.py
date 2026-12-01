#!/usr/bin/env python3
"""#2179 Share as one page (#2217): the PR picture set on an X11 desktop (written for m74, Cinnamon).

Run on the desktop's own host while holding its desktop lock. It starts a PRIVATE resident of the build
under test (its own XDG folders and runtime folder, session credentials only, nothing of the desktop
user's configuration or keyring), drives it through putgd-cli and the session socket as an agent would,
and captures put.gd's own windows with ImageMagick `import`, cropped to each window.

  python3 page2217.py --build DIR --run DIR --phase before|after

  --build   folder with putgd and putgd-cli: /usr/bin for the installed package, or an extracted
            AppImage's usr/bin for the nightly "before" picture
  --run     a new, empty private folder for this run (configuration, data, shots)
  --phase   before: only picture 01 (History with several items selected, on nightly);
            after: every picture of the build under test

The destination is the restricted Backblaze B2 test bucket (testphputgd), under a run-only prefix. Its
key is read from ~/Documents/creds.txt inside this process only: never printed, logged or written. All
items are synthetic pictures drawn here. Pages and items are deleted from the bucket at the end, the
destinations removed, and the run folder scanned for the key.

Needs xdotool, ImageMagick, python3-pil and firefox. Links open in Firefox with throwaway profiles
started by this script; the desktop's own mimeapps.list and browser profile are never used.
"""
import argparse
import json
import os
import re
import signal
import socket
import stat
import subprocess
import sys
import time
import uuid
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('--build', required=True)
parser.add_argument('--run', required=True)
parser.add_argument('--phase', choices=('before', 'after'), required=True)
parser.add_argument('--rehearse', action='store_true', help='no desktop: offscreen resident, no shots or browser; links are fetched over HTTP instead')
options = parser.parse_args()

HOME = Path.home()
BUILD = Path(options.build)
R = Path(options.run).resolve()
SHOTS = R / 'shots'
UID = os.getuid()
RT = Path('/run/user/%d/pg2217-%s' % (UID, options.phase))
SOCK = RT / 'putgd/session.sock'
for folder in (R, SHOTS, R / 'cfg', R / 'data', R / 'state', R / 'cache', R / 'own', R / 'ff-desktop', R / 'ff-phone', R / 'ff-encrypted'):
    folder.mkdir(parents=True, exist_ok=True)
os.chmod(R, 0o700)
RT.mkdir(mode=0o700, exist_ok=True)
ENV = dict(os.environ, DISPLAY=':0', XAUTHORITY=str(HOME / '.Xauthority'), DBUS_SESSION_BUS_ADDRESS='unix:path=/run/user/%d/bus' % UID,
           XDG_SESSION_TYPE='x11', XDG_CURRENT_DESKTOP='X-Cinnamon', XDG_CONFIG_HOME=str(R / 'cfg'), XDG_DATA_HOME=str(R / 'data'),
           XDG_STATE_HOME=str(R / 'state'), XDG_CACHE_HOME=str(R / 'cache'), XDG_RUNTIME_DIR=str(RT))
XENV = dict(os.environ, DISPLAY=':0', XAUTHORITY=str(HOME / '.Xauthority'))
if options.rehearse:
    ENV = {k: v for k, v in ENV.items() if k not in ('DISPLAY', 'XAUTHORITY', 'DBUS_SESSION_BUS_ADDRESS', 'XDG_SESSION_TYPE', 'XDG_CURRENT_DESKTOP')}
    ENV['QT_QPA_PLATFORM'] = 'offscreen'
log = open(R / 'page2217.log', 'a')
BUCKET = 'testphputgd'
STAMP = time.strftime('%Y%m%d%H%M%S')
PREFIX = 'acceptance/pages-2217-%s-%s/' % (options.phase, STAMP)
PASSPHRASE = 'synthetic river lantern 2217'  # a made-up passphrase for this run's synthetic page; it protects nothing else
secrets = ()


def say(*parts):
    text = ' '.join(str(p) for p in parts)
    for secret in secrets:
        if secret:
            text = text.replace(secret, '[removed]')
    print(text, flush=True)
    print(text, file=log, flush=True)


def b2_key():
    """The restricted B2 key set, read in this process only. Never printed."""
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
    """Methods putgd-cli refuses to carry (credentials, passphrases) go over the session socket, as Settings sends them."""
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as channel:
        channel.settimeout(15)
        channel.connect(str(SOCK))
        request = dict(schemaVersion=1, requestId=str(uuid.uuid4()), session=str(SOCK), method=method, params=params)
        channel.sendall(json.dumps(request).encode() + b'\n')
        with channel.makefile('rb') as stream:
            reply = json.loads(stream.readline(65536))
    assert reply['requestId'] == request['requestId']
    return reply


def x(*args):
    return subprocess.run(list(args), capture_output=True, text=True, env=XENV).stdout.strip()


def until(check, seconds=30, step=0.3):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        value = check()
        if value:
            return value
        time.sleep(step)
    return None


def geometry(window):
    values = dict(line.split('=') for line in x('xdotool', 'getwindowgeometry', '--shell', window).splitlines() if '=' in line)
    try:
        return int(values['X']), int(values['Y']), int(values['WIDTH']), int(values['HEIGHT'])
    except (KeyError, ValueError):
        return None


def window(name=None, pid=None):
    """The largest visible window with this title (and process), or of this process."""
    if options.rehearse:
        return 'rehearsal'
    command = ['xdotool', 'search', '--onlyvisible'] + (['--all'] if name and pid else [])
    if pid:
        command += ['--pid', str(pid)]
    command += ['--name', name] if name else []
    ids = x(*command).split() if (name or pid) else []
    best, area = None, 0
    for candidate in ids:
        g = geometry(candidate)
        if g and g[2] * g[3] > area:
            best, area = candidate, g[2] * g[3]
    return best


def place(target, w, h, left=120, top=40):
    if options.rehearse:
        return
    x('xdotool', 'windowsize', target, str(w), str(h))
    x('xdotool', 'windowmove', target, str(left), str(top))
    x('xdotool', 'windowactivate', target)
    time.sleep(1.2)


def danger_button(path):
    """The centre of the outlined danger button (Delete from destination…) in the inspector, the right 40% of a History capture."""
    image = Image.open(path).convert('RGB')
    pixels = image.load()
    xs, ys = [], []
    for yy in range(int(image.height * 0.8), image.height - 30):
        for xx in range(int(image.width * 0.7), image.width - 8):
            r, g, b = pixels[xx, yy]
            if r > 140 and g < 110 and b < 110 and r - g > 70:
                xs.append(xx)
                ys.append(yy)
    return ((min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2) if len(xs) > 40 else None


def park():
    x('xdotool', 'mousemove', '1900', '1060')


def shot(name, target):
    path = SHOTS / (name + '.png')
    if options.rehearse:
        say('would shoot', path.name)
        return path
    park()
    time.sleep(0.8)
    # The window's own pixels, by its id: the window manager's frame and shadow (which the geometry includes) and
    # anything around it stay out.
    subprocess.run(['import', '-window', target, str(path)], env=XENV)
    say('shot', path.name, Image.open(path).size)
    return path


def settings():
    return cli('settings.get')['result']


def revision():
    return settings()['metadata']['observedRevision']


def patch(**fields):
    reply = cli('settings.patch', {'patch': fields, 'expectedRevision': revision()})
    if not reply['ok']:
        say('settings.patch', reply['error'].get('code'), reply['error'].get('message'))
    return reply


def setup(method, profile, **extra):
    params = dict(profileId=profile, expectedRevision=revision(), **extra)
    reply = socket_call(method, params) if method.startswith('setup.store') else cli(method, params)
    if not reply['ok']:
        return {'state': 'refused', 'error': reply['error']}
    setup_id = reply['result']['setupId']
    return until(lambda: (lambda r: r if r.get('state') not in (None, 'running') else None)(cli('setup.inspect', {'id': setup_id})['result']), 120, 0.5) or {'state': 'timeout'}


# Synthetic items: plain pictures of a made-up dashboard, nothing of anyone's screen.
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'


def picture(path, title, lines, hue):
    image = Image.new('RGB', (1280, 800), (30, 32, 36))
    draw = ImageDraw.Draw(image)
    try:
        big, small = ImageFont.truetype(FONT, 40), ImageFont.truetype(FONT, 26)
    except OSError:
        big = small = ImageFont.load_default()
    draw.rectangle([0, 0, 1280, 88], fill=(44, 47, 53))
    draw.text((40, 22), title, fill=(236, 236, 236), font=big)
    for n, line in enumerate(lines):
        y = 150 + n * 120
        draw.rounded_rectangle([40, y, 1240, y + 92], radius=12, fill=(44, 47, 53), outline=hue, width=3)
        draw.text((72, y + 30), line, fill=(214, 214, 214), font=small)
    image.save(path)
    return path


ITEMS = [
    ('settings-destinations.png', 'Settings → Destinations', ['Add destination', 'Team bucket · Backblaze B2', 'Project archive · Backblaze B2'], (215, 165, 60)),
    ('add-destination.png', 'Add a destination', ['Type: Backblaze B2', 'Bucket: team-screenshots', 'Link: public'], (90, 160, 220)),
    ('test-upload.png', 'Test upload and link', ['Uploading a test file…', 'Opening its link…', 'Passed'], (90, 190, 120)),
    ('share-from-history.png', 'History', ['Select the pictures for the guide', 'Share as one page', 'Copy the page link'], (200, 110, 160)),
]


def upload(path, profile):
    accepted = until(lambda: (lambda r: r if r['ok'] or r['error'].get('code') != 'initializing' else None)(cli('upload.files', {'paths': [str(path)], 'profileId': profile})), 30, 0.5)
    assert accepted and accepted['ok'], accepted
    operation = accepted['result']['operationId']
    until(lambda: cli('operation.inspect', {'id': operation})['result'].get('state') in ('completed', 'partial', 'failed'), 120)
    record = next(entry for entry in cli('history.list', {'limit': 40})['result']['records'] if entry['operationId'] == operation)
    say('uploaded', path.name, record['uploadStatus'])
    return record


procs = {}
uploaded = []


def own_browsers():
    found = []
    for pid in x('pgrep', '-x', 'firefox').split() + x('pgrep', '-x', 'firefox-bin').split():
        try:
            # Only the browsers this run started: their command lines name this run's profile folders.
            if str(R) in Path('/proc/%s/cmdline' % pid).read_bytes().decode(errors='replace'):
                found.append(int(pid))
        except OSError:
            pass
    return found


def firefox(profile, url, headless_shot=None, size=None):
    if options.rehearse:
        import urllib.request
        with urllib.request.urlopen(url.split('#')[0], timeout=60) as reply:
            body = reply.read()
        say('fetched', reply.status, reply.headers.get('Content-Type'), len(body), 'bytes; the link carries a key fragment:', '#' in url)
        return None
    command = ['firefox', '--profile', str(profile), '--new-instance', '--no-remote']
    if headless_shot:
        command = ['firefox', '--headless', '--profile', str(profile), '--no-remote', '--screenshot', str(headless_shot), '--window-size', '%d,%d' % size, url]
        subprocess.run(command, env=XENV, capture_output=True, timeout=120)
        return None
    # First-run pages stay away: a throwaway profile with the welcome and privacy tabs off.
    (profile / 'user.js').write_text('user_pref("browser.startup.homepage_override.mstone", "ignore");\nuser_pref("datareporting.policy.dataSubmissionPolicyBypassNotification", true);\n'
                                     'user_pref("toolkit.telemetry.reportingpolicy.firstRun", false);\nuser_pref("browser.aboutwelcome.enabled", false);\n'
                                     'user_pref("trailhead.firstrun.didSeeAboutWelcome", true);\nuser_pref("browser.shell.checkDefaultBrowser", false);\n'
                                     'user_pref("signon.rememberSignons", false);\n')
    procs['firefox-' + profile.name] = subprocess.Popen(command + [url], env=XENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return until(lambda: window(name='Mozilla Firefox'), 60, 1.0)


def cleanup():
    say('cleanup')
    # Every object this run put in the bucket is deleted through put.gd, as a person would delete it.
    ids = [record['id'] for record in cli('history.list', {'limit': 60})['result'].get('records', []) if record.get('uploadStatus') == 'uploaded']
    if ids:
        prepared = cli('delete.prepare', {'ids': ids})
        if prepared['ok']:
            confirmed = cli('delete.confirm', {'ids': ids, 'acknowledgement': prepared['result']['acknowledgement']})
            say('delete.confirm', confirmed['ok'], confirmed['error'].get('code'))
            until(lambda: all(cli('history.detail', {'id': i})['result'].get('remoteStatus') in ('removed', 'deleted') for i in ids), 120, 1.0)
        else:
            say('delete.prepare', prepared['error'].get('code'), prepared['error'].get('message'))
    patch(profiles=[], captureDefaults=dict(destination='local', profileId=None, publicationMode='default'))
    cli('ui.quit')
    time.sleep(1.5)
    for name, process in procs.items():
        if process.poll() is None:
            process.send_signal(signal.SIGTERM)
            try:
                process.wait(8)
            except subprocess.TimeoutExpired:
                process.kill()
    for pid in own_browsers():
        os.kill(pid, signal.SIGTERM)
    for leftover in (SOCK, RT / 'dconf/user'):
        leftover.unlink(missing_ok=True)
    for folder in (RT / 'putgd', RT / 'dconf', RT):
        try:
            folder.rmdir()
        except OSError:
            pass
    # The key never reaches a file: any file of this run holding it is removed, and the count reported.
    files = [str(p) for p in R.rglob('*') if p.is_file() and not p.is_symlink()]
    if files and secrets:
        found = subprocess.run(['grep', '-alF', '-f', '-', '--', *files], input=('\n'.join(secrets) + '\n').encode(), capture_output=True)
        matches = found.stdout.decode().splitlines()
        for name in matches:
            Path(name).unlink()
        say('secret file audit: scanned', len(files), 'files, removed', len(matches))


def start():
    version = json.loads(subprocess.run([str(BUILD / 'putgd-cli'), '--version-json'], capture_output=True, text=True).stdout)
    (SHOTS / ('build-%s.json' % options.phase)).write_text(json.dumps(version, indent=1))
    say('build', version.get('version'), version.get('gitCommit'))
    (RT / 'putgd').mkdir(exist_ok=True)
    SOCK.unlink(missing_ok=True)
    command = [str(BUILD / 'putgd'), '--background']
    if options.rehearse:
        command = ['dbus-run-session', '--'] + command
    procs['resident'] = subprocess.Popen(command, env=ENV, stdout=open(R / ('resident-%s.log' % options.phase), 'w'), stderr=subprocess.STDOUT)
    assert until(lambda: SOCK.exists(), 30), 'resident did not start'
    time.sleep(4)  # the startup credential read


def destinations():
    """Team bucket (tested, the page's destination) and Project archive (never tested), both on the B2 test bucket."""
    document = settings()['document']
    actions = {name: dict(action, shortcut='') for name, action in document['actions'].items()}  # no global shortcuts from a private resident
    common = dict(apiUrl='https://api.backblazeb2.com', bucket=BUCKET, linkMode='public', linkValidityDays=7, publicUrlBase=None, connectTimeoutMs=10000, requestTimeoutMs=600000)
    team = dict(id='team-bucket', label='Team bucket', provider='backblaze-b2', credentials=dict(mode='session', reference=None), settings=dict(common, objectPrefix=PREFIX + 'team/'))
    archive = dict(id='project-archive', label='Project archive', provider='backblaze-b2', credentials=dict(mode='session', reference=None), settings=dict(common, objectPrefix=PREFIX + 'archive/'))
    keep = dict(document.get('archive', {}), keepUploads=True)
    reply = patch(profiles=[team, archive], actions=actions, archive=keep,
                  captureDefaults=dict(document.get('captureDefaults', {}), destination='upload', profileId='team-bucket', publicationMode='default'),
                  preferences=dict(document.get('preferences', {}), notifications=False, launchAtLogin=False, unlockCredentialsAtStartup=False,
                                   # One theme for the before and after pictures, whatever each build reads from the desktop.
                                   appearance=dict((document.get('preferences', {}).get('appearance') or {'accent': None, 'overrides': {'dark': {}, 'light': {}}}), theme='dark')))
    assert reply['ok'], 'destinations'
    for profile in ('team-bucket', 'project-archive'):
        stored = setup('setup.storeCredentials', profile, credentials=dict(accessKey=secrets[0], secretKey=secrets[1]))
        say('credentials', profile, stored.get('state'))
    tested = setup('setup.testDestination', 'team-bucket')
    say('Team bucket test', tested.get('state'), (tested.get('error') or {}).get('code'))
    return team


def items():
    records = []
    for name, title, lines, hue in ITEMS:
        records.append(upload(picture(R / 'own' / name, title, lines, hue), 'team-bucket'))
    uploaded.extend(records)
    return records


def history_window():
    cli('ui.show', {'view': 'history'})
    pid = until(lambda: cli('ui.snapshot')['result'].get('diagnostics', {}).get('ui', {}).get('pid'), 30)
    w = until(lambda: window(pid=pid), 30)
    assert w, 'no put.gd window'
    place(w, 1500, 900)
    return pid, until(lambda: window(pid=pid), 10)


def before():
    destinations()
    records = items()[:3]
    pid, w = history_window()
    cli('ui.history', {'action': 'select', 'ids': [r['id'] for r in records]})
    time.sleep(1.5)
    shot('01-before-history-selection', w)


def page_record(after_ids):
    """The page record a share made: the newest History record that is a page and wasn't there before."""
    def found():
        for record in cli('history.list', {'limit': 20})['result']['records']:
            if record['id'] not in after_ids and (record.get('page') or record.get('mime') == 'application/vnd.putgd.page') and record.get('uploadStatus') == 'uploaded':
                return record
        return None
    return until(found, 180, 2.0)


def after():
    destinations()
    records = items()
    by_name = {r['name']: r for r in records}
    steps = [by_name['settings-destinations.png'], by_name['add-destination.png'], by_name['test-upload.png']]
    pid, w = history_window()

    # 1. History with several items selected: Share as one page in the selection bar.
    cli('ui.history', {'action': 'select', 'ids': [r['id'] for r in steps]})
    time.sleep(1.5)
    shot('01-after-history-selection', w)

    # 2. The composer with three captioned items, To and Encrypt.
    opened = cli('ui.history', {'action': 'sharePage'})
    say('sharePage', opened['ok'], opened['error'].get('code'))
    composer = until(lambda: window(name='Share as one page', pid=pid), 30)
    assert composer, 'no composer window'
    place(composer, 900, 720, left=360, top=120)
    cli('ui.page', {'action': 'title', 'text': 'Set up a team bucket'})
    for index, caption in enumerate(['Open Settings → Destinations and select Add destination.',
                                     'Choose Backblaze B2 and fill in the bucket.',
                                     'Select Test upload and link. It must pass before you share.']):
        cli('ui.page', {'action': 'caption', 'index': index, 'text': caption})
    cli('ui.page', {'action': 'destination', 'profileId': 'team-bucket'})
    time.sleep(1.5)
    state = cli('ui.page', {'action': 'inspect'})['result']
    (SHOTS / 'composer-state.json').write_text(json.dumps({k: state.get(k) for k in ('rows', 'destination', 'encrypt', 'blocking', 'notes', 'total', 'shareEnabled')}, indent=1))
    shot('02-composer', composer)

    # 3. A blocking reason: the destination hasn't passed Test upload and link.
    cli('ui.page', {'action': 'destination', 'profileId': 'project-archive'})
    time.sleep(1.5)
    shot('03-composer-untested', composer)
    cli('ui.page', {'action': 'destination', 'profileId': 'team-bucket'})
    time.sleep(1.5)

    # 4. Share; the page in History with its details: items, captions, Edit as new page.
    before_ids = {r['id'] for r in cli('history.list', {'limit': 20})['result']['records']}
    shared = cli('ui.page', {'action': 'share'})
    say('share', shared['ok'], shared['error'].get('code'), shared['error'].get('message'))
    page = page_record(before_ids)
    assert page, 'the page did not upload'
    uploaded.append(page)
    detail = cli('history.detail', {'id': page['id']})['result']
    link = detail.get('link') or page.get('link') or (detail.get('receipt') or {}).get('directUrl')
    say('page', page['uploadStatus'], 'link recorded:', bool(link))
    _, w = history_window()
    cli('ui.history', {'action': 'select', 'ids': [page['id']]})
    cli('ui.history', {'action': 'openDetails'})
    time.sleep(2)
    shot('04-history-page-details', w)

    # 5. Deleting an item that's on a live page: the confirmation says the page keeps its own copy.
    # One row's Delete from destination… is the inspector's own button (the selection bar's needs two rows): it is
    # clicked where its red outline is, as a person clicks it.
    cli('ui.history', {'action': 'select', 'ids': [by_name['settings-destinations.png']['id']]})
    cli('ui.history', {'action': 'openDetails'})
    time.sleep(1.5)
    spot = None if options.rehearse else danger_button(shot('tmp-inspector', w))
    say('Delete from destination at', spot)
    if spot:
        gx, gy, _, _ = geometry(w)
        x('xdotool', 'mousemove', str(gx + spot[0]), str(gy + spot[1]))
        time.sleep(0.3)
        x('xdotool', 'click', '1')
    else:
        # No single-row button found: the selection bar's confirmation over this item and the next.
        cli('ui.history', {'action': 'select', 'ids': [by_name['settings-destinations.png']['id'], by_name['add-destination.png']['id']]})
        time.sleep(1)
        asked = cli('ui.history', {'action': 'deleteSelected'})
        say('deleteSelected', asked['ok'], asked['error'].get('code'))
    if options.rehearse:
        say('deletion dialog open:', cli('ui.history', {'action': 'inspect'})['result'].get('deletionConfirmationOpen'))
    dialog = until(lambda: window(name='Delete from destination', pid=pid), 15)
    if dialog:
        time.sleep(1)
        shot('05-delete-item-on-live-page', dialog)
    cli('ui.history', {'action': 'cancelConfirmation'})
    time.sleep(1)

    # 6. The plain page in a real browser: desktop width (a visible Firefox window) and phone width (Firefox
    # rendering the same link at 390 px, headless).
    browser = firefox(R / 'ff-desktop', link)
    if browser:
        time.sleep(4)
        place(browser, 1280, 960, left=100, top=30)
        x('xdotool', 'key', 'Escape')
        time.sleep(3)
        shot('06-recipient-desktop', browser)
    for pid_ in own_browsers():
        os.kill(pid_, signal.SIGTERM)
    time.sleep(2)
    firefox(R / 'ff-phone', link, headless_shot=SHOTS / '06b-recipient-phone.png', size=(390, 1800))
    say('phone shot', (SHOTS / '06b-recipient-phone.png').exists())

    # 7. The same kind of page, encrypted with a passphrase: the prompt, then the page after it opens.
    team = next(p for p in settings()['document']['profiles'] if p['id'] == 'team-bucket')
    team = dict(team, encrypt=dict(mode='passphrase', passphraseCredentials=dict(mode='session', reference=None)))
    patch(profiles=[team] + [p for p in settings()['document']['profiles'] if p['id'] != 'team-bucket'])
    stored = setup('setup.storeEncryptPassphrase', 'team-bucket', input=dict(passphrase=PASSPHRASE))
    say('passphrase', stored.get('state'), (stored.get('error') or {}).get('code'))
    tested = setup('setup.testDestination', 'team-bucket')
    say('Team bucket test with Encrypted links', tested.get('state'), (tested.get('result') or {}).get('encrypt'))
    cli('ui.history', {'action': 'select', 'ids': [by_name['test-upload.png']['id'], by_name['share-from-history.png']['id']]})
    cli('ui.history', {'action': 'sharePage'})
    composer = until(lambda: window(name='Share as one page', pid=pid), 30)
    cli('ui.page', {'action': 'title', 'text': 'Release checklist (encrypted)'})
    cli('ui.page', {'action': 'caption', 'index': 0, 'text': 'The test must pass first.'})
    cli('ui.page', {'action': 'caption', 'index': 1, 'text': 'Then share the selection as one page.'})
    cli('ui.page', {'action': 'destination', 'profileId': 'team-bucket'})
    cli('ui.page', {'action': 'encrypt', 'on': True})
    time.sleep(1.5)
    before_ids = {r['id'] for r in cli('history.list', {'limit': 20})['result']['records']}
    shared = cli('ui.page', {'action': 'share'})
    say('encrypted share', shared['ok'], shared['error'].get('code'), shared['error'].get('message'))
    encrypted = page_record(before_ids)
    assert encrypted, 'the encrypted page did not upload'
    uploaded.append(encrypted)
    # The full link, with its key after the #, as Copy link gives it.
    secret_link = cli('history.detail', {'id': encrypted['id']})['result'].get('link') or encrypted.get('link')
    browser = firefox(R / 'ff-encrypted', secret_link)
    if browser:
        time.sleep(4)
        place(browser, 1280, 760, left=100, top=30)
        time.sleep(2)
        shot('07-encrypted-passphrase-prompt', browser)
        # Typed into the page's own field, which has focus; the field shows dots.
        x('xdotool', 'type', '--delay', '40', PASSPHRASE)
        x('xdotool', 'key', 'Return')
        time.sleep(8)
        place(browser, 1280, 960, left=100, top=30)
        time.sleep(2)
        shot('07b-encrypted-opened', browser)


try:
    secrets = b2_key()
    start()
    before() if options.phase == 'before' else after()
finally:
    try:
        cleanup()
    finally:
        secrets = ()
