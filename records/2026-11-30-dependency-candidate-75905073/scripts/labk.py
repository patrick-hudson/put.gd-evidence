"""deps1130 on-builder scenario helpers. Credentials are read here, passed straight to the resident's socket, never printed."""
import hashlib, json, os, re, stat, subprocess, sys, time, urllib.request, urllib.error, uuid
from pathlib import Path
sys.path.insert(0, os.path.dirname(__file__))
import dl

UA = 'Mozilla/5.0 (X11; Linux x86_64; rv:130.0) Gecko/20100101 Firefox/130.0'
os.umask(0o077)


def creds_text():
    path = Path.home() / 'Documents/creds.txt'
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, encoding='utf8') as f:
        info = os.fstat(f.fileno())
        assert stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and not info.st_mode & 0o077
        return f.read()


def s3_set2():
    text = creds_text()
    boundary = re.search(r'(?im)^.*\b(?:Backblaze|Cloudflare)\b.*$', text)
    aws = text[:boundary.start()] if boundary else text
    pairs = list(re.finditer(r'(?m)^[ \t]*(AKIA[A-Z0-9]{16})[ \t]+([^\s]+)[ \t]*$', aws))
    assert len(pairs) == 1 and len(pairs[0][2]) == 40
    reg = re.findall(r'(?im)^\s*(?:AWS Region ID|Region)\s*:\s*([a-z]{2}-[a-z]+-[0-9])\s*$', aws[:pairs[0].start()])
    bucket = re.findall(r'(?im)^\s*Bucket(?: name)?\s*:\s*(\S+)\s*$', aws[:pairs[0].start()])
    return dict(accessKey=pairs[0][1], secretKey=pairs[0][2]), dict(region=(reg[0] if reg else None), bucket=(bucket[0] if bucket else None))


def r2_scoped():
    text = creds_text()
    h = list(re.finditer(r'(?im)^.*\bR2 object-scoped\b.*$', text))
    assert len(h) == 1
    block = text[h[0].end():]
    ak = re.findall(r'(?im)^\s*Access key ID\s*:\s*(\S+)', block)
    sk = re.findall(r'(?im)^\s*Secret access key\s*:\s*(\S+)', block)
    assert len(ak) == 1 and len(sk) == 1 and re.fullmatch('[0-9a-f]{32}', ak[0]) and re.fullmatch('[0-9a-f]{64}', sk[0])
    public = re.findall(r'(?im)^\s*R2 public URL\s*:\s*(https://pub-[0-9a-f]+\.r2\.dev)/?\s*$', text)
    bucket = re.findall(r'(?im)^\s*R2 bucket\s*:\s*([a-z0-9][a-z0-9-]{1,61}[a-z0-9])\s*$', text)
    accts = set(re.findall(r'https://([0-9a-f]{32})\.r2\.cloudflarestorage\.com', text))
    assert len(public) == 1 and len(bucket) == 1 and len(accts) == 1
    return dict(accessKey=ak[0], secretKey=sk[0]), dict(accountId=accts.pop(), bucket=bucket[0], publicUrlBase=public[0])


def b2_scoped():
    text = creds_text()
    i = max(i for i, l in enumerate(text.splitlines()) if l.strip() == 'B2 bucket-scoped (testphputgd, no ListBuckets)')
    lines = text.splitlines()
    labels = ('B2 keyID:', 'B2 applicationKey:', 'B2 bucket:')
    f = [l.strip().removeprefix(lab).strip() for l, lab in zip(lines[i + 1:i + 4], labels) if l.strip().startswith(lab)]
    assert len(f) == 3 and f[2] == 'testphputgd'
    return dict(accessKey=f[0], secretKey=f[1]), dict(bucket=f[2])


class Lab:
    def __init__(self, name, appimage=None):
        self.r = dl.Resident(name, appimage=appimage)
        self.name = name
        self.secrets = ()
        self.out = Path(self.r.root) / 'results'
        self.out.mkdir(parents=True, exist_ok=True)
        self.log = []

    def emit(self, label, value):
        s = json.dumps({label: value}, sort_keys=True, default=str)
        for sec in self.secrets:
            if sec:
                s = s.replace(sec, '[removed]')
        print(s, flush=True)
        self.log.append((label, value))

    def call(self, m, p=None, timeout=90):
        return self.r.call(m, p, timeout=timeout)

    def settings(self):
        return self.call('settings.get')

    def patch(self, **fields):
        return self.call('settings.patch', dict(patch=fields, expectedRevision=self.settings()['metadata']['observedRevision']))

    def setup(self, method, profile, **extra):
        rev = self.settings()['metadata']['observedRevision']
        jid = self.call(method, dict(profileId=profile, expectedRevision=rev, **extra))['setupId']
        end = time.monotonic() + 120
        while time.monotonic() < end:
            res = self.call('setup.inspect', dict(id=jid))
            if res['state'] != 'running':
                return res
            time.sleep(.5)
        raise TimeoutError('setup')

    def add_profile(self, kind, profile_id, host_tag):
        """kind: s3 | r2 | b2. Credentials live in the resident's session only."""
        stamp = time.strftime('%Y%m%d%H%M%S', time.gmtime())
        if kind == 's3':
            keys, info = s3_set2()
            region = info['region'] or 'us-east-2'
            prefix = 'acceptance/deps1130/%s-%s/' % (host_tag, stamp)
            pro = dict(id=profile_id, label='deps1130 S3', provider='s3', credentials=dict(mode='session', reference=None),
                       settings=dict(bucket='put.gd', region=region, endpoint='https://s3.%s.amazonaws.com' % region, objectPrefix=prefix,
                                     storageClass='STANDARD', aclMode='public-read', publicUrlBase='https://put.gd', addressing='auto',
                                     connectTimeoutMs=10000, requestTimeoutMs=120000, lowSpeedBytesPerSecond=1, lowSpeedTimeSeconds=30))
            origin = 'https://put.gd.s3.%s.amazonaws.com/' % region
        elif kind == 'r2':
            keys, info = r2_scoped()
            prefix = 'acceptance/deps1130/%s-%s/' % (host_tag, stamp)
            pro = dict(id=profile_id, label='deps1130 R2', provider='cloudflare-r2', credentials=dict(mode='session', reference=None),
                       settings=dict(accountId=info['accountId'], jurisdiction='default', bucket=info['bucket'], objectPrefix=prefix,
                                     linkMode='public', linkValidityDays=7, publicUrlBase=info['publicUrlBase'], connectTimeoutMs=10000,
                                     requestTimeoutMs=120000, lowSpeedBytesPerSecond=1, lowSpeedTimeSeconds=30))
            origin = info['publicUrlBase'] + '/'
            self.secrets += (info['accountId'],)
        elif kind == 'b2':
            keys, info = b2_scoped()
            prefix = 'acceptance/deps1130/%s-%s/' % (host_tag, stamp)
            pro = dict(id=profile_id, label='deps1130 B2', provider='backblaze-b2', credentials=dict(mode='session', reference=None),
                       settings=dict(apiUrl='https://api.backblazeb2.com', bucket=info['bucket'], objectPrefix=prefix, linkMode='public',
                                     linkValidityDays=7, publicUrlBase=None, connectTimeoutMs=10000, requestTimeoutMs=600000))
            origin = None
        self.secrets += tuple(keys.values())
        cur = self.settings()['document']['profiles']
        self.patch(profiles=[p for p in cur if p['id'] != profile_id] + [pro])
        st = self.setup('setup.storeCredentials', profile_id, credentials=keys)
        self.emit('credentials', dict(kind=kind, state=st['state']))
        assert st['state'] == 'completed'
        return dict(prefix=prefix, origin=origin, settings=pro['settings'])

    def route(self, profile_id, actions=('region', 'window', 'desktop', 'monitor', 'clipboard', 'edit')):
        a = {}
        for n in actions:
            a[n] = dict(destination='upload', profileId=profile_id)
        self.patch(actions=a)

    def wait_op(self, op, timeout=120):
        end = time.monotonic() + timeout
        last = None
        while time.monotonic() < end:
            last = self.call('operation.inspect', dict(id=op))
            if last.get('state') in ('completed', 'partial', 'failed', 'interrupted', 'cancelled') and not last.get('settling'):
                return last
            time.sleep(.5)
        raise TimeoutError('operation %s: %s' % (op, last and last.get('state')))

    def latest(self, n=1, **flt):
        return self.call('history.list', dict(limit=n, **flt))['records']


def http_get(url, timeout=30, ua=UA):
    req = urllib.request.Request(url, headers={'User-Agent': ua})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:200]


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Remote:
    """Independent authenticated view of the test bucket (boto3 for S3/R2, native API for B2). Never prints credentials."""
    def __init__(self, kind):
        self.kind = kind
        if kind == 's3':
            keys, info = s3_set2()
            region = info['region'] or 'us-east-2'
            self.bucket = 'put.gd'
            self.client = self._boto(keys, region, 'https://s3.%s.amazonaws.com' % region, None)
        elif kind == 'r2':
            keys, info = r2_scoped()
            self.bucket = info['bucket']
            self.client = self._boto(keys, 'auto', 'https://%s.r2.cloudflarestorage.com' % info['accountId'], 'path')
        elif kind == 'b2':
            keys, info = b2_scoped()
            self.keys = keys
            self.bucket = info['bucket']
        self.secrets = tuple(keys.values())

    def _boto(self, keys, region, endpoint, addressing):
        import boto3
        from botocore.config import Config
        cfg = dict(connect_timeout=10, read_timeout=20, retries={'total_max_attempts': 2, 'mode': 'standard'})
        if addressing:
            cfg['s3'] = {'addressing_style': addressing}
        return boto3.Session(region_name=region).client('s3', region_name=region, endpoint_url=endpoint, aws_access_key_id=keys['accessKey'],
                                                         aws_secret_access_key=keys['secretKey'], config=Config(**cfg))

    def head(self, key):
        """(status, contentLength|None): 200 present, 404 absent."""
        if self.kind == 'b2':
            return self._b2_head(key)
        from botocore.exceptions import ClientError
        try:
            r = self.client.head_object(Bucket=self.bucket, Key=key)
            return 200, r['ContentLength']
        except ClientError as e:
            return int(e.response['ResponseMetadata']['HTTPStatusCode']), None

    def _b2_head(self, key):
        import base64, json as _json
        auth = base64.b64encode(':'.join((self.keys['accessKey'], self.keys['secretKey'])).encode()).decode()
        req = urllib.request.Request('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', headers={'Authorization': 'Basic ' + auth})
        with urllib.request.urlopen(req, timeout=20) as r:
            acc = _json.load(r)
        api = acc['apiInfo']['storageApi']
        body = _json.dumps(dict(bucketId=api['bucketId'], prefix=key, maxFileCount=5)).encode()
        req = urllib.request.Request(api['apiUrl'] + '/b2api/v3/b2_list_file_names', data=body, headers={'Authorization': acc['authorizationToken'], 'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=20) as r:
            files = [f for f in _json.load(r)['files'] if f['fileName'] == key]
        return (200, files[0]['contentLength']) if files else (404, None)
