import pathlib,os,json,subprocess,time,urllib.request
r=pathlib.Path('/home/patrick/work/p2482');d=r/'native';e=json.loads((d/'env.json').read_text())
def cli(m,a={}):
 x=subprocess.run(['putgd-cli',m,json.dumps(a)],env=e,capture_output=True,text=True);(d/(m+'.plugin.json')).write_text(x.stdout);z=json.loads(x.stdout);assert z['ok'],z;return z['result']
p=subprocess.Popen(['python3',str(r/'http_uploader_server.py')],stdout=subprocess.PIPE,text=True);(d/'http-pid').write_text(str(p.pid));port=int(p.stdout.readline());base=f'http://127.0.0.1:{port}'
req=urllib.request.Request(base+'/__reset',data=b'{"auth":"none"}',headers={'Content-Type':'application/json'});urllib.request.urlopen(req).read()
s=cli('settings.get');doc=s['document'];settings=dict(accepts=['image','text','file'],allowInsecureHttp=True,arguments=[],body='multipart',connectTimeoutMs=10000,data='',dataSecret=False,deletionUrl='',errorMessage='{json:error}',fileFormName='file',headers=[],parameters=[],requestMethod='POST',requestTimeoutMs=600000,requestUrl=base+'/upload/json',responseUrl='{json:files[0].url}',secrets=[],thumbnailUrl='')
doc['profiles']=[dict(id='catalog-loopback',label='Catalog loopback',provider='custom-http',settings=settings,credentials={'mode':'session','reference':None})]
cli('settings.save',{'document':doc,'expectedRevision':s['metadata']['observedRevision']})
f=r/'files';f.mkdir(exist_ok=True);(f/'catalog-test.txt').write_text('PR2482 synthetic file manager acceptance\n')
n=subprocess.Popen(['nautilus','--new-window',str(f)],env=e,stdout=open(d/'nautilus.log','w'),stderr=subprocess.STDOUT);(d/'nautilus-pid').write_text(str(n.pid));print('PLUGIN READY',n.pid,flush=True)
while not (d/'plugin-done').exists():time.sleep(.3)
(d/'http-state.json').write_bytes(urllib.request.urlopen(base+'/__state').read());n.terminate();p.terminate();p.wait(timeout=10)
