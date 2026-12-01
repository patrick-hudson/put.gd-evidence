"""Wall pointer for #2182 drag-out acceptance: real RFB pointer input on a builder's desktop.
  wall.py PORT shot OUT.png
  wall.py PORT drag X0 Y0 X1 Y1 [STEPS]   press at (X0,Y0), move in steps, hold, release at (X1,Y1)
  wall.py PORT click X Y
  wall.py PORT move X Y
"""
import sys, time
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
sys.path.insert(0, '/home/patrick/.t3/worktrees/put.gd/feat-history-drag-out-e4949316f5701d15/tools/lab')
from rfb import RFB

port, cmd, *args = sys.argv[1:]
r = RFB(int(port))
if cmd == 'shot':
    r.screenshot(args[0])
elif cmd == 'click':
    r.click(int(args[0]), int(args[1]))
elif cmd == 'move':
    r.pointer(int(args[0]), int(args[1]))
elif cmd == 'drag':
    x0, y0, x1, y1 = map(int, args[:4]); steps = int(args[4]) if len(args) > 4 else 30
    r.pointer(x0, y0); time.sleep(.3)
    r.pointer(x0, y0, down=True); time.sleep(.3)
    for i in range(1, steps + 1):
        r.pointer(x0 + (x1 - x0) * i // steps, y0 + (y1 - y0) * i // steps, down=True); time.sleep(.05)
    time.sleep(2.5)
    r.pointer(x1 + 2, y1 + 2, down=True); time.sleep(.5)
    r.pointer(x1, y1, down=False); time.sleep(.5)
r.close()
