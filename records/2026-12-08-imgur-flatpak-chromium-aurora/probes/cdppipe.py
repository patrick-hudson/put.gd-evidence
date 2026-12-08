#!/usr/bin/env python3
# Feasibility: start a browser with --remote-debugging-pipe on fds 3/4 and ask it for its version.
import json, os, select, subprocess, sys, time, signal
argv = sys.argv[1:]
r_to, w_to = os.pipe()      # we write, browser reads fd 3
r_from, w_from = os.pipe()  # browser writes fd 4
def child():
    os.setpgid(0, 0)
    a = os.dup2(r_to, 20); b = os.dup2(w_from, 21)
    os.dup2(20, 3); os.dup2(21, 4)
    os.close(20); os.close(21)
    devnull = os.open('/dev/null', os.O_RDWR)
    os.dup2(devnull, 0); os.dup2(devnull, 1)
    if os.environ.get('KEEPERR') != '1': os.dup2(devnull, 2)
pid = os.fork()
if pid == 0:
    try:
        child(); os.execvp(argv[0], argv)
    finally:
        os._exit(127)
os.close(r_to); os.close(w_from)
def send(i, method, params=None, session=None):
    m = {"id": i, "method": method, "params": params or {}}
    if session: m["sessionId"] = session
    os.write(w_to, json.dumps(m).encode() + b"\0")
buf = b""
def wait(i, t=30):
    global buf
    end = time.time() + t
    while time.time() < end:
        while b"\0" in buf:
            msg, buf = buf.split(b"\0", 1)
            o = json.loads(msg)
            if o.get("id") == i: return o
        r, _, _ = select.select([r_from], [], [], 0.5)
        if r:
            d = os.read(r_from, 65536)
            if not d: return {"eof": True}
            buf += d
    return {"timeout": True}
t0 = time.time()
send(1, "Browser.getVersion")
v = wait(1, 60)
print("version:", json.dumps(v)[:300], "after %.1fs" % (time.time() - t0))
if os.environ.get("NAV"):
    send(2, "Target.createTarget", {"url": os.environ["NAV"]}); print("create:", json.dumps(wait(2))[:200])
    time.sleep(5)
    send(3, "Target.getTargets"); print("targets:", json.dumps(wait(3))[:600])
send(9, "Browser.close"); tc=time.time(); print("close:", json.dumps(wait(9, 10))[:100])
while time.time()-tc < 15:
    if os.waitpid(pid, os.WNOHANG)[0]: print("exited %.2fs after close" % (time.time()-tc)); pid=None; break
    time.sleep(0.05)
if pid is None: sys.exit(0)
try: os.killpg(pid, signal.SIGKILL)
except ProcessLookupError: pass
print("exit:", os.waitpid(pid, 0))
