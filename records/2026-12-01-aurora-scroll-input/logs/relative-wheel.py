import sys,time,os,glob,subprocess
from pathlib import Path
from uinput import Devices
n=int(sys.argv[1]); delay=float(sys.argv[2]) if len(sys.argv)>2 else .25
d=Devices('Aurora scroll acceptance')
monitor=None
try:
 print('created',d.name,flush=True)
 for p in Path('/sys/class/input').glob('event*'):
  try: name=(p/'device/name').read_text().strip()
  except OSError: continue
  if name==d.name:
   path='/dev/input/'+p.name
   print('evdev',path,flush=True)
   monitor=subprocess.Popen(['stdbuf','-oL','evtest',path],stdout=sys.stdout,stderr=sys.stderr)
   break
 time.sleep(1)
 d.rel(3,2)
 time.sleep(.4)
 for i in range(abs(n)):
  d.wheel(1 if n>0 else -1)
  time.sleep(delay)
 print('sent notches',n,flush=True)
 time.sleep(.7)
finally:
 if monitor:monitor.terminate();monitor.wait()
 d.close()
