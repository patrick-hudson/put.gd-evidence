#!/usr/bin/env python3
"""Live check of putgd-uguu-worker against a real nokonoko/Uguu instance. Synthetic payloads only.

Usage: live_uguu.py WORKER CA_BUNDLE WORKDIR
Sends the worker the same stdin requests UguuProvider sends, and prints one JSON line per case.
"""
import hashlib, json, os, ssl, struct, subprocess, sys, urllib.request, uuid, zlib

WORKER, CA, WORK = sys.argv[1], sys.argv[2], sys.argv[3]
TLS = 'https://192.168.68.71:8443'
PLAIN = 'http://192.168.68.71:8080'


def png(width=32, height=16):
    def chunk(kind, data):
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)
    rows = b''.join(b'\x00' + bytes((x * 7 + y * 3) % 256 for x in range(width * 3)) for y in range(height))
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b'')


def artifact(name, data, mime):
    path = os.path.join(WORK, uuid.uuid4().hex)
    with open(path, 'wb') as f:
        f.write(data)
    return {'id': uuid.uuid4().hex, 'path': path, 'name': name, 'mime': mime, 'category': 'images' if mime.startswith('image/') else 'files',
            'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'originalFile': '', 'previewPath': '', 'namingPrepared': True}


def destination(server, insecure=False):
    return {'providerId': 'uguu', 'profileId': 'live-uguu', 'profileRevision': 'r1',
            'settings': {'server': server, 'allowInsecureHttp': insecure, 'connectTimeoutMs': 10000, 'requestTimeoutMs': 120000},
            'credentials': {'mode': 'session', 'reference': None}}


def call(method, dest, **params):
    request = dict(schemaVersion=1, method=method, destination=dest, **params)
    env = dict(os.environ, PUTGD_CA_BUNDLE=CA)
    proc = subprocess.Popen([WORKER, '--stdio'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=env)
    proc.stdin.write((json.dumps(request) + '\n').encode())
    proc.stdin.flush()
    final = None
    for line in proc.stdout:
        value = json.loads(line)
        if 'ok' in value:
            final = value
            break
    proc.stdin.close()
    proc.wait(timeout=30)
    return final


def upload(dest, art):
    return call('upload', dest, artifact=art, candidate=art['name'], publicationId='pub-' + art['id'], objectReference={'schemaVersion': 1, 'nonce': str(uuid.uuid4())})


def fetch(url):
    context = ssl.create_default_context(cafile=CA)
    context.verify_flags &= ~ssl.VERIFY_X509_STRICT  # the lab CA has no Authority Key Identifier
    request = urllib.request.Request(url, headers={'User-Agent': 'curl/8 putgd-lab'})
    with urllib.request.urlopen(request, context=context, timeout=20) as reply:
        return reply.status, reply.read()


def report(case, final, **extra):
    error = final.get('error') or {}
    print(json.dumps({'case': case, 'ok': final.get('ok'), 'status': (final.get('result') or {}).get('status'), 'uncertain': final.get('uncertain', False),
                      'code': error.get('code'), 'message': error.get('message'), **extra}))


# 1. Test connection: identifies Uguu over TLS, uploads nothing.
final = call('testDestination', destination(TLS))
report('test-tls', final, result=final.get('result'))
# 2. A synthetic PNG: the link, then the bytes behind it.
data = png()
final = upload(destination(TLS), artifact('Screenshot 2026-12-08 lab.png', data, 'image/png'))
link = ((final.get('result') or {}).get('receipt') or {}).get('directUrl')
status, body = fetch(link) if link else (0, b'')
report('upload-png-tls', final, link=link, fetchStatus=status, sha256Match=hashlib.sha256(body).hexdigest() == hashlib.sha256(data).hexdigest(), bytes=len(body))
# 3. A type the server's default FILTER_EXTENSIONS refuses.
report('blocked-html', upload(destination(TLS), artifact('page.html', b'<p>synthetic</p>', 'text/html')))
report('blocked-svg', upload(destination(TLS), artifact('icon.svg', b'<svg xmlns="http://www.w3.org/2000/svg"/>', 'image/svg+xml')))
# 4. Over the server's own size limit (nginx client_max_body_size 2m in this lab).
report('too-large', upload(destination(TLS), artifact('big.bin', os.urandom(3 * 1024 * 1024), 'application/octet-stream')))
# 5. Plain HTTP to the server with Allow plain HTTP: Uguu still answers with its https FILE_DOMAIN link.
data2 = png(48, 24)
final = upload(destination(PLAIN, True), artifact('plain.png', data2, 'image/png'))
link2 = ((final.get('result') or {}).get('receipt') or {}).get('directUrl')
status2, body2 = fetch(link2) if link2 else (0, b'')
report('upload-png-plain-http-allowed', final, link=link2, fetchStatus=status2, sha256Match=hashlib.sha256(body2).hexdigest() == hashlib.sha256(data2).hexdigest())
# 6. Plain HTTP without the switch: refused before any request.
report('plain-http-not-allowed', upload(destination(PLAIN, False), artifact('x.png', png(), 'image/png')))
# 7. An address that answers but isn't Uguu, and one that doesn't answer.
report('test-not-uguu', call('testDestination', destination(TLS + '/files')))
report('test-unreachable', call('testDestination', destination('https://192.168.68.71:8999')))
