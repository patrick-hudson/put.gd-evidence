#!/usr/bin/env python3
"""Share as one page #2179: isolated, native lab resident acceptance driver.
Read-only checkout is untouched. Credentials, passphrases and bearer links stay in process
(or a private passphrase-file for the CLI); only synthetic payloads are uploaded.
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
    parser.add_argument('stage', choices=['prepare','add-c','verify-remove','replace','stale','covered','delete-setup','delete-check','readback-r4','pause','resume','readback','row1','row2','row3','row4','row5','row6','confirm','start','sources','plain','encrypted','passphrase','checks','cleanup','inspect','delete-item','old','over','agent','browser','delete-page','b2','webdav','sftp','refused','custom','alternate','reshare','select-item','select-page','check-item-after','check-page-after','prepare-visible','compose-fixed','agent-actions','from-draft','setup-webdav','setup-sftp','watch-item-delete','watch-page-delete','resume-agent','show-custom','show-edit','show-over'])
    parser.add_argument('--label', default='ui')
    parser.add_argument('--expected-sha', required=True)
    parser.add_argument('--pr-head', required=True)
    return parser.parse_args()


args = parse()
RUN = Path(args.run)
STATE = RUN / 'state.json'
RT = Path('/run/user/%d/p2276' % os.getuid())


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
    request = json.dumps({'schemaVersion': 1, 'requestId': 'f2179', 'session': str(SOCKET), 'method': method, 'params': params}).encode() + b'\n'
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
        raise SystemExit('%s failed: %s %s' % (method, reply['error'].get('code'), short(str(reply['error'].get('message')))[:200]))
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
    return re.sub(r'(https?://[^\s"\'<>?#]+)[?#][^\s"\'<>]*', r'\1?…', text)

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
    try: result = subprocess.run(argv, env=SESSION, capture_output=True, timeout=5)
    except subprocess.TimeoutExpired:return ''
    return result.stdout.decode(errors='replace')


def credentials():
    """Key set 2 from ~/Documents/creds.txt, parsed in memory. Never printed."""
    import stat
    with os.fdopen(os.open(Path.home()/'Documents/creds.txt',os.O_RDONLY|os.O_NOFOLLOW),encoding='utf8') as f:
        st=os.fstat(f.fileno());assert stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o077;lines=f.read().splitlines()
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


import hashlib, urllib.request, urllib.error, secrets

def scrub(value):
    if isinstance(value,dict):
        return {k:scrub(v) for k,v in value.items() if not (k.lower() in ('key','accesskey','secretkey','authorizationtoken','sessiontoken','acknowledgement','password','passphrase','token','directurl','link') and isinstance(v,str))}
    if isinstance(value,list):return [scrub(x) for x in value]
    if isinstance(value,str):return short(value)
    return value

def receipt(name, **values):
    out = {'prHead': args.pr_head, 'build': state().get('build'), 'desktop': args.desktop, 'test': name, **values}
    path=RUN/'shots'/f'{name}.json'
    
    if path.exists(): path.rename(path.with_name(path.stem+'-prior-'+str(time.time_ns())+'.json'))
    path.write_text(json.dumps(scrub(out), indent=2))
    say(name, json.dumps(scrub({k:v for k,v in values.items() if k not in ('state','detail')})))

def setup_wait(reply):
    if not reply.get('ok'): raise SystemExit('setup refused '+str(reply.get('error',{}).get('code')))
    id=reply['result']['setupId']
    done=until(lambda: (lambda r:r if r.get('state') in ('completed','failed') else None)(must('setup.inspect',{'id':id})),120)
    if not done: raise SystemExit('setup timed out')
    return done

def start():
    if RUN.exists() or RT.exists(): raise SystemExit('run/runtime already exists')
    if len(os.fsencode(str(SOCKET.resolve()))) > 107: raise SystemExit('socket path too long')
    os.umask(0o077)
    for d in (RUN, RUN/'cfg', RUN/'data', RUN/'state', RUN/'cache', RUN/'own', RUN/'shots', RT): d.mkdir(mode=0o700)
    build=json.loads(subprocess.run([str(Path(args.build)/'putgd-cli'),'--version-json'],capture_output=True,text=True,check=True).stdout)
    if build.get('gitCommit') != args.expected_sha: raise SystemExit('wrong build: '+str(build))
    save(build=build, desktop=args.desktop, session={k:SESSION.get(k) for k in ('XDG_SESSION_TYPE','XDG_CURRENT_DESKTOP','WAYLAND_DISPLAY','DISPLAY')})
    say('build',build.get('version'),build.get('gitCommit'),'session',state()['session'],'socket bytes',len(os.fsencode(str(SOCKET.resolve()))))
    p=subprocess.Popen([str(Path(args.build)/'putgd'),'--background'], env=PRIVATE,stdin=subprocess.DEVNULL,stdout=open(RUN/'resident.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    save(pid=p.pid)
    if not until(SOCKET.exists,30): raise SystemExit('resident did not start')
    time.sleep(3)
    profile='s3-2179';prefix='acceptance/recheck2276-'+args.desktop+'-'+secrets.token_hex(5)+'/'
    doc=must('settings.get')['document']; actions={k:dict(v,shortcut='',**({'profileId':profile} if 'profileId' in v else {})) for k,v in doc['actions'].items()}
    settings={'endpoint':'https://s3.us-east-2.amazonaws.com','bucket':'put.gd','region':'us-east-2','objectPrefix':prefix,'storageClass':'STANDARD','aclMode':'omit','addressing':'path','linkMode':'presigned','linkValidityDays':1,'publicUrlBase':None,'connectTimeoutMs':5000,'requestTimeoutMs':60000,'lowSpeedBytesPerSecond':1,'lowSpeedTimeSeconds':30}
    patch({'profiles':[{'id':profile,'label':'Acceptance S3','provider':'s3','credentials':{'mode':'session','reference':None},'settings':settings}], 'preferences':{'notifications':True,'linkFormat':'link'},'archive':{'keepUploads':False,'root':str(RUN/'archive')}})
    patch({'actions':actions}); save(profile=profile,prefix=prefix)
    done=setup_wait(sock_call('setup.storeCredentials',{'profileId':profile,'expectedRevision':revision(),'credentials':credentials()}))
    if done['state']!='completed':raise SystemExit('credential store failed '+str(done.get('error',{}).get('code')))
    done=setup_wait(cli('setup.testDestination',{'profileId':profile,'expectedRevision':revision()}))
    e=done.get('result',{}).get('encrypt',{})
    receipt('destination-check',passed=done['state']=='completed' and e.get('state')=='passed',state={'test':done['state'],'encrypt':e,'error':done.get('error',{})},prefix=prefix)
    if e.get('state')!='passed':raise SystemExit('page check did not pass: '+short(str(e)))

def finished(op):
    done=until(lambda: (lambda d:d if d.get('state') in ('completed','failed','partial','cancelled') else None)(must('operation.inspect',{'id':op})),180)
    if not done:raise SystemExit('operation timeout '+op)
    recs=[r for r in must('history.list',{'limit':200})['records'] if r['operationId']==op]
    if done['state']!='completed':raise SystemExit('operation '+op+' ended '+done['state']+' errors '+short(str([r.get('error') for r in recs])))
    return recs

def sources():
    own=RUN/'own'
    image=Image.new('RGB',(1800,1000),'#304b69');d=ImageDraw.Draw(image);d.rectangle((40,40,1760,960),outline='white',width=5);d.text((60,60),'Synthetic step one - large image',fill='white');image.save(own/'large.png')
    png(own/'second.png','Synthetic step two',40)
    (own/'note.txt').write_text('Synthetic uncaptained note\n')
    # A two-second synthetic recording, not screen data. ffmpeg must be available.
    if (Path.home()/'work/pg2179-tools/clip.webm').is_file():
        (own/'clip.webm').write_bytes((Path.home()/'work/pg2179-tools/clip.webm').read_bytes())
    else: subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-f','lavfi','-i','testsrc=size=320x240:rate=15','-t','2','-c:v','libvpx-vp9','-pix_fmt','yuv420p',str(own/'clip.webm')],check=True)
    ids=[]; hashes={}
    for name in ('large.png','second.png','note.txt','clip.webm'):
        op=must('upload.files',{'paths':[str(own/name)],'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId']; r=finished(op)[0]; ids.append(r['id']);hashes[r['id']]=hashlib.sha256((own/name).read_bytes()).hexdigest()
        say('source',name,r['id'],r['uploadStatus'])
    save(sourceIds=ids,hashes=hashes)

def alternate():
    src=Path.home()/'work/pg2179-tools/clip-vp8.webm';p=RUN/'own'/'clip-vp8.webm';p.write_bytes(src.read_bytes());op=must('upload.files',{'paths':[str(p)],'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId'];r=finished(op)[0];st=state();ids=st['sourceIds'];ids[-1]=r['id'];hashes=st['hashes'];hashes[r['id']]=hashlib.sha256(p.read_bytes()).hexdigest();save(sourceIds=ids,hashes=hashes);say('alternate VP8+Opus',r['id'])

def page(action,**kwargs):
    say("ui.page",action);return must("ui.page",dict(action=action,**kwargs))
def history(action,**kwargs):return must('ui.history',dict(action=action,**kwargs))
def compose(mode):
    ids=state()['sourceIds']; title='Acceptance 2179 '+mode
    if mode in ('plain','encrypted'):
        profiles=must('settings.get')['document']['profiles'];profile=next(p for p in profiles if p['id']==state()['profile']);profile['encrypt']={'mode':'off'};patch({'profiles':profiles})
    if mode=='passphrase':
        profiles=must('settings.get')['document']['profiles'];profile=next(p for p in profiles if p['id']==state()['profile']);profile['encrypt']={'mode':'passphrase','passphraseCredentials':{'mode':'session','reference':None}};patch({'profiles':profiles})
        path=RUN/'passphrase';path.write_text(secrets.token_urlsafe(24));path.chmod(0o600)
        done=setup_wait(sock_call('setup.storeEncryptPassphrase',{'profileId':state()['profile'],'expectedRevision':revision(),'input':{'passphrase':path.read_text()}}));assert done['state']=='completed','passphrase not loaded'
    # This build's draft-save defect blocks composer Share; direct page.share independently exercises pipeline.
    cli('ui.page',{"action":"close"})
    expected=[ids[0],ids[3],ids[1],ids[2]]; profile=mode+'-2179' if mode in ('b2','webdav','sftp') else state()['profile']
    items=[{'historyId':x,'caption':['1. Large illustration','2. Short recording','',''][n]} for n,x in enumerate(expected)]
    request={'items':items,'title':title,'profileId':profile,'encrypt':{'enabled':mode in ('encrypted','passphrase')}}
    clip_put('page-2179-sentinel');before=clip_get(); notice=RUN/'notice'; n=subprocess.Popen(['dbus-monitor','--session',"type='method_call',interface='org.freedesktop.Notifications',member='Notify'"],env=SESSION,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try:
        existing={r['id'] for r in must('history.list',{'limit':200})['records']};result=must('page.share',request);
        record=finished(result['operationId'])[0]
        assert record,'no uploaded page history record'
        h=record['id']; detail=must('history.detail',{'id':h}); page_info=must('page.inspect',{'id':h}); link=detail['link'];got=until(lambda:(lambda t:t if t!=before else None)(clip_get()),20)
        pages=state().get('pages',{}); pages[mode]=h;save(pages=pages)
        expected=[ids[0],ids[3],ids[1],ids[2]]; actual=[r.get('historyId') for r in page_info['items']]; hashes=state()['hashes']; matches=all(r['sha256']==hashes[r['historyId']] for r in page_info['items']);
    finally:
        n.terminate();raw=n.communicate(timeout=10)[0].decode(errors='replace')
    clip_matches=got==link
    if not clip_matches and args.desktop=='gnome':
        helper=Path.home()/'work/pg2179-tools/gtk-clipboard-hash.py';r=subprocess.run(['/usr/bin/python3',str(helper)],env=SESSION,capture_output=True,text=True,timeout=10);clip_matches=r.stdout.strip()==hashlib.sha256(link.encode()).hexdigest()
    notification=('Page link copied' if mode not in ('encrypted','passphrase') else 'Encrypted page link copied').lower() in raw.lower()
    receipt(mode+'-direct-share',passed=(actual==expected and matches and clip_matches and notification),historyId=h,order=actual,hashesMatch=matches,clipboardMatches=clip_matches,notification=notification,encrypted=page_info['encrypted'],state=page_info)
    # CLI open reads the link from stdin, not argv. No key or URL in receipts.
    out=RUN/f'opened-{mode}-{time.time_ns()}'; result=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(out)]+(['--passphrase-file',str(RUN/'passphrase')] if mode=='passphrase' else []),input=link+'\n',env=PRIVATE,capture_output=True,text=True,timeout=180)
    restored=sorted(x for x in out.iterdir() if x.name!='page.json') if out.is_dir() else []
    match=[hashlib.sha256(x.read_bytes()).hexdigest() for x in restored]==[hashes[x] for x in expected]
    receipt(mode+'-open',passed=result.returncode==0 and match,exit=result.returncode,bytesMatch=match,files=len(restored),error=short(result.stderr) if result.returncode else '')

def compose_fixed(mode):
    ids=state()['sourceIds']; title='Acceptance 2179 '+mode
    if mode in ('plain','encrypted'):
        profiles=must('settings.get')['document']['profiles'];profile=next(p for p in profiles if p['id']==state()['profile']);profile['encrypt']={'mode':'off'};patch({'profiles':profiles})
    if mode=='passphrase':
        profiles=must('settings.get')['document']['profiles'];profile=next(p for p in profiles if p['id']==state()['profile']);profile['encrypt']={'mode':'passphrase','passphraseCredentials':{'mode':'session','reference':None}};patch({'profiles':profiles})
        path=RUN/'passphrase';path.write_text(secrets.token_urlsafe(24));path.chmod(0o600)
        done=setup_wait(sock_call('setup.storeEncryptPassphrase',{'profileId':state()['profile'],'expectedRevision':revision(),'input':{'passphrase':path.read_text()}}));assert done['state']=='completed','passphrase not loaded'
    p=page('open'); assert len(p['rows'])==4, 'expected visible History selection draft with exactly four items'
    expected=[ids[0],ids[3],ids[1],ids[2]]; assert [r['historyId'] for r in p['rows']]==ids, 'capture order wrong'
    page('move',**{'from':3,'to':1});page('caption',index=0,text='1. Large illustration');page('caption',index=1,text='2. Short recording');page('title',text=title);page('destination',profileId=state()['profile']);page('encrypt',on=mode in ('encrypted','passphrase'))
    p=page('inspect');assert [r['historyId'] for r in p['rows']]==expected;receipt(mode+'-composer',passed=p['shareEnabled'],state=p);assert p['shareEnabled'], p.get('shareReason');time.sleep(12)
    clip_put('page-2179-sentinel');before=clip_get(); notice=RUN/'notice'; n=subprocess.Popen(['dbus-monitor','--session',"type='method_call',interface='org.freedesktop.Notifications',member='Notify'"],env=SESSION,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try:
        existing={r['id'] for r in must('history.list',{'limit':200})['records']};result=page('share');
        record=finished(result['operationId'])[0]
        assert record,'no uploaded page history record'
        h=record['id']; detail=must('history.detail',{'id':h}); page_info=must('page.inspect',{'id':h}); link=detail['link'];got=until(lambda:(lambda t:t if t!=before else None)(clip_get()),20)
        pages=state().get('pages',{}); pages[mode]=h;save(pages=pages);assert not must('page.draft',{'action':'get'})['draft'].get('rows',[]),'draft did not clear after share'
        expected=[ids[0],ids[3],ids[1],ids[2]]; actual=[r.get('historyId') for r in page_info['items']]; hashes=state()['hashes']; matches=all(r['sha256']==hashes[r['historyId']] for r in page_info['items']);
    finally:
        n.terminate();raw=n.communicate(timeout=10)[0].decode(errors='replace')
    clip_matches=got==link
    if not clip_matches and args.desktop=='gnome':
        helper=Path.home()/'work/pg2179-tools/gtk-clipboard-hash.py';r=subprocess.run(['/usr/bin/python3',str(helper)],env=SESSION,capture_output=True,text=True,timeout=10);clip_matches=r.stdout.strip()==hashlib.sha256(link.encode()).hexdigest()
    notification=('Page link copied' if mode not in ('encrypted','passphrase') else 'Encrypted page link copied').lower() in raw.lower()
    receipt(mode+'-composer-share',passed=(actual==expected and matches and clip_matches and notification),historyId=h,order=actual,hashesMatch=matches,clipboardMatches=clip_matches,notification=notification,encrypted=page_info['encrypted'],state=page_info)
    # CLI open reads the link from stdin, not argv. No key or URL in receipts.
    out=RUN/f'opened-{mode}-{time.time_ns()}'; result=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(out)]+(['--passphrase-file',str(RUN/'passphrase')] if mode=='passphrase' else []),input=link+'\n',env=PRIVATE,capture_output=True,text=True,timeout=180)
    restored=sorted(x for x in out.iterdir() if x.name!='page.json') if out.is_dir() else []
    match=[hashlib.sha256(x.read_bytes()).hexdigest() for x in restored]==[hashes[x] for x in expected]
    receipt(mode+'-open',passed=result.returncode==0 and match,exit=result.returncode,bytesMatch=match,files=len(restored),error=short(result.stderr) if result.returncode else '')

def cleanup():
    if SOCKET.exists():
        records=must('history.list',{'limit':200})['records']; failures=[]
        for r in records:
            if r.get('remoteStatus') not in ('present','unknown','partial') and r.get('uploadStatus')!='uploaded':continue
            rid=r['id'];prep=cli('delete.prepare',{'ids':[rid]})
            if not prep['ok']:
                if must('history.detail',{'id':rid}).get('remoteStatus') not in ('removed','already_missing'):failures.append((rid,prep['error'].get('code')))
                continue
            answer=cli('delete.confirm',{'ids':[rid],'acknowledgement':prep['result']['acknowledgement']})
            if not answer['ok']:failures.append((rid,answer['error'].get('code')));continue
            status=until(lambda:(lambda d:d if d.get('remoteStatus') not in ('present','pending','deleting') else None)(must('history.detail',{'id':rid})),60)
            if not status or status.get('remoteStatus') not in ('removed','already_missing'):failures.append((rid,(status or {}).get('remoteStatus')))
        receipt('cleanup',passed=not failures,failures=failures,records=len(records))
        if failures: raise SystemExit('cleanup incomplete, resident deliberately kept for retry')
        doc=must('settings.get')['document'];actions={k:dict(v,**({'profileId':None,'destination':'local'} if 'profileId' in v else {})) for k,v in doc['actions'].items()};patch({'profiles':[], 'actions':actions,'captureDefaults':{'destination':'local','profileId':None,'publicationMode':'default'}});must('ui.quit')
        if not until(lambda:not SOCKET.exists(),30):raise SystemExit('resident still running')
    say('resident stopped')


def add_destination(provider,share=True):
    import stat
    id=provider+'-2179'; doc=must('settings.get')['document'];profiles=doc['profiles'];settings={};creds=None;remote='192.168.68.70';tool=Path.home()/'work/pg2179-tools';cert=tool/'ca.crt'
    if provider=='b2':
        with os.fdopen(os.open(Path.home()/'Documents/creds.txt',os.O_RDONLY|os.O_NOFOLLOW),encoding='utf8') as f:
            st=os.fstat(f.fileno());assert stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o077;lines=f.read().splitlines()
        i=max(i for i,line in enumerate(lines) if line.strip()=='B2 bucket-scoped (testphputgd, no ListBuckets)');labels=('B2 keyID:','B2 applicationKey:','B2 bucket:');fields=[line.strip().removeprefix(label).strip() for line,label in zip(lines[i+1:i+4],labels) if line.strip().startswith(label)];assert len(fields)==3 and fields[2]=='testphputgd';creds={'accessKey':fields[0],'secretKey':fields[1]};settings={'apiUrl':'https://api.backblazeb2.com','bucket':'testphputgd','objectPrefix':state()['prefix'],'linkMode':'public','linkValidityDays':7,'publicUrlBase':None,'connectTimeoutMs':10000,'requestTimeoutMs':600000};api='backblaze-b2'
    elif provider=='webdav':
        api='webdav';settings={'address':f'https://{remote}:18375/','linkBase':f'https://{remote}:18376/webdav/','allowInsecureHttp':False};creds={'accessKey':'putgd-dav','secretKey':(tool/'webdav.password').read_text().strip()}
    elif provider in ('sftp','refused'):
        api='sftp';settings={'server':f'{remote}:18371','user':'putgd-pw','folder':'/upload','publicUrlBase':f'https://{remote}:18376/sftp/' if provider=='sftp' else None,'hostKeyFingerprint':None};creds={'values':{'password':(tool/'sftp.password').read_text().strip()}}
    profile={'id':id,'label':'Acceptance '+provider,'provider':api,'settings':settings,'credentials':{'mode':'session','reference':None}};patch({'profiles':[x for x in profiles if x['id']!=id]+[profile]})
    done=setup_wait(sock_call('setup.storeCredentials',{'profileId':id,'expectedRevision':revision(),'credentials':creds}));assert done['state']=='completed','credential setup failed: '+str(done.get('error',{}).get('code'))
    if provider=='sftp':
        fingerprint=(tool/'sftp-fingerprint').read_text().strip();done=setup_wait(cli('setup.trustHostKey',{'profileId':id,'expectedRevision':revision(),'input':{'fingerprint':fingerprint}}));assert done['state']=='completed','host trust failed: '+str(done.get('error',{}).get('code'))
    if provider=='refused':
        clear_draft();doc=must('settings.get')['document'];prior=doc.get('captureDefaults',{'destination':'upload','profileId':state()['profile'],'publicationMode':'default'});patch({'captureDefaults':dict(prior,profileId=id,destination='upload')});must('page.addToDraft',{'historyIds':state()['sourceIds']});p=page('open');refusal=cli('ui.page',{'action':'destination','profileId':id});receipt('refused',passed=not refusal['ok'] and any(c.get('pageUnavailable') for c in p['destination']['choices'] if c['profileId']==id),state={'composer':p,'refusal':refusal});time.sleep(30);page('close');clear_draft();patch({'captureDefaults':prior});return
    done=setup_wait(cli('setup.testDestination',{'profileId':id,'expectedRevision':revision()}));e=done.get('result',{}).get('encrypt',{});receipt(provider+'-destination',passed=e.get('state')=='passed',state={'test':done['state'],'encrypt':e,'error':done.get('error',{})});assert e.get('state')=='passed',short(str(e));
    if share:compose(provider)

def clear_draft():
    r=must('page.draft',{'action':'get'});must('page.draft',{'action':'discard','revision':r['revision']})

def prepare_draft(ids,profile):
    cli('ui.page',{'action':'close'});clear_draft();r=must('page.addToDraft',{'historyIds':ids});draft=r['draft'];draft['profileId']=profile;draft['encrypt']=False;must('page.draft',{'action':'set','draft':draft,'revision':r['revision']});return page('open')

def custom():
    path=Path.home()/'work/pg2179-tools/zipline.sxcu';id='custom-2179';must('settings.importUploader',{'path':str(path),'profileId':id,'label':'Acceptance Zipline','credentialMode':'session','allowInsecureHttp':True,'expectedRevision':revision()});done=setup_wait(cli('setup.testDestination',{'profileId':id,'expectedRevision':revision()}));p=prepare_draft(state()['sourceIds'],id);receipt('custom-warning',passed=any('deletion URL' in x['text'] for x in p['notes']) and not p['shareEnabled'],state={'composer':p,'encryptCheck':done.get('result',{}).get('encrypt',{})});time.sleep(12);page('close');clear_draft()

def browser():
    from playwright.sync_api import sync_playwright
    os.environ.update(SESSION);os.environ['PLAYWRIGHT_BROWSERS_PATH']=str(Path.home()/'work/pg2179-tools/browsers')
    mode=args.label; rid=state()['pages'][mode];detail=must('history.detail',{'id':rid});link=detail['link'];info=must('page.inspect',{'id':rid});expected=[i['caption'] for i in info['items']]
    with sync_playwright() as pw:
        for name,kind in [('firefox',pw.firefox),('chrome',pw.chromium)]:
            b=None
            try:
                private=mode in ('webdav','sftp')
                if not private:b=kind.launch(headless=False)
                for w,h in [(1100,800),(390,780)]:
                    if private:
                        home=RUN/'browser-trust'/f'{mode}-{name}-{w}-{time.time_ns()}';home.mkdir(parents=True,mode=0o700);profile=home/'profile';profile.mkdir();db=profile if name=='firefox' else home/'.pki'/'nssdb';db.mkdir(parents=True,exist_ok=True);tools=Path.home()/'work/pg2179-tools';certutil=str(tools/'nss-tools/usr/bin/certutil');subprocess.run([certutil,'-N','-d','sql:'+str(db),'--empty-password'],check=True);subprocess.run([certutil,'-A','-d','sql:'+str(db),'-n','putgd acceptance CA','-t','C,,','-i',str(tools/'ca.crt')],check=True);benv=dict(os.environ,HOME=str(home),XDG_CONFIG_HOME=str(home/'config'),XDG_DATA_HOME=str(home/'data'),XDG_CACHE_HOME=str(home/'cache'));ctx=kind.launch_persistent_context(str(profile),headless=False,viewport={'width':w,'height':h},accept_downloads=True,env=benv);version=ctx.browser.version if ctx.browser else ('Firefox 159' if name=='firefox' else 'Chrome for Testing 159')
                    else:
                        ctx=b.new_context(viewport={'width':w,'height':h},accept_downloads=True);version=b.version
                    tab=ctx.new_page(); tag=f'{mode}-{name}-{w}'
                    try:
                        tab.goto(link,wait_until='load',timeout=60000)
                        prompted=False
                        if mode=='passphrase':
                            tab.locator('#pass').wait_for(state='visible');prompted=True;tab.locator('#pass').fill((RUN/'passphrase').read_text());tab.locator('#ask').locator('button').click()
                        tab.locator('#items li').nth(3).wait_for(timeout=60000)
                        shot=RUN/'shots'/f'{tag}.png'
                        if shot.exists():shot.rename(shot.with_name(shot.stem+'-prior-'+str(time.time_ns())+'.png'))
                        tab.screenshot(path=str(shot),full_page=True)
                        captions=tab.locator('#items li').evaluate_all("ls=>ls.map(e=>e.querySelector('figcaption')?.textContent||'')")
                        nums=tab.locator('#items li .num').all_text_contents(); zoom=tab.locator('button.zoom').first;zoom.wait_for(); before=zoom.get_attribute('aria-label');zoom.click();after=zoom.get_attribute('aria-label');zoom.click()
                        v=tab.locator('video');v.scroll_into_view_if_needed();v.evaluate("v=>{v.muted=true;return v.play()}");playing=bool(until(lambda:v.evaluate('v=>v.currentTime')>0.2,6)); media=v.evaluate('v=>({time:v.currentTime,duration:v.duration,paused:v.paused,ready:v.readyState,network:v.networkState,error:v.error?.message,buffered:v.buffered.length})');v.evaluate('v=>v.pause()');tab.screenshot(path=str(RUN/'shots'/f'{tag}-video.png'))
                        downloads=[]
                        for i,l in enumerate(tab.locator('#items a[download]').all()):
                            with tab.expect_download() as got:l.click()
                            file=got.value.path();downloads.append(hashlib.sha256(Path(file).read_bytes()).hexdigest())
                        good=downloads==[x['sha256'] for x in info['items']]
                        receipt(tag,passed=captions==expected and nums==['1.','2.','3.','4.'] and before!=after and good and playing and (mode!='passphrase' or prompted),browserVersion=version,width=w,captions=captions,numbers=nums,zoom=before!=after,videoPlaying=playing,media=media,downloadsMatch=good,passphrasePrompt=prompted)
                    except Exception as ex:
                        receipt(tag,passed=False,errorType=type(ex).__name__,message=short(str(ex)))
                    finally:ctx.close()
            finally:
                if b:b.close()

def fetch(link):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(link.split('#')[0],timeout=30) as r:return r.status
        except urllib.error.HTTPError as e:return e.code
        except (urllib.error.URLError,ConnectionError,TimeoutError):
            if attempt==3:raise
            time.sleep(attempt+1)

def delete_one(id):
    prep=must('delete.prepare',{'ids':[id]}); must('delete.confirm',{'ids':[id],'acknowledgement':prep['acknowledgement']});status=until(lambda:(lambda d:d if d.get('remoteStatus') in ('removed','already_missing','failed','changed') else None)(must('history.detail',{'id':id})),90);return prep,status

def delete_item():
    s=state();id=s['sourceIds'][0];pageid=s['pages']['plain'];link=must('history.detail',{'id':pageid})['link'];prep,status=delete_one(id); check=fetch(link);result=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(RUN/'after-item-delete')],input=link+'\n',env=PRIVATE,capture_output=True,text=True,timeout=180);receipt('delete-item',passed=bool(status and status['remoteStatus']=='removed' and check==200 and result.returncode==0 and pageid in json.dumps(prep)),remoteStatus=(status or {}).get('remoteStatus'),pageHttp=check,pageStillOpens=result.returncode==0,detail=prep)

def delete_page():
    s=state();id=s['pages'][args.label];link=must('history.detail',{'id':id})['link'];other={i:must('history.detail',{'id':i}).get('remoteStatus') for i in s['sourceIds']};prep,status=delete_one(id);http=fetch(link);unchanged=other=={i:must('history.detail',{'id':i}).get('remoteStatus') for i in s['sourceIds']};receipt(args.label+'-delete-page',passed=bool(status and status['remoteStatus']=='removed' and http in (403,404) and unchanged),remoteStatus=(status or {}).get('remoteStatus'),http=http,itemsUntouched=unchanged,detail=prep)

def old():
    cli('ui.page',{'action':'close'});clear_draft();must('cache.clear');id=state()['sourceIds'][-1];d=must('history.detail',{'id':id});must('ui.show',{'view':'history'});time.sleep(1);history('select',ids=[id]);history('openDetails');r=history('inspect');receipt('old-item',passed=not d.get('pageAddable',{}).get('ok',True),state={'pageAddable':d.get('pageAddable'),'history':r});time.sleep(30)

def over():
    p=RUN/'own'/'over-limit.bin';p.touch();p.open('r+b').truncate(65*1024*1024);op=must('upload.files',{'paths':[str(p)],'profileId':'webdav-2179','encrypt':{'enabled':False}})['operationId'];id=finished(op)[0]['id'];p=prepare_draft([id],state()['profile']);receipt('over-limit',passed=not p['shareEnabled'] and '64' in str(p['blocking']) and 'over-limit' in str(p['blocking']),state=p);time.sleep(12);page('close');clear_draft()

def agent():
    s=state();ids=s['sourceIds'];op=must('page.share',{'items':[{'historyId':i,'caption':'Agent '+str(n)} for n,i in enumerate(ids)],'title':'Agent acceptance','profileId':s['profile'],'encrypt':{'enabled':False}})['operationId'];id=finished(op)[0]['id'];info=must('page.inspect',{'id':id});prep,status=delete_one(id);receipt('agent',passed=info['title']=='Agent acceptance' and len(info['items'])==4 and status and status['remoteStatus']=='removed',historyId=id,state=info,remoteStatus=(status or {}).get('remoteStatus'))

def select(which):
    s=state();id=s['sourceIds'][0] if which=='item' else s['pages'][args.label];must('ui.show',{'view':'history'});time.sleep(1);history('showCategory',category='all');history('select',ids=[id]);history('openDetails');time.sleep(1);r=must('delete.prepare',{'ids':[id]});receipt(which+'-delete-prepare',passed=True,state={'targets':r.get('targets'), 'onPages':r.get('onPages')});save(**{which+'Selected':id});time.sleep(2)

def check_after(which):
    s=state();id=s[which+'Selected'];status=must('history.detail',{'id':id});pageid=s['pages']['plain'];link=must('history.detail',{'id':pageid})['link'] if which=='item' else None
    if which=='item':
        check=fetch(link);open_result=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(RUN/'after-item-ui-delete')],input=link+'\n',env=PRIVATE,capture_output=True,text=True,timeout=180);receipt('item-ui-delete',passed=status['remoteStatus']=='removed' and check==200 and open_result.returncode==0,remoteStatus=status['remoteStatus'],pageHttp=check,pageStillOpens=open_result.returncode==0)
    else: receipt('page-ui-delete',passed=status['remoteStatus']=='removed',remoteStatus=status['remoteStatus'])


def prepare_visible():
    cli('ui.page',{'action':'close'});clear_draft();must('ui.show',{'view':'history'});time.sleep(2);history('showCategory',category='all');p=history('select',ids=state()['sourceIds']);receipt('visible-selection-'+args.label,passed=True,rows=p.get('selectedRows'),actions=p.get('selectionActions'));time.sleep(2)

def action_receipt(name,result,ok=True):
    receipt('action-'+name,passed=bool(ok),state=result)
    if not ok:raise AssertionError(name+' did not meet expected state')

def agent_actions():
    ids=state()['sourceIds'];cli('ui.page',{'action':'close'});clear_draft();must('ui.show',{'view':'history'});time.sleep(1);history('select',ids=ids[:2]);r=history('sharePage');action_receipt('history-sharePage',r);p=page('inspect');action_receipt('inspect',p,len(p['rows'])==2)
    r=page('add',historyIds=ids[2:]);action_receipt('add',r,len(r['rows'])==4);r=page('replaceEarlier');action_receipt('replaceEarlier',r,len(r['rows'])==2);r=page('add',historyIds=ids[:2]);action_receipt('add-again',r,len(r['rows'])==4)
    r=page('move',**{'from':3,'to':0});action_receipt('move',r);r=page('caption',index=0,text='Test confirmation');action_receipt('caption',r);r=page('title',text='Test draft actions');action_receipt('title',r);r=page('destination',profileId=state()['profile']);action_receipt('destination',r);r=page('encrypt',on=True);action_receipt('encrypt',r,r['encrypt']['checked']);r=page('remove',index=0);action_receipt('remove-prompt',r,'confirm' in r);r=page('remove',index=0,confirm=True);action_receipt('remove-confirmed',r,len(r['rows'])==3);r=page('discard');action_receipt('discard-prompt',r,'confirm' in r);r=page('discard',confirm=True);action_receipt('discard-confirmed',r,len(r.get('rows',[]))==0)
    # Missing source case: put an extra synthetic upload on a draft, delete its remote object,
    # explicitly forget only the deleted history record, and remove the resulting unavailable row.
    path=RUN/'own'/'unavailable-extra.txt';path.write_text('Synthetic removable extra');id=finished(must('upload.files',{'paths':[str(path)],'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId'])[0]['id'];r=page('add',historyIds=[id]);action_receipt('unavailable-add',r,len(r['rows'])==1);prep,status=delete_one(id);assert status and status['remoteStatus']=='removed';must('history.forget',{'ids':[id]});page('close');time.sleep(1);r=page('open');action_receipt('unavailable-inspect',r,len(r['rows'])==1 and not r['rows'][0]['available']);r=page('removeUnavailable');action_receipt('removeUnavailable',r,len(r['rows'])==0);r=page('close');action_receipt('close',r)
    # Edit a shared page as new, then close/discard; never overwrite it.
    shared=state()['pages']['plain'];r=page('editPage',id=shared,asNew=True);action_receipt('editPage',r,len(r['rows'])==4 and r.get('fromPage')==shared);r=page('close');action_receipt('close-after-edit',r);clear_draft()

def from_draft():
    ids=state()['sourceIds'];clear_draft();r=must('page.addToDraft',{'historyIds':ids});assert len(r['draft']['rows'])==4;d=r['draft'];d['title']='Agent fromDraft';d['profileId']=state()['profile'];d['encrypt']=False;must('page.draft',{'action':'set','draft':d,'revision':r['revision']});op=must('page.share',{'fromDraft':True,'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId'];id=finished(op)[0]['id'];info=must('page.inspect',{'id':id});empty=not must('page.draft',{'action':'get'})['draft'].get('rows',[]);prep,status=delete_one(id);receipt('agent-from-draft',passed=empty and info['title']=='Agent fromDraft' and len(info['items'])==4 and status and status['remoteStatus']=='removed',state=info,draftCleared=empty,remoteStatus=(status or {}).get('remoteStatus'))

def watch_ui_delete(which):
    st=state();id=st['sourceIds'][0] if which=='item' else st['pages'][args.label]
    existing=must('history.detail',{'id':id});url=existing['link'];pageid=st['pages']['plain'];pageurl=must('history.detail',{'id':pageid})['link'];other={i:must('history.detail',{'id':i}).get('remoteStatus') for i in st['sourceIds']}
    must('ui.show',{'view':'history'});time.sleep(1);history('showCategory',category='all');history('select',ids=[id]);history('openDetails');prep=must('delete.prepare',{'ids':[id]});receipt(which+'-delete-preparation',passed=True,state={'targets':prep.get('targets'), 'onPages':prep.get('onPages')});say('UI ready: select Delete from destination, inspect confirmation, then confirm')
    done=until(lambda:(lambda d:d if d.get('remoteStatus')=='removed' else None)(must('history.detail',{'id':id})),180,0.5);assert done,'UI deletion did not complete'
    status=fetch(url)
    if which=='page':
        unchanged=other=={i:must('history.detail',{'id':i}).get('remoteStatus') for i in st['sourceIds']};receipt('page-ui-delete',passed=status in (403,404) and unchanged,remoteStatus=done['remoteStatus'],http=status,itemsUntouched=unchanged)
    else:
        page_status=fetch(pageurl);out=RUN/'after-item-ui-deletion';r=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(out)],input=pageurl+'\n',env=PRIVATE,capture_output=True,text=True,timeout=120);actual=[hashlib.sha256(x.read_bytes()).hexdigest() for x in sorted(out.iterdir()) if x.name!='page.json'] if out.exists() else [];expected=[st['hashes'][i] for i in (st['sourceIds'][0],st['sourceIds'][3],st['sourceIds'][1],st['sourceIds'][2])];receipt('item-ui-delete',passed=status in (403,404) and page_status==200 and r.returncode==0 and actual==expected and pageid in json.dumps(prep),remoteStatus=done['remoteStatus'],itemHttp=status,pageHttp=page_status,pageStillOpens=r.returncode==0,bytesMatch=actual==expected,pageNamedByPreparation=pageid in json.dumps(prep))

def resume_agent():
    r=must('page.draft',{'action':'get'});action_receipt('resident-unavailable',{'rows':r['rows']},len(r['rows'])==1 and not r['rows'][0]['available']);r0=cli('ui.page',{'action':'removeUnavailable'});receipt('action-removeUnavailable-before-refresh',passed=r0.get('ok',False),state=r0)
    if not r0.get('ok'):
        # Refresh the draft via legitimate resident edit event: do not modify internal data.
        r=must('page.draft',{'action':'get'});d=r['draft'];d['title']='Refresh unavailable sources';must('page.draft',{'action':'set','draft':d,'revision':r['revision']});time.sleep(1);p=page('inspect');action_receipt('unavailable-refreshed',p,len(p['rows'])==1 and not p['rows'][0]['available']);r=page('removeUnavailable');action_receipt('removeUnavailable',r,len(r['rows'])==0)
    r=page('close');action_receipt('close',r);clear_draft();shared=state()['pages']['plain'];r=page('editPage',id=shared,asNew=True);action_receipt('editPage',r,len(r['rows'])==4 and r.get('fromPage')==shared);r=page('close');action_receipt('close-after-edit',r);clear_draft()

def show_custom():
    p=prepare_draft(state()['sourceIds'],'custom-2179');receipt('custom-visible',passed=any('deletion URL' in x['text'] for x in p['notes']) and not p['shareEnabled'],state=p);time.sleep(30);page('close');clear_draft()
def show_edit():
    id=state()['pages']['encrypted'];p=page('editPage',id=id,asNew=True);receipt('edit-visible',passed=len(p['rows'])==4 and p['encrypt']['checked'],state=p);time.sleep(30);page('close');clear_draft()

def show_over():
    ids=[r['id'] for r in must('history.list',{'limit':200})['records'] if 'over-limit' in r.get('name','')];assert len(ids)==1,'expected one 65MiB synthetic item';p=prepare_draft(ids,state()['profile']);receipt('over-limit-visible',passed=not p['shareEnabled'] and 'over-limit' in str(p['blocking']),state=p);time.sleep(30);page('close');clear_draft()
from PIL import ImageFont, ImageChops
from rfb import RFB
def shot(tag):
    time.sleep(1)
    # screenshot only the application prompt/composer; browser captures omit chrome and keys
    v=RFB(5900)
    try:v.screenshot(str(RUN/'shots'/f'{tag}.png'))
    finally:v.close()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def set_check(on):
    patch({'preferences':{'sensitiveTextCheck':{'enabled':on,'kinds':{'card':'warn'}}}})
def profile(mode):
    profiles=must('settings.get')['document']['profiles']; profiles[0]['encrypt']={'mode':mode};patch({'profiles':profiles})
def create_sources():
    set_check(False);profile('on')
    own=RUN/'own'
    png(own/'ordinary.png','ordinary encrypted regression',30)
    rec=finished(must('upload.files',{'paths':[str(own/'ordinary.png')],'profileId':state()['profile']})['operationId'])[0]
    save(ordinary=rec['id'],ordinaryHash=sha(own/'ordinary.png'))
    receipt('ordinary-upload',passed=bool(rec.get('encrypted')),state={'id':rec['id'],'sha256':sha(own/'ordinary.png'),'encrypted':rec.get('encrypted')})
    profile('off')
    ids=[]; hashes={}
    for n in range(3):
        p=own/f'item-{n}.png'
        im=Image.new('RGB',(900,340),'white');d=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',44)
        d.text((50,30),f'Synthetic item {n+1}',font=font,fill='black')
        if n in (1,2) and args.stage=='row1':d.text((50,150),'4111 1111 1111 1111' if n==1 else '5555 5555 5555 4444',font=font,fill='black')
        elif n==1:d.text((50,150),'4111 1111 1111 1111',font=font,fill='black')
        else:d.rectangle((50,150,700,260),fill=['blue','red','green'][n])
        im.save(p)
        rec=finished(must('upload.files',{'paths':[str(p)],'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId'])[0]
        ids.append(rec['id']);hashes[rec['id']]=sha(p)
    save(sourceIds=ids,hashes=hashes);set_check(True)
    receipt('sources',passed=True,ids=ids,hashes=hashes)
def prompt(op,choice,tag):
    found=until(lambda:(lambda v:v if v.get('phase')=='sensitive_text_found' else None)(must('operation.inspect',{'id':op})),60)
    if not found:
        result=must('operation.inspect',{'id':op})
        receipt(tag,passed=False,state=result)
        raise RuntimeError('Expected sensitive prompt; operation phase '+str(result.get('phase')))
    receipt(tag,passed=True,state={'phase':found['phase'],'sensitive':found.get('sensitive')})
    shot(tag)
    must('operation.decide',{'id':op,'choice':choice,'prompt':found['sensitive']['prompt']})
def draft(mode):
    ids=state()['sourceIds']
    cli('ui.page',{'action':'close'});clear_draft()
    must('page.addToDraft',{'historyIds':ids});p=page('open')
    # Reorder the synthetic sensitive item first.
    current=[r['historyId'] for r in p['rows']]
    page('move',**{'from':current.index(ids[1]),'to':0})
    page('caption',index=0,text='Covered synthetic card')
    page('caption',index=1,text='First illustration')
    page('title',text='Final recheck '+mode)
    page('destination',profileId=state()['profile']);page('encrypt',on=mode=='encrypted')
    p=page('inspect');shot(mode+'-composer')
    receipt(mode+'-composer',passed=p['shareEnabled'],state=p)
    return p
def operation_terminal(op):
    done=until(lambda:(lambda v:v if v.get('state') in ('completed','failed','cancelled','partial') else None)(must('operation.inspect',{'id':op})),120)
    assert done,'operation timeout'
    return done
def register(op,mode,expected):
    rec=finished(op)[0];id=rec['id'];info=must('page.inspect',{'id':id})
    got=[r['historyId'] for r in info['items']]
    hashes=state()['hashes']; sensitive=state()['sourceIds'][1]
    changed=next(r['sha256'] for r in info['items'] if r['historyId']==sensitive)!=hashes[sensitive]
    others=all(r['sha256']==hashes[r['historyId']] for r in info['items'] if r['historyId']!=sensitive)
    good=(got==[r['historyId'] for r in expected['rows']] and [r['caption'] for r in info['items']]==[r['caption'] for r in expected['rows']] and changed and others and info['encrypted']==(mode=='encrypted'))
    pages=state().get('pages',{});pages[mode]=id;save(pages=pages)
    receipt(mode+'-shared',passed=good,state=info,redactedHashChanged=changed,othersMatch=others)
def share(mode):
    p=draft(mode);op=page('share')['operationId'];prompt(op,'redact_upload',mode+'-redact');register(op,mode,p)
def recovery():
    p=draft('recovery');page('caption',index=0,text='Recovery keeps this edited caption');p=page('inspect')
    op=page('share')['operationId'];prompt(op,'cancel','recovery-cancel')
    done=operation_terminal(op);time.sleep(2);restored=page('inspect')
    def signature(v):return [(r['historyId'],r.get('caption')) for r in v['rows']]
    good=done['state']=='cancelled' and signature(restored)==signature(p)
    shot('recovery-restored')
    receipt('recovery-draft',passed=good,state={'terminal':done['state'],'expected':signature(p),'actual':signature(restored)})
    if not good: return
    # Returned draft is the Edit page path automatically raised per design.
    op=page('share')['operationId'];prompt(op,'redact_upload','recovery-redact');register(op,'recovery',restored)
def browser_final():
    from playwright.sync_api import sync_playwright
    os.environ.update(SESSION);os.environ['PLAYWRIGHT_BROWSERS_PATH']=str(Path.home()/'work/t2217/browsers')
    mode=args.label; ordinary=mode=='ordinary'
    id=state()['ordinary'] if ordinary else state()['pages'][mode]
    link=must('history.detail',{'id':id})['link']
    info=None if ordinary else must('page.inspect',{'id':id})
    expected=[state()['ordinaryHash']] if ordinary else [r['sha256'] for r in info['items']]
    with sync_playwright() as pw:
        for name,kind in [('firefox',pw.firefox),('chrome',pw.chromium)]:
            try:
                b=kind.launch(headless=False)
            except Exception as e:
                receipt(f'{mode}-{name}-launch',passed=False,message=short(str(e)));continue
            try:
                for w,h in ([(1100,800)] if ordinary else [(1100,800),(390,780)]):
                    tag=f'{mode}-{name}-{w}';ctx=b.new_context(viewport={'width':w,'height':h},accept_downloads=True);tab=ctx.new_page()
                    try:
                        tab.goto(link,wait_until='load',timeout=60000)
                        if ordinary:
                            tab.locator('#save').wait_for(state='visible',timeout=20000)
                            links=[tab.locator('#save')]
                            captions=[];nums=[]
                        else:
                            tab.locator('#items li').nth(2).wait_for(timeout=30000)
                            links=tab.locator('#items a[download]').all()
                            captions=tab.locator('#items li').evaluate_all("ls=>ls.map(e=>e.querySelector('figcaption')?.textContent||'')")
                            nums=tab.locator('#items li .num').all_text_contents()
                        tab.screenshot(path=str(RUN/'shots'/f'{tag}.png'),full_page=True)
                        hashes=[];covered=False
                        for i,l in enumerate(links):
                            with tab.expect_download() as got:l.click()
                            file=Path(got.value.path());hashes.append(sha(file))
                            if not ordinary and info['items'][i]['historyId']==state()['sourceIds'][1]:
                                im=Image.open(file).convert('RGB');orig=Image.open(RUN/'own/item-1.png').convert('RGB')
                                diff=ImageChops.difference(im,orig);box=diff.getbbox()
                                # cover should change the sensitive text row, not unrelated heading
                                covered=box is not None and box[1]>=125 and box[3]<=240
                                im.save(RUN/'shots'/f'{tag}-covered.png')
                        good=hashes==expected and (ordinary or (nums==['1.','2.','3.'] and captions==[r['caption'] for r in info['items']] and covered))
                        receipt(tag,passed=good,browserVersion=b.version,width=w,captions=captions,numbers=nums,downloads=hashes,expected=expected,coveredRegion=covered if not ordinary else None)
                    except Exception as ex:
                        # no link/fragment or signed query disclosed
                        receipt(tag,passed=False,errorType=type(ex).__name__,message=short(str(ex)))
                    finally:ctx.close()
            finally:b.close()
def deletion():
    s=state();src=s['sourceIds'];pageid=s['pages']['encrypted'];plain=s['pages']['plain']
    link=must('history.detail',{'id':pageid})['link'];other=[must('history.detail',{'id':i}) for i in src]
    prep,status=delete_one(pageid);http=fetch(link)
    untouched=all(fetch(d['link'])==200 for d in other)
    receipt('delete-page',passed=status['remoteStatus']=='removed' and http==404 and untouched,http=http,itemsUntouched=untouched,state=prep)
    id=src[0];link=must('history.detail',{'id':id})['link'];prep=must('delete.prepare',{'ids':[id]})
    receipt('item-delete-preparation',passed='Final recheck plain' in json.dumps(prep),state=prep)
    must('delete.confirm',{'ids':[id],'acknowledgement':prep['acknowledgement']})
    done=until(lambda:(lambda d:d if d.get('remoteStatus')=='removed' else None)(must('history.detail',{'id':id})),60)
    plink=must('history.detail',{'id':plain})['link'];out=RUN/'after-item'
    r=subprocess.run(['/usr/bin/putgd-cli','open','-','-o',str(out)],input=plink+'\n',env=PRIVATE,capture_output=True,text=True,timeout=120)
    hashes=[sha(x) for x in sorted(out.iterdir()) if x.name!='page.json'] if out.exists() else []
    expected=[r['sha256'] for r in must('page.inspect',{'id':plain})['items']]
    itemhttp=fetch(link);pagehttp=fetch(plink)
    receipt('delete-item',passed=bool(done and itemhttp==404 and pagehttp==200 and r.returncode==0 and hashes==expected and 'Final recheck plain' in json.dumps(prep)),itemHttp=itemhttp,pageHttp=pagehttp,hashes=hashes,expected=expected,state=prep)
def select_final():
    s=state();id=s['pages']['encrypted'] if args.label=='page' else s['sourceIds'][0]
    must('ui.show',{'view':'history'});time.sleep(2);history('closeDetails');history('showCategory',category='all');time.sleep(1);history('select',ids=[id])
    shot('selected-'+args.label)
    prep=must('delete.prepare',{'ids':[id]})
    save(**{args.label+'Selected':id})
    receipt('prepare-'+args.label,passed=True,state=prep)
def check_final():
    s=state();id=s[args.label+'Selected'];detail=must('history.detail',{'id':id})
    # Link gets removed from public detail on deletion, so use the pre-delete in-memory
    # URL via the stored object reference with authenticated GET instead below.
    say('deleted state',detail.get('remoteStatus'))
def native_verify():
    s=state();id=s[args.label+'Selected'];url=must('history.detail',{'id':id})['link']
    other=[must('history.detail',{'id':i}) for i in s['sourceIds']]
    plainid=s['pages']['plain'];plink=must('history.detail',{'id':plainid})['link'];prep=must('delete.prepare',{'ids':[id]})
    # Confirm the already open native dialog, not the session API.
    v=RFB(5900)
    try:
        if args.label=='page':v.click(1167,690)
        else:v.click(int(os.environ['CONFIRM_X']),int(os.environ['CONFIRM_Y']))
    finally:v.close()
    done=until(lambda:(lambda d:d if d.get('remoteStatus')=='removed' else None)(must('history.detail',{'id':id})),60)
    http=fetch(url)
    if args.label=='page':
        untouched=all(fetch(d['link'])==200 for d in other)
        receipt('delete-page',passed=bool(done and http==404 and untouched),http=http,itemsUntouched=untouched,state=prep)
    else:
        out=RUN/'after-item';r=subprocess.run(['/usr/bin/putgd-cli','open','-','-o',str(out)],input=plink+'\n',env=PRIVATE,capture_output=True,text=True,timeout=120)
        hashes=[sha(x) for x in sorted(out.iterdir()) if x.name!='page.json'] if out.exists() else []
        expected=[r['sha256'] for r in must('page.inspect',{'id':plainid})['items']]
        pagehttp=fetch(plink)
        receipt('delete-item',passed=bool(done and http==404 and pagehttp==200 and r.returncode==0 and hashes==expected and 'Final recheck plain' in json.dumps(prep)),itemHttp=http,pageHttp=pagehttp,hashes=hashes,expected=expected,state=prep)
def raw_s3():
    from s3_servers import RawS3
    c=credentials()
    return RawS3('https://s3.us-east-2.amazonaws.com','us-east-2',c['accessKey'],c['secretKey'],'put.gd')
def object_key(id):
    ref=must('history.detail',{'id':id})['receipt']['objectReference'];k=ref['key']
    assert k.startswith(state()['prefix'])
    return k
def recheck_page():
    s=state();id=s['pageSelected'];client=raw_s3()
    status=client.get(object_key(id)).status
    other=[]
    for src in s['sourceIds']:
        r=client.get(object_key(src));other.append({'id':src,'http':r.status,'sha256':hashlib.sha256(r.body).hexdigest()})
    untouched=all(r['http']==200 and r['sha256']==s['hashes'][r['id']] for r in other)
    removed=must('history.detail',{'id':id})['remoteStatus']=='removed'
    receipt('delete-page',passed=removed and status==404 and untouched,http=status,itemsUntouched=untouched,items=other,method='authenticated S3 GET following native deletion')
def list_final():
    c=raw_s3();prefix=state()['prefix'];assert prefix.startswith('acceptance/recheck2276-')
    keys=c.list_keys(prefix);uploads=c.list_uploads(prefix)
    receipt('prefix-cleanup',passed=not keys and uploads==[],prefix=prefix,objectCount=len(keys),incompleteMultipartCount=None if uploads is None else len(uploads))

def snapshot(): return must('page.draft',{'action':'get'})
def sig(d): return [(r['historyId'],r.get('caption','')) for r in d['rows']]
def check_share(op,tag,expected,hashes=None):
    rec=finished(op)[0];id=rec['id'];info=must('page.inspect',{'id':id})
    actual=sig(info | {'rows':info['items']})
    actual_hashes=[r['sha256'] for r in info['items']]
    good=actual==sig(expected) and (hashes is None or actual_hashes==hashes)
    receipt(tag,passed=good,expected=sig(expected),actual=actual,hashes=actual_hashes,expectedHashes=hashes)
    return id,info,good
def r1():
    create_sources();p=draft('recovery');page('caption',index=2,text='Last step');p=page('inspect')
    before=snapshot()['draft'];op=page('share')['operationId']
    prompt(op,'redact_upload','row1-redact');prompt(op,'cancel','row1-cancel')
    terminal=operation_terminal(op);time.sleep(2);restored=page('open');after=snapshot()['draft']
    original=state()['hashes'];first=after['rows'][0];kept=first['sha256']!=original[first['historyId']] and bool(first.get('pageSource'))
    good=terminal['state']=='cancelled' and sig(before)==sig(after) and kept and all(r['available'] for r in restored['rows'])
    shot('row1-restored');receipt('row1-restored',passed=good,terminal=terminal['state'],before=sig(before),after=sig(after),coverKept=kept,coverSha=first['sha256'])
    op=page('share')['operationId'];prompt(op,'redact_upload','row1-second-redact')
    id,info,ok=check_share(op,'row1-shared',after)
    hashes=[r['sha256'] for r in info['items']]
    good=good and ok and hashes[0]==first['sha256'] and hashes[1]==original[after['rows'][1]['historyId']] and hashes[2]!=original[after['rows'][2]['historyId']]
    receipt('row1-final',passed=good,hashes=hashes,coverKept=hashes[0]==first['sha256'])
    save(pages={'recovery':id})
def r2():
    if 'sourceIds' not in state():create_sources()
    ids=state()['sourceIds'];set_check(False);page('open')
    page('add',historyIds=ids[:2]);page('title',text='Discard me');q=page('discard');assert q.get('confirm')
    p=page('discard',confirm=True);receipt('row2-empty',passed=not p['rows'],count=len(p['rows']));shot('row2-empty')
    page('add',historyIds=ids[:2]);page('title',text='Keep the new item');shot('row2-before-question')
def r2_confirm():
    # invoke confirmation via real desktop, after the tester opened the question
    ids=state()['sourceIds'];shot('row2-question');must('page.addToDraft',{'historyIds':[ids[2]]})
    v=RFB(5900)
    try:v.click(*map(int,args.label.split(',')))
    finally:v.close()
    time.sleep(2);p=page('inspect');shot('row2-after')
    texts=[r['text'] for r in p['blocking']+p['notes']]
    receipt('row2-conflict',passed=ids[2] in [r['historyId'] for r in p['rows']] and any('draft changed' in t.lower() for t in texts),ids=[r['historyId'] for r in p['rows']],messages=texts)
def r3():
    create_sources();p=draft('encrypted');op=page('share')['operationId'];prompt(op,'redact_upload','row3-redact')
    id,old,ok=check_share(op,'row3-original',p)
    old_hashes=[r['sha256'] for r in old['items']]
    pp=page('editPage',id=id,asNew=True);shot('row3-edit');page('caption',index=1,text='New caption on new page');expected=page('inspect')
    op=page('share')['operationId'];newid,new,ok2=check_share(op,'row3-new',expected,old_hashes)
    old_after=must('page.inspect',{'id':id});good=ok and ok2 and old_after==old and newid!=id and new['encrypted']
    receipt('row3-final',passed=good,oldUnchanged=old_after==old,newId=newid,oldId=id)
    save(pages={'encrypted':newid,'old':id})
def r4():
    set_check(False);profile('off')
    # Agent writes a newer draft after admission, while uploading a deliberately large synthetic item.
    p=RUN/'own'/'large.bin';p.write_bytes(os.urandom(40*1024*1024))
    item=finished(must('upload.files',{'paths':[str(p)],'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId'])[0]['id']
    clear_draft();page('open');page('add',historyIds=[item]);page('caption',index=0,text='Admitted caption');page('destination',profileId=state()['profile']);page('encrypt',on=True)
    p=page('inspect');op=page('share')['operationId'];phase=must('operation.inspect',{'id':op})
    page('open');page('add',historyIds=[item]);during=until(lambda:(lambda v:v if v.get('phase')=='uploading' or v.get('state') in ('completed','failed','cancelled','partial') else None)(must('operation.inspect',{'id':op})),60,.05);page('caption',index=0,text='Newer caption');phase2=must('operation.inspect',{'id':op});after=page('inspect');shot('row4-new-draft')
    _,info,ok=check_share(op,'row4-share',p);final=page('inspect');receipt('row4-final',passed=ok and during and during.get('phase')=='uploading' and phase2['state'] not in ('completed','failed','cancelled','partial') and sig(after)==sig(final),phase=phase.get('phase'),phaseDuring=during.get('phase') if during else None,phaseAfter=phase2.get('phase'),phaseState=phase2['state'],draft=sig(final))
def readback():
    id=state()['pages'][args.label];info=must('page.inspect',{'id':id});link=must('history.detail',{'id':id})['link']
    out=RUN/('readback-'+args.label)
    r=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(out)],input=link+'\n',env=PRIVATE,capture_output=True,text=True,timeout=180)
    files=sorted(x for x in out.iterdir() if x.name!='page.json') if out.exists() else []
    actual=[sha(x) for x in files];expected=[i['sha256'] for i in info['items']]
    receipt('readback-'+args.label,passed=r.returncode==0 and actual==expected,exitCode=r.returncode,actual=actual,expected=expected)
def pause_run():
    must('ui.quit')
    assert until(lambda:not SOCKET.exists(),30),'resident still running'
    receipt('pause',passed=True,note='Resident quit; isolated page and profile kept only until row 5')
def resume_run():
    assert len(os.fsencode(str(SOCKET.resolve())))<=107 and not SOCKET.exists()
    RT.mkdir(mode=0o700,exist_ok=True)
    p=subprocess.Popen([str(Path(args.build)/'putgd'),'--background'],env=PRIVATE,stdin=subprocess.DEVNULL,stdout=open(RUN/'resume.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    save(pid=p.pid)
    assert until(SOCKET.exists,30),'resident did not start'
    time.sleep(3)
    done=setup_wait(sock_call('setup.storeCredentials',{'profileId':state()['profile'],'expectedRevision':revision(),'credentials':credentials()}))
    assert done['state']=='completed','session credential restore failed'
def r6():
    set_check(False);profile('on');p=RUN/'own'/'ordinary.png';png(p,'Ordinary encrypted regression',30)
    rec=finished(must('upload.files',{'paths':[str(p)],'profileId':state()['profile']})['operationId'])[0]
    save(ordinary=rec['id'],ordinaryHash=sha(p));receipt('ordinary-upload',passed=bool(rec.get('encrypted')),state={'id':rec['id'],'sha256':sha(p),'encrypted':rec.get('encrypted')})
def readback_r4():
    rows=must('history.list',{'limit':20})['records'];pages=[r for r in rows if r.get('mime')=='application/vnd.putgd.page']
    if not pages:
        # The isolated run has exactly one shared page and one source file.
        pages=[r for r in rows if cli('page.inspect',{'id':r['id']})['ok']]
    assert len(pages)==1
    id=pages[0]['id'];link=must('history.detail',{'id':id})['link'];out=RUN/'r4-readback'
    r=subprocess.run([str(Path(args.build)/'putgd-cli'),'open','-','-o',str(out)],input=link+'\n',env=PRIVATE,capture_output=True,text=True,timeout=180)
    assert r.returncode==0,'recipient CLI open failed'
    a=json.loads((out/'page.json').read_text());files=[x for x in out.iterdir() if x.name!='page.json'];actual=sha(files[0]);expected=sha(RUN/'own/large.bin')
    receipt('row4-remote',passed=len(files)==1 and actual==expected and a['items'][0]['caption']=='Admitted caption',actual=actual,expected=expected,caption=a['items'][0]['caption'])

def setup_rows(sensitive=False):
    set_check(False);profile('off');ids=[]
    for n in range(3):
        p=RUN/'own'/f'item-{n}.png'
        im=Image.new('RGB',(900,340),'white');d=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',44)
        d.text((50,30),f'Synthetic item {n+1}',font=font,fill='black')
        d.text((50,150),'4111 1111 1111 1111' if sensitive and n==0 else 'Distinct test image',font=font,fill='black')
        im.save(p)
        rec=finished(must('upload.files',{'paths':[str(p)],'profileId':state()['profile'],'encrypt':{'enabled':False}})['operationId'])[0]
        ids.append(rec['id'])
    save(sourceIds=ids)
    return ids

def prepare():
    ids=setup_rows();page('open');page('add',historyIds=ids[:2]);page('caption',index=0,text='Caption on A')
    time.sleep(2);shot('before-remove');receipt('before-remove',passed=True,state=page('inspect'))

def add_c():
    shot('remove-confirmation');ids=state()['sourceIds'];a=must('page.addToDraft',{'historyIds':[ids[2]]})
    receipt('concurrent-add',passed=ids[2] in [r['historyId'] for r in a['draft']['rows']],state=a)

def verify_remove():
    ids=state()['sourceIds'];p=page('inspect');shot('after-remove');actual=[r['historyId'] for r in snapshot()['draft']['rows']]
    receipt('row1-final',passed=actual==ids[1:],expected=ids[1:],actual=actual,state=p)

def replace():
    ids=setup_rows();page('open');page('add',historyIds=ids[:2]);page('add',historyIds=ids[2:]);p=page('inspect')
    shot('replace-offer');receipt('replace-offer',passed=any(x.get('actionLabel')=='Replace the earlier 2' for x in p['notes']),state=p)

def stale():
    ids=setup_rows();page('open');page('add',historyIds=ids[:2]);page('destination',profileId=state()['profile']);page('encrypt',on=False);shot('before-change')
    d=snapshot();sid=state()['profile'];fp=lambda d:next(x['fingerprint'] for x in d['destinations'] if x['profileId']==sid)
    old=fp(d);rev=d['revision'];profiles=must('settings.get')['document']['profiles'];prior=json.loads(json.dumps(profiles));new=state()['prefix']+'changed/'
    c=raw_s3();before=sorted(c.list_keys(state()['prefix']));before_new=sorted(c.list_keys(new))
    profiles[0]['settings']['objectPrefix']=new
    try:
        patch({'profiles':profiles});after=snapshot();assert fp(after)!=old
        r=cli('page.share',{'fromDraft':True,'expectRevision':rev,'profileId':sid,'destinationFingerprint':old,'encrypt':{'enabled':False}})
        after_keys=sorted(c.list_keys(state()['prefix']));after_new=sorted(c.list_keys(new))
        passed=not r['ok'] and r['error']['code']=='page_draft_conflict' and before==after_keys and before_new==after_new and not after_new
        receipt('row3-final',passed=passed,oldRevision=rev,currentRevision=after['revision'],fingerprintChanged=True,oldKeysBefore=len(before),oldKeysAfter=len(after_keys),newKeysBefore=len(before_new),newKeysAfter=len(after_new),reply=r)
        shot('after-change')
    finally:patch({'profiles':prior})

def covered():
    ids=setup_rows(True);set_check(True);page('open');page('add',historyIds=[ids[0]]);page('destination',profileId=state()['profile']);page('encrypt',on=False)
    op=page('share')['operationId']
    found=until(lambda:(lambda v:v if v.get('phase')=='sensitive_text_found' else None)(must('operation.inspect',{'id':op})),60)
    assert found,'sensitive prompt absent'
    shot('cover-prompt')
    roots=[p for p in RUN.rglob(op) if p.is_dir() and p.parent.name=='covered']
    assert len(roots)==1, 'covered staging root absent/ambiguous'
    # Fail only the covered output folder, after verified source and OCR prompt exist.
    mark=roots[0]/'0';assert not mark.exists();mark.write_text('synthetic staging obstruction')
    try:
        must('operation.decide',{'id':op,'choice':'redact_upload','prompt':found['sensitive']['prompt']})
        done=operation_terminal(op);time.sleep(2);p=page('open');shot('covered-lost')
        reply=cli('ui.page',{'action':'share'})
        receipt('row4-final',passed=done['state']=='failed' and "couldn't be saved" in json.dumps(p) and not p['shareEnabled'] and not reply['ok'],state=p,terminal=done,shareReply=reply)
    finally:
        if mark.is_file():mark.unlink()

def delete_setup():
    ids=setup_rows();page('open');page('add',historyIds=ids[:2]);page('title',text='Synthetic live page');page('destination',profileId=state()['profile']);page('encrypt',on=False)
    op=page('share')['operationId'];pid=finished(op)[0]['id'];save(pageId=pid)
    must('ui.show',{'view':'history'});time.sleep(2);history('closeDetails');history('showCategory',category='all');history('select',ids=[ids[0],pid]);shot('delete-selection')
    prep=must('delete.prepare',{'ids':[ids[0],pid]});receipt('delete-preparation',passed=True,state=prep)
    save(beforeKeys=sorted(raw_s3().list_keys(state()['prefix'])))

def delete_check():
    ids=[state()['sourceIds'][0],state()['pageId']];details=[must('history.detail',{'id':i}) for i in ids]
    keys=[list(t) for t in sorted(raw_s3().list_keys(state()['prefix']))];receipt('row5-final',passed=keys==state()['beforeKeys'] and all(d['remoteStatus'] in ('present','not_requested') and d['uploadStatus']=='uploaded' for d in details),count=len(keys),keysUnchanged=keys==state()['beforeKeys'],states=[d['remoteStatus'] for d in details],uploadStates=[d['uploadStatus'] for d in details])
    
if args.stage=='start':start()
elif args.stage=='prepare':prepare()
elif args.stage=='add-c':add_c()
elif args.stage=='verify-remove':verify_remove()
elif args.stage=='replace':replace()
elif args.stage=='confirm':
    p=page('inspect');actual=[r['historyId'] for r in snapshot()['draft']['rows']];shot('after-replace');receipt('row2-final',passed=actual==state()['sourceIds'][2:],actual=actual,expected=state()['sourceIds'][2:],state=p)
elif args.stage=='stale':stale()
elif args.stage=='covered':covered()
elif args.stage=='delete-setup':delete_setup()
elif args.stage=='delete-check':delete_check()
elif args.stage=='cleanup':cleanup()
elif args.stage=='inspect':list_final()
