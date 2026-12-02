#!/usr/bin/env python3
"""#2289 k72 check: each_link with a 4-file Dolphin upload. Never prints credentials."""
import json, os, re, stat, struct, subprocess, sys, time, uuid, zlib, socket
from pathlib import Path
os.umask(0o077)
HOME = Path.home()
ROOT = HOME / 'work/f2289lab'
SOCK = '/run/user/1000/putgd/session.sock'
CLI = '/usr/bin/putgd-cli'
PROFILE = 'i2289-k72'
PREFIX = 'acceptance/i2289-k72/'
secrets = ()

def emit(label, value):
    out = json.dumps({label: value}, sort_keys=True)
    for s in secrets:
        if s and s in out:
            out = out.replace(s, '[removed]')
    print(out, flush=True)

def creds():
    path = HOME / 'Documents/creds.txt'
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), encoding='utf8') as f:
        info = os.fstat(f.fileno())
        assert stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
        text = f.read()
    boundary = re.search(r'(?im)^.*\b(?:Backblaze|Cloudflare)\b.*$', text)
    aws = text[:boundary.start()] if boundary else text
    pairs = list(re.finditer(r'(?m)^[ \t]*(AKIA[A-Z0-9]{16})[ \t]+([^\s]+)[ \t]*$', aws))
    assert len(pairs) == 1 and len(pairs[0][2]) == 40, 'key set 2 shape'
    return pairs[0][1], pairs[0][2]

def call(method, **params):
    if method == 'setup.storeCredentials':
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as ch:
            ch.settimeout(20); ch.connect(SOCK)
            req = dict(schemaVersion=1, requestId=str(uuid.uuid4()), session=SOCK, method=method, params=params)
            ch.sendall(json.dumps(req).encode() + b'\n')
            with ch.makefile('rb') as stream:
                reply = json.loads(stream.readline(65536))
    else:
        proc = subprocess.run([CLI, '--socket', SOCK, method, json.dumps(params)], capture_output=True, timeout=130)
        reply = json.loads(proc.stdout)
    if not reply.get('ok'):
        err = reply.get('error', {})
        emit(method + '.error', {k: err.get(k) for k in ('code', 'message')})
        raise RuntimeError(method)
    return reply['result']

def settings():
    return call('settings.get')

def patch(**fields):
    return call('settings.patch', patch=fields, expectedRevision=settings()['metadata']['observedRevision'])

def setup(method, **extra):
    sid = call(method, profileId=PROFILE, expectedRevision=settings()['metadata']['observedRevision'], **extra)['setupId']
    end = time.monotonic() + 90
    while time.monotonic() < end:
        r = call('setup.inspect', id=sid)
        if r['state'] != 'running':
            return r
        time.sleep(0.5)
    raise TimeoutError(method)

def png(path, width, height, seed, noise):
    import random
    rnd = random.Random(seed)
    rows = []
    base = ((seed * 70) % 256, (seed * 140) % 256, (seed * 200) % 256)
    for y in range(height):
        row = bytearray([0])
        for x in range(width):
            if noise:
                row += bytes((rnd.randrange(256), rnd.randrange(256), rnd.randrange(256)))
            else:
                row += bytes(base)
        rows.append(bytes(row))
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(b''.join(rows), 6)) + chunk(b'IEND', b'')
    path.write_bytes(data)

def klipper():
    out = subprocess.run(['qdbus6', 'org.kde.klipper', '/klipper', 'getClipboardHistoryMenu'], capture_output=True, text=True, timeout=20).stdout
    return out.splitlines()

phase = sys.argv[1]
try:
    if phase == 'setup':
        global_ = None
        secrets = creds()
        s = settings()
        assert not s['document'].get('profiles'), 'expected a fresh profile'
        prof = dict(id=PROFILE, label='S3 #2289 check', provider='s3', credentials=dict(mode='session', reference=None),
                    settings=dict(bucket='put.gd', region='us-east-2', endpoint='https://s3.us-east-2.amazonaws.com', objectPrefix=PREFIX,
                                  storageClass='STANDARD', aclMode='public-read', publicUrlBase='https://put.gd', addressing='auto',
                                  connectTimeoutMs=10000, requestTimeoutMs=120000, lowSpeedBytesPerSecond=1, lowSpeedTimeSeconds=30))
        prefs = dict(s['document'].get('preferences', {}))
        prefs.update(uploadClipboardBehavior='each_link', linkFormat='link', notifications=True)
        patch(profiles=[prof], captureDefaults=dict(destination='upload', profileId=PROFILE, publicationMode='default'), preferences=prefs)
        stored = setup('setup.storeCredentials', credentials=dict(accessKey=secrets[0], secretKey=secrets[1]))
        emit('sessionCredentialsLoaded', stored['state'] == 'completed')
        doc = settings()['document']
        emit('settings', dict(uploadClipboardBehavior=doc['preferences'].get('uploadClipboardBehavior'), linkFormat=doc['preferences'].get('linkFormat'), captureDefaults=doc['captureDefaults']))
    elif phase == 'images':
        pics = ROOT / 'pics'
        pics.mkdir(parents=True, exist_ok=True)
        # The first file is the largest, so it finishes last; the rest are small.
        spec = [('photo-1.png', 640, 400, 1, True), ('photo-2.png', 320, 200, 2, False), ('photo-3.png', 320, 200, 3, False), ('photo-4.png', 400, 260, 4, True)]
        for name, w, h, seed, noise in spec:
            png(pics / name, w, h, seed, noise)
        emit('images', {name: (pics / name).stat().st_size for name, *_ in spec})
    elif phase == 'klipper':
        emit('klipper', klipper()[:12])
    elif phase == 'result':
        recent = call('operation.recent')
        ops = recent.get('operations', recent if isinstance(recent, list) else [])
        op = ops[0] if ops else {}
        items = [dict(name=i.get('artifact', {}).get('name') or i.get('name'), status=i.get('uploadStatus'), link=(i.get('receipt') or {}).get('directUrl')) for i in op.get('items', [])]
        emit('operation', dict(id=op.get('id'), action=op.get('action'), state=op.get('state'), copyStatus=op.get('copyStatus'), copy=op.get('copy'), items=items))
        emit('klipper', klipper()[:12])
        env = dict(os.environ, WAYLAND_DISPLAY='wayland-0')
        emit('clipboardNow', subprocess.run(['wl-paste', '-n'], capture_output=True, text=True, timeout=10, env=env).stdout)
    elif phase == 'cleanup':
        ids = [r['id'] for r in call('history.list', limit=50).get('records', []) if r.get('profileId') in (PROFILE, None)]
        emit('historyIds', len(ids))
        if ids:
            prep = call('delete.prepare', ids=ids)
            done = call('delete.confirm', ids=ids, acknowledgement=prep['acknowledgement'])
            emit('deleteAccepted', bool(done))
    elif phase == 'unprofile':
        s = settings()['document']
        assert all(p['id'] == PROFILE for p in s.get('profiles', []))
        patch(profiles=[], captureDefaults=dict(destination='local', profileId=None, publicationMode='default'))
        emit('profiles', settings()['document'].get('profiles'))
    else:
        print('unknown phase', file=sys.stderr); sys.exit(2)
except Exception as error:
    emit('blocked', dict(phase=phase, kind=type(error).__name__, text=str(error)[:200] if not secrets else ''))
    sys.exit(1)
