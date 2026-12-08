#!/usr/bin/env python3
# Start a browser on the CDP pipe, open a page (so renderers exist), then SIGKILL the whole group without
# Browser.close, as a killed worker's guardian would, and list what is left of the browser.
import json, os, select, sys, time, signal, subprocess
argv = sys.argv[1:]
r_to, w_to = os.pipe(); r_from, w_from = os.pipe()
pid = os.fork()
if pid == 0:
    try:
        os.setpgid(0, 0)
        os.dup2(r_to, 20); os.dup2(w_from, 21); os.dup2(20, 3); os.dup2(21, 4); os.close(20); os.close(21)
        dn = os.open('/dev/null', os.O_RDWR); os.dup2(dn, 0); os.dup2(dn, 1); os.dup2(dn, 2)
        os.execvp(argv[0], argv)
    finally:
        os._exit(127)
os.setpgid(pid, pid) if False else None
os.close(r_to); os.close(w_from)
buf = b""
def cmd(i, m, p=None, t=30):
    global buf
    os.write(w_to, json.dumps({"id": i, "method": m, "params": p or {}}).encode() + b"\0")
    end = time.time() + t
    while time.time() < end:
        while b"\0" in buf:
            msg, buf = buf.split(b"\0", 1); o = json.loads(msg)
            if o.get("id") == i: return o
        r, _, _ = select.select([r_from], [], [], 0.5)
        if r:
            d = os.read(r_from, 65536)
            if not d: return {"eof": True}
            buf += d
    return {"timeout": True}
print("version:", cmd(1, "Browser.getVersion", t=60).get("result", {}).get("product"))
print("create:", "result" in cmd(2, "Target.createTarget", {"url": "https://example.com/"}))
time.sleep(4)
def mine():
    out = subprocess.run(["ps", "-u", str(os.getuid()), "-o", "pid=,pgid=,args="], capture_output=True, text=True).stdout
    tag = os.environ["TAG"]
    return [l for l in out.splitlines() if tag in l and "hardkill.py" not in l]
before = mine(); print("before kill: %d processes" % len(before))
for l in before[:12]: print("  ", l[:150])
if os.environ.get("TERMFIRST"):
    os.killpg(pid, signal.SIGTERM)
    for _ in range(40):
        if os.waitpid(pid, os.WNOHANG)[0]: print("exited on TERM"); break
        time.sleep(0.05)
    else:
        os.killpg(pid, signal.SIGKILL); os.waitpid(pid, 0)
else:
    os.killpg(pid, signal.SIGKILL)
    os.waitpid(pid, 0)
for wait in (1, 3, 6):
    time.sleep(wait)
    left = mine(); print("after %ds: %d left" % (wait, len(left)))
    for l in left[:12]: print("  ", l[:150])
