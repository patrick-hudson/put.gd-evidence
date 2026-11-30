#!/usr/bin/env python3
"""Workstation orchestrator: Tier 1 + clipboard on one builder desktop. usage: orch.py HOST NAME SESSION VNCPORT TAG [steps...]"""
import json, subprocess, sys, time, os, io, hashlib
from pathlib import Path
sys.path.insert(0, '/home/patrick/.t3/worktrees/put.gd/t3-ae2d56c7-fa141e9f6b4be70e/tools/lab')
import rfb
from PIL import Image, ImageChops

host, name, session, vnc, tag = sys.argv[1:6]
steps = sys.argv[6:] or ['restart', 'setup', 'desktop', 'region', 'tray', 'clipupload', 'history', 'delete']
R = Path('/home/patrick/work/deps1130/results') / ('%s-%s' % (host, tag)); R.mkdir(parents=True, exist_ok=True)
SSH = '/home/patrick/work/deps1130/sshb.sh'
LOG = []


def t1(*a, timeout=240):
    pre = ('DL_APPIMAGE=%s ' % os.environ['DL_APPIMAGE']) if os.environ.get('DL_APPIMAGE') else ''
    p = subprocess.run([SSH, host, pre + 'python3 ~/work/deps1130/lib/t1.py %s %s %s' % (name, session, ' '.join(str(x) for x in a))], capture_output=True, text=True, timeout=timeout,
                       env=dict(os.environ, DL_APPIMAGE=os.environ.get('DL_APPIMAGE', '')))
    lines = [l for l in p.stdout.splitlines() if l.startswith('{')]
    res = json.loads(lines[-1]) if lines else {}
    if p.returncode or not lines:
        res['_error'] = p.stderr[-400:] or p.stdout[-400:]
    return res


def frame():
    c = rfb.RFB(int(vnc)); w, h, b = c.frame(); c.close()
    rgb = bytearray(w * h * 3); rgb[0::3], rgb[1::3], rgb[2::3] = b[2::4], b[1::4], b[0::4]
    return Image.frombytes('RGB', (w, h), bytes(rgb))


def fetch(remote, local):
    subprocess.run(['scp', '-q', '-i', '/home/patrick/.ssh/awskey_110724', '-o', 'IdentitiesOnly=yes', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
                    '-o', 'UserKnownHostsFile=/home/patrick/work/put.gd/work/remote-builders/%s/known_hosts' % {'aurora': 'aurora-amd'}.get(host, host),
                    'patrick@192.168.68.%s:%s' % ({'aurora': 71, 'f44': 70, 'd69': 69, 'k72': 72, 'm74': 74}[host], remote), str(local)], check=True, stdin=subprocess.DEVNULL)


def compare(path, frames, rect=None):
    img = Image.open(path).convert('RGB')
    best = None
    for f in frames:
        ref = f.crop(rect) if rect else f
        if img.size != ref.size:
            r = dict(sizeMatch=False, capture=img.size, ref=ref.size)
        else:
            d = ImageChops.difference(img, ref).convert('L')
            px = d.getdata(); n = len(px)
            exact = sum(1 for v in px if v == 0) / n
            near = sum(1 for v in px if v <= 3) / n
            r = dict(sizeMatch=True, exactFrac=round(exact, 5), nearFrac=round(near, 5), size=img.size)
        if best is None or r.get('nearFrac', -1) > best.get('nearFrac', -1):
            best = r
    return best


def rec(step, **kw):
    kw['step'] = step
    LOG.append(kw)
    (R / 'steps.json').write_text(json.dumps(LOG, indent=1, default=str))
    print(json.dumps(kw, default=str)[:900], flush=True)


f0 = frame()
W, H = f0.size
if 'screen' in steps or True:
    subprocess.run([SSH, host, 'mkdir -p ~/work/deps1130/run; echo %d %d > ~/work/deps1130/run/screen.txt' % (W, H)])

if 'creds' in steps:
    rec('creds', **t1('creds', os.environ.get('KIND', 's3')))
if 'restart' in steps:
    r = t1('restart')
    rec('restart', **r)
if 'setup' in steps:
    rec('setup', **t1('setup', os.environ.get('KIND', 's3'), '%s%s' % (host, tag)))
    rec('diag', **t1('diag'))
if 'desktop' in steps:
    a = frame(); r = t1('capture', 'desktop'); b = frame()
    rr = r.get('rec', {})
    ok = bool(rr.get('local'))
    cmpd = None
    if ok:
        fetch(rr['local'], R / 'desktop.png'); cmpd = compare(R / 'desktop.png', [a, b])
    clip = t1('clipcheck'); ver = t1('verify_link', 1)
    rec('desktop', capture=r, pixelCompare=cmpd, clipboard=clip, linkFetch=ver)
if 'region' in steps:
    rect = (320, 200, 960, 600)
    a = frame(); r = t1('region', *rect); b = frame()
    rr = r.get('rec', {}); cmpd = None
    if rr.get('local'):
        fetch(rr['local'], R / 'region.png'); cmpd = compare(R / 'region.png', [a, b], rect)
    clip = t1('clipcheck'); ver = t1('verify_link', 1)
    rec('region', capture=r, rect=rect, pixelCompare=cmpd, clipboard=clip, linkFetch=ver)
if 'history' in steps:
    rec('history_list', **t1('history_list'))
    rec('copylink', **t1('copylink'))
    ci = t1('copyimage')
    cmpd = None
    if ci.get('local') and ci.get('path'):
        fetch(ci['path'], R / 'clip-copyimage.png'); fetch(ci['local'], R / 'orig.png')
        a, b = Image.open(R / 'clip-copyimage.png').convert('RGBA'), Image.open(R / 'orig.png').convert('RGBA')
        cmpd = dict(sameSize=a.size == b.size, identical=(a.size == b.size and ImageChops.difference(a, b).getbbox() is None))
    rec('copyimage', result=ci, pixelsIdenticalToOriginal=cmpd)
    ho = t1('history_open'); time.sleep(1.5)
    frame().save(R / 'history-open.png')
    rec('history_open', **ho)
if 'clipupload' in steps:
    cu = t1('clipboard_upload')
    cmpd = None
    rr = cu.get('rec') or {}
    if rr.get('local'):
        fetch(rr['local'], R / 'clipupload-out.png'); fetch('/home/patrick/work/deps1130/run/%s/results/clipboard-input.png' % name, R / 'clipupload-in.png')
        a, b = Image.open(R / 'clipupload-in.png').convert('RGB'), Image.open(R / 'clipupload-out.png').convert('RGB')
        cmpd = dict(sameSize=a.size == b.size, identical=(a.size == b.size and ImageChops.difference(a, b).getbbox() is None))
    cu['pixelsIdenticalToInput'] = cmpd
    rec('clipupload', **cu)
if 'tray' in steps:
    rec('tray', **t1('tray'))
    rect = (400, 260, 880, 560)
    a = frame(); r = t1('tray', 'click', 'region', *rect, timeout=300); b = frame()
    rr = r.get('rec') or {}; cmpd = None
    if rr.get('local'):
        fetch(rr['local'], R / 'tray-region.png'); cmpd = compare(R / 'tray-region.png', [a, b], rect)
    rec('tray_capture_region', result=r, pixelCompare=cmpd)
if 'ocr' in steps:
    r = t1('ocr_row', timeout=400)
    check = None
    qr = r.get('quickRedact') or {}
    if qr.get('saved'):
        fetch(qr['saved'], R / 'quick-redact-out.png')
        img = Image.open(R / 'quick-redact-out.png').convert('RGB')
        shapes = [tuple(sh['rect']) for sh in qr['shapes'] if sh.get('rect')]
        words = r['textTool']['words']
        def black_frac(rc):
            x, y, w, h = rc; c = img.crop((x, y, x + w, y + h)); px = list(c.getdata())
            return sum(1 for v in px if v == (0, 0, 0)) / len(px)
        def inside(wr, sr):
            return wr[0] >= sr[0] and wr[1] >= sr[1] and wr[0] + wr[2] <= sr[0] + sr[2] and wr[1] + wr[3] <= sr[1] + sr[3]
        secret_idx = [1, 3, 4, 5, 6, 8, 12, 13, 14, 15, 18]
        decoy_idx = [0, 2, 7, 9, 10, 11, 16, 17, 19, 20, 21, 22, 23, 24]
        sec = {w['i']: (any(inside(w['rect'], sr) for sr in shapes), round(black_frac(w['rect']), 3)) for w in words if w['i'] in secret_idx}
        dec = {w['i']: (not any(inside(w['rect'], sr) for sr in shapes), round(black_frac(w['rect']), 3)) for w in words if w['i'] in decoy_idx}
        check = dict(imageSize=img.size, shapesSolidBlack=[round(black_frac(sr), 3) for sr in shapes],
                     secretsCovered=all(v[0] and v[1] >= 0.98 for v in sec.values()), secretWords=len(sec),
                     decoysUntouched=all(v[0] and v[1] < 0.5 for v in dec.values()), decoyWords=len(dec),
                     secretDetail=sec, decoyDetail=dec)
    rec('ocr_row', result=r, pixelCheck=check)
if 'record' in steps:
    pre = 'DL_ANALYZER=%s ' % os.environ.get('DL_ANALYZER', '')
    for still in (False, True):
        ex = ['record', 8 if not still else 6, 'mp4'] + (['still'] if still else [])
        p = subprocess.run([SSH, host, ('DL_APPIMAGE=%s ' % os.environ['DL_APPIMAGE'] if os.environ.get('DL_APPIMAGE') else '') + pre + 'python3 ~/work/deps1130/lib/t1.py %s %s %s' % (name, session, ' '.join(str(x) for x in ex))], capture_output=True, text=True, timeout=400)
        lines = [l for l in p.stdout.splitlines() if l.startswith('{')]
        r = json.loads(lines[-1]) if lines else dict(_error=p.stderr[-300:])
        rec('record_still' if still else 'record_moving', **r)
if 'openlink' in steps:
    a = frame(); r = t1('openlink', 8); b = frame(); b.save(R / 'openlink-desktop.png')
    rec('openlink', **r)
    if r.get('newBrowserPids'):
        rec('openlink_close', **t1('kill_pids', *[p for p, _ in r['newBrowserPids']]))
if 'delete' in steps:
    origin = os.environ.get('ORIGIN', '')
    rec('delete', **t1('delete_all', os.environ.get('KIND', 's3')))
    if 'trayquit' not in steps:
        rec('quit', **t1('quit'))
if 'trayquit' in steps:
    rec('tray_quit', **t1('tray_quit'))
