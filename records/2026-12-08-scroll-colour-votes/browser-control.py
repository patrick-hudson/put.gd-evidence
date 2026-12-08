"""Interact with the opened test Firefox window via a shared local physical VNC tunnel.
Usage from repo root: browser-control.py HOST PORT COMMAND [ARGS...].
Only use with a held desktop lease, and only target the test browser.
"""
from pathlib import Path
import subprocess,sys,time,struct
sys.path.insert(0,'tools/lab')
from rfb import RFB
host,port,cmd=sys.argv[1:4]
subprocess.run(['python3','tools/lab/desktop_lock.py','held',host,'--session','scroll-colour-votes-2440'],check=True)
c=RFB(int(port),timeout=15)
try:
    args=sys.argv[4:]
    for code in (0xffe1,0xffe2,0xffe3,0xffe4,0xffe9,0xffea,0xffeb,0xffec):
        c.sock.sendall(struct.pack('>BBxxI',4,0,code))
    time.sleep(.1)
    if cmd=='shot':
        c.frame();time.sleep(.3);c.screenshot(args[0])
    elif cmd=='url':
        c.key('ctrl','l'); c.type(args[0]); c.key('ret')
    elif cmd=='paste-url': c.key('ctrl','l'); c.key('ctrl','v'); c.key('ret')
    elif cmd=='key':c.key(*args)
    elif cmd=='click':c.click(*map(int,args))
    elif cmd=='move':c.pointer(*map(int,args))
    elif cmd=='scroll':c.scroll(*map(int,args))
    elif cmd=='wheel-list':
        x,y=map(int,args[:2]); events=[float(v) for v in Path(args[2]).read_text().split()]
        c.pointer(x,y); time.sleep(.25)
        for delay in events:
            c.pointer_button(x,y,'wheel-down',True)
            time.sleep(.02)
            c.pointer_button(x,y,'wheel-down',False)
            time.sleep(delay)

    elif cmd=='drag':
        x,y,xx,yy=map(int,args);c.pointer(x,y);c.pointer(x,y,True)
        for i in range(1,11):
            c.pointer(x+(xx-x)*i/10,y+(yy-y)*i/10);time.sleep(.04)
        c.pointer(xx,yy,False)
finally:c.close()
