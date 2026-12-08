#!/usr/bin/env python3
# #2408: fake-input wheel experiments. Usage: fx.py EXPERIMENT
import sys, time, hashlib, subprocess as sp, os
from rfb import RFB
import d
d.check_lock()
def reload():
    sp.run(['python3','d.py','browser-stop'],check=False,capture_output=True); time.sleep(2)
    sp.run(['python3','d.py','browser','file:///home/patrick/work/p2408/three-pane-1008.html'],check=True,capture_output=True); time.sleep(8)
reload()
c=RFB(5900,timeout=15)
env=d.shell_env()
p=sp.Popen(['/home/patrick/work/p2408/fakeprobe'],stdin=sp.PIPE,stdout=sp.PIPE,text=True,env=env)
def cmd(s):
    p.stdin.write(s+'\n'); p.stdin.flush()
    r=p.stdout.readline()
    if r.strip()!='ok': raise SystemExit('probe: '+r)
def logsig():
    w,h,px=c.frame()
    return hashlib.md5(b''.join(px[(y*w+300)*4:(y*w+1500)*4] for y in range(60,900,7))).hexdigest()[:8]
C=(960,410); L=(208,959); R=(176,1032); IN=(960,990)
JIG=os.environ.get('JIG')=='1'; GAP=float(os.environ.get('GAP','0.6'))
def step(at,stop=False,leave=True):
    if JIG: cmd('m %d %d'%(at[0]+2,at[1])); time.sleep(.06); cmd('m %d %d'%at)
    else: cmd('m %d %d'%at); time.sleep(.06); cmd('m %d %d'%at)
    cmd('a 15')
    if stop: time.sleep(.03); cmd('s')

    time.sleep(.03)
    if leave: cmd('m %d %d'%R)
    time.sleep(GAP)
exp=sys.argv[1]
label=sys.argv[2] if len(sys.argv)>2 else None
ident=None
if label:
    r=d.cli(label,'scroll.prepare',{'rect':[160,111,1600,897],'driver':'user','maxHeight':12000}); ident={'id':r['id']}
    d.cli(label,'scroll.start',ident); time.sleep(2)
plans={
 'centre':[(C,False)]*3,
 'left-then-centre':[(L,False)]*2+[(C,False)]*3,
 'left-then-centre-stop':[(L,True)]*2+[(C,True)]*3,
 'centre-stop':[(C,True)]*3,
}
cmd('m %d %d'%R); time.sleep(.5)
w,h,px=c.frame(); o=(990*w+10)*4
print('page' if tuple(px[o:o+3])==(0x55,0x4d,0x48) else 'NO PAGE %r'%(tuple(px[o:o+3]),),end=' ')
prev=logsig(); out=[]
for at,stop in plans[exp]:
    step(at,stop)
    s=logsig(); out.append(('%d,%d'%at,'moved' if s!=prev else 'still')); prev=s
print(exp,out,flush=True)
p.stdin.close(); p.wait(); c.close()
if ident:
    d.cli(label,'scroll.cancel',ident)

