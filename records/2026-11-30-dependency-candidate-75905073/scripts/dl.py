"""deps1130 lab helper, runs ON a builder (stdlib only). Never prints credentials."""
import json, os, re, signal, socket, stat, subprocess, sys, time, uuid
from pathlib import Path

HOME = Path.home()
BASE = HOME / 'work/deps1130/run'
SHELLS = ('cinnamon', 'plasmashell', 'gnome-shell', 'kwin_wayland', 'kwin_x11')


def sh(cmd, timeout=60, env=None, check=False, input=None):
    p = subprocess.run(cmd, shell=isinstance(cmd, str), capture_output=True, text=True, timeout=timeout, env=env, input=input)
    if check and p.returncode:
        raise RuntimeError('%s: rc=%d %s' % (cmd, p.returncode, p.stderr[-300:]))
    return p


def proc_env(names=SHELLS):
    """Environment variables of the logged-in desktop shell (first match owned by us)."""
    for name in names:
        p = sh(['pgrep', '-u', str(os.getuid()), '-x', name])
        for pid in p.stdout.split():
            try:
                raw = Path('/proc/%s/environ' % pid).read_bytes().split(b'\0')
            except OSError:
                continue
            env = dict(x.decode(errors='replace').split('=', 1) for x in raw if b'=' in x)
            if env.get('XDG_SESSION_TYPE') in ('x11', 'wayland') or env.get('DISPLAY') or env.get('WAYLAND_DISPLAY'):
                return name, int(pid), env
    return None, None, {}


def desktop_env():
    """Env for a resident that talks to the real desktop session, with private XDG dirs."""
    name, pid, e = proc_env()
    uid = os.getuid()
    rt = '/run/user/%d' % uid
    out = {k: v for k, v in os.environ.items() if k in ('PATH', 'HOME', 'USER', 'LANG', 'LOGNAME')}
    out['DBUS_SESSION_BUS_ADDRESS'] = 'unix:path=%s/bus' % rt
    sess = e.get('XDG_SESSION_TYPE') or ('wayland' if e.get('WAYLAND_DISPLAY') else 'x11')
    out['XDG_SESSION_TYPE'] = sess
    out['XDG_CURRENT_DESKTOP'] = e.get('XDG_CURRENT_DESKTOP', '')
    if e.get('DESKTOP_SESSION'):
        out['DESKTOP_SESSION'] = e['DESKTOP_SESSION']
    if sess == 'wayland':
        wd = e.get('WAYLAND_DISPLAY') or sysd_env().get('WAYLAND_DISPLAY') or 'wayland-0'
        out['WAYLAND_DISPLAY'] = wd if wd.startswith('/') else rt + '/' + wd
        if e.get('DISPLAY') or sysd_env().get('DISPLAY'):
            out['DISPLAY'] = e.get('DISPLAY') or sysd_env().get('DISPLAY')
        out['QT_QPA_PLATFORM'] = 'wayland'
    else:
        out['DISPLAY'] = e.get('DISPLAY') or ':0'
        if e.get('XAUTHORITY'):
            out['XAUTHORITY'] = e['XAUTHORITY']
        out['QT_QPA_PLATFORM'] = 'xcb'
    out['PULSE_SERVER'] = 'unix:%s/pulse/native' % rt
    out['PIPEWIRE_RUNTIME_DIR'] = rt
    out['_shell'] = '%s:%s' % (name, pid)
    return out


def sysd_env():
    p = sh(['systemctl', '--user', 'show-environment'])
    return dict(l.split('=', 1) for l in p.stdout.splitlines() if '=' in l)


class Resident:
    def __init__(self, name, binary='putgd', cli='putgd-cli', extra_env=None, appimage=None):
        self.name = name
        self.root = BASE / name
        self.rt = Path('/run/user/%d/dl-%s' % (os.getuid(), name))  # short runtime dir
        self.binary, self.cli_bin = binary, cli
        self.appimage = appimage
        self.proc = None
        self.extra = extra_env or {}

    def env(self):
        e = {k: v for k, v in desktop_env().items() if not k.startswith('_')}
        for d in ('config', 'data', 'state', 'cache'):
            (self.root / d).mkdir(parents=True, exist_ok=True)
        self.rt.mkdir(mode=0o700, parents=True, exist_ok=True)
        e.update(XDG_CONFIG_HOME=str(self.root / 'config'), XDG_DATA_HOME=str(self.root / 'data'),
                 XDG_STATE_HOME=str(self.root / 'state'), XDG_CACHE_HOME=str(self.root / 'cache'),
                 XDG_RUNTIME_DIR=str(self.rt))
        e.update(self.extra)
        return e

    @property
    def sock(self):
        return str(self.rt / 'putgd/session.sock')

    def start(self, args=()):
        env = self.env()
        (self.root / 'logs').mkdir(exist_ok=True)
        log = open(self.root / 'logs/resident.log', 'a')
        cmd = ([str(self.appimage)] if self.appimage else [self.binary]) + list(args)
        self.proc = subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        (self.root / 'resident.pid').write_text(str(self.proc.pid))
        end = time.monotonic() + 60
        while time.monotonic() < end:
            if Path(self.sock).exists():
                try:
                    self.call("ui.snapshot", timeout=30)
                    return self.proc.pid
                except Exception:
                    pass
            time.sleep(.5)
        raise RuntimeError('resident did not answer; see %s' % (self.root / 'logs/resident.log'))

    def call(self, method, params=None, timeout=60):
        """Direct socket call (secrets never reach a command line)."""
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as c:
            c.settimeout(timeout)
            c.connect(self.sock)
            req = dict(schemaVersion=1, requestId=str(uuid.uuid4()), session=self.sock, method=method, params=params or {})
            c.sendall(json.dumps(req).encode() + b'\n')
            with c.makefile('rb') as f:
                line = f.readline(4 << 20)
        reply = json.loads(line)
        if not reply.get('ok'):
            e = reply.get('error') or {}
            raise CallError(method, e.get('code'), e.get('message'), e.get('details'))
        return reply.get('result') or {}

    def stop(self):
        try:
            self.call('ui.quit', timeout=15)
        except Exception:
            pass
        if self.proc:
            try:
                self.proc.wait(timeout=20)
            except subprocess.TimeoutExpired:
                os.kill(self.proc.pid, signal.SIGTERM)
                try:
                    self.proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.kill(self.proc.pid, signal.SIGKILL)


class CallError(RuntimeError):
    def __init__(self, method, code, message, details=None):
        super().__init__('%s: %s %s' % (method, code, message))
        self.method, self.code, self.message, self.details = method, code, message, details
