import subprocess as sp,sys,time,json,pathlib
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root));from transport import SSH
sys.path.insert(0,'tools/lab');from rfb import RFB
phase,name=sys.argv[1:3]
def ssh(s):return sp.check_output(SSH+['cd ~/work/tmp/cv2440 && '+s],text=True)
sp.run(['python3','tools/lab/desktop_lock.py','held','aurora-amd','--session','scroll-colour-votes-2440'],check=True)
prepared=json.loads(ssh(f'python3 driver.py arm {phase} {name} 160 111 1604 903'))
c=RFB(5976,timeout=15);c.frame();trequest=time.monotonic()
started=json.loads(ssh('python3 driver.py cli '+phase+' scroll.start '+"'"+json.dumps({'id':prepared['id']})+"'"));tack=time.monotonic()
shots=[]
try:
 for mark in [.5,1.5,3.]:
  time.sleep(max(0,mark-(time.monotonic()-tack)))
  begin=time.monotonic();path=root/f'{phase}-{name}-probe-{mark}s.png';c.screenshot(path);end=time.monotonic()
  shots.append({'targetAfterStartAckSeconds':mark,'frameRequestAfterStartAckSeconds':begin-tack,'savedAfterStartAckSeconds':end-tack,'path':path.name,'inspectAfterScreenshot':json.loads(ssh('python3 driver.py cli '+phase+' scroll.inspect '+"'"+json.dumps({'id':prepared['id']})+"'"))})
finally:c.close()
(root/f'{phase}-{name}-probe-timings.json').write_text(json.dumps({'captureId':prepared['id'],'startAckLatencySeconds':tack-trequest,'startReply':started,'screenshots':shots},indent=2)+'\n')
print(json.dumps({'probe':shots,'startAckLatencySeconds':tack-trequest}))
