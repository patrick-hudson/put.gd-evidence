import json, os, socket, subprocess, time


class X11Pointer:
    def __init__(self, env):
        self.env = env

    def x(self, *a):
        subprocess.run(['xdotool'] + [str(i) for i in a], env=self.env, check=True)

    def drag(self, x1, y1, x2, y2):
        self.x('mousemove', x1, y1); time.sleep(.3)
        self.x('mousedown', 1); time.sleep(.3)
        for i in range(1, 11):
            self.x('mousemove', x1 + (x2 - x1) * i // 10, y1 + (y2 - y1) * i // 10); time.sleep(.05)
        time.sleep(.3)
        self.x('mouseup', 1)

    def click(self, x, y, button=1):
        self.x('mousemove', x, y); time.sleep(.2); self.x('click', button)


class QmpPointer:
    """host_input.py uinput agent over its owner-only socket (QMP subset)."""
    def __init__(self, path, width, height):
        self.path, self.w, self.h = path, width, height
        self.s = socket.socket(socket.AF_UNIX)
        self.s.connect(path)
        self.f = self.s.makefile('rwb')
        self.f.readline()  # greeting
        self.cmd({'execute': 'qmp_capabilities'})

    def cmd(self, c):
        self.f.write((json.dumps(c) + '\n').encode()); self.f.flush()
        return json.loads(self.f.readline())

    def ev(self, events):
        return self.cmd({'execute': 'input-send-event', 'arguments': {'events': events}})

    def move(self, x, y):
        ax, ay = int(x * 32767 / (self.w - 1)), int(y * 32767 / (self.h - 1))
        self.ev([{'type': 'abs', 'data': {'axis': 'x', 'value': ax}}, {'type': 'abs', 'data': {'axis': 'y', 'value': ay}}])

    def button(self, down, which='left'):
        self.ev([{'type': 'btn', 'data': {'down': down, 'button': which}}])

    def drag(self, x1, y1, x2, y2):
        self.move(x1, y1); time.sleep(.4)
        self.button(True); time.sleep(.3)
        for i in range(1, 11):
            self.move(x1 + (x2 - x1) * i // 10, y1 + (y2 - y1) * i // 10); time.sleep(.06)
        time.sleep(.3)
        self.button(False)

    def click(self, x, y, button='left'):
        self.move(x, y); time.sleep(.3); self.button(True, button); time.sleep(.08); self.button(False, button)

    def key(self, qcode):
        self.ev([{'type': 'key', 'data': {'down': True, 'key': {'type': 'qcode', 'data': qcode}}}]); time.sleep(.05)
        self.ev([{'type': 'key', 'data': {'down': False, 'key': {'type': 'qcode', 'data': qcode}}}])


def make(session, env):
    if session == 'x11':
        return X11Pointer(env)
    sock = '/run/user/%d/putgd-lab-input.sock' % os.getuid()
    w, h = [int(v) for v in open(os.path.expanduser('~/work/deps1130/run/screen.txt')).read().split()]
    return QmpPointer(sock, w, h)
