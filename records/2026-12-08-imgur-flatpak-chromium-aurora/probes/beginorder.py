#!/usr/bin/env python3
# put.gd's CdpSession::begin, with the new tab navigated to about:blank before the domains are enabled
# (NAVFIRST=1) or not, timing each step; then the page hook binding and a file input, as an upload uses them.
import json, os, select, sys, time, signal
stagedfile = sys.argv[1]; argv = sys.argv[2:]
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
os.close(r_to); os.close(w_from)
buf = b""; n = [0]; events = []
def cmd(m, p=None, s=None, t=15):
    global buf
    n[0] += 1; i = n[0]; o = {"id": i, "method": m, "params": p or {}}
    if s: o["sessionId"] = s
    os.write(w_to, json.dumps(o).encode() + b"\0")
    end = time.time() + t; t0 = time.time()
    while time.time() < end:
        while b"\0" in buf:
            msg, buf = buf.split(b"\0", 1); r = json.loads(msg)
            if r.get("id") == i:
                print("  %-34s %.2fs %s" % (m, time.time() - t0, "error" if "error" in r else "ok")); return r
            events.append(r)
        rr, _, _ = select.select([r_from], [], [], 0.25)
        if rr:
            d = os.read(r_from, 65536)
            if not d: break
            buf += d
    print("  %-34s TIMEOUT" % m); return {}
T = time.time()
tg = cmd("Target.getTargets", t=60).get("result", {}).get("targetInfos", [])
t = next((x["targetId"] for x in tg if x["type"] == "page"), None)
created = t is None
if created: t = cmd("Target.createTarget", {"url": "about:blank"})["result"]["targetId"]
s = cmd("Target.attachToTarget", {"targetId": t, "flatten": True})["result"]["sessionId"]
if created and os.environ.get("NAVFIRST"): cmd("Page.navigate", {"url": "about:blank"}, s)
for m in ("Page.enable", "Runtime.enable"): cmd(m, {}, s)
cmd("Runtime.addBinding", {"name": "putgdReport"}, s)
cmd("Page.addScriptToEvaluateOnNewDocument", {"source": "window.putgdReport('hook ran on ' + location.protocol)"}, s)
cmd("Page.navigate", {"url": "data:text/html,<input type=file id=f>"}, s)
time.sleep(2)
obj = cmd("Runtime.evaluate", {"expression": "document.querySelector('#f')"}, s).get("result", {}).get("result", {}).get("objectId")
if obj:
    cmd("DOM.setFileInputFiles", {"files": [stagedfile], "objectId": obj}, s)
    r = cmd("Runtime.evaluate", {"expression": "(async()=>{const f=document.querySelector('#f').files[0]; return f ? f.name+' '+(await f.arrayBuffer()).byteLength : 'none';})()", "awaitPromise": True, "returnByValue": True}, s)
    print("page reads:", r.get("result", {}).get("result", {}).get("value"))
while b"\0" in buf:
    msg, buf = buf.split(b"\0", 1); events.append(json.loads(msg))
print("hook reports:", [e["params"]["payload"] for e in events if e.get("method") == "Runtime.bindingCalled"])
print("total %.1fs" % (time.time() - T))
cmd("Browser.close", t=5)
for _ in range(40):
    if os.waitpid(pid, os.WNOHANG)[0]: break
    time.sleep(0.05)
else:
    os.killpg(pid, signal.SIGKILL); os.waitpid(pid, 0)
