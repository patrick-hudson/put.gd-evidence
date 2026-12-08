#!/usr/bin/env python3
# VNC wheel experiments on the #2408 page. Usage: vx.py EXPERIMENT
import sys, time, hashlib, subprocess as sp
from rfb import RFB
import d
d.check_lock()
def reload():
    sp.run(['python3','d.py','browser-stop'],check=False,capture_output=True); time.sleep(2)
    sp.run(['python3','d.py','browser','file:///home/patrick/work/p2408/three-pane-1008.html'],check=True,capture_output=True); time.sleep(8)
c=RFB(5900,timeout=15)
def logsig():
    w,h,px=c.frame()
    rows=b''.join(px[(y*w+300)*4:(y*w+1500)*4] for y in range(60,900,7))
    return hashlib.md5(rows).hexdigest()[:8]
def wheel(x,y,leave=None,clicks=1):
    c.pointer(x,y); time.sleep(.06); c.pointer(x,y)
    for _ in range(clicks):
        c.pointer_button(x,y,'wheel-down',True); c.pointer_button(x,y,'wheel-down',False)
    if leave: time.sleep(.03); c.pointer(*leave)
    time.sleep(.6)
exp=sys.argv[1]
reload()
c.pointer(176,1032); time.sleep(.5)
s0=logsig(); out=[]
C=(960,410); L=(208,959); R=(176,1032); IN=(960,990)
plans={
 'centre':[(C,None)]*3,
 'centre-leave':[(C,R)]*3,
 'left-then-centre':[(L,R),(L,R),(C,R),(C,R),(C,R)],
 'input-then-centre':[(IN,R),(IN,R),(C,R),(C,R),(C,R)],
}
prev=s0
for at,leave in plans[exp]:
    wheel(*at,leave=leave)
    s=logsig(); out.append(('%d,%d'%at,'moved' if s!=prev else 'still')); prev=s
print(exp,out)
c.close()
