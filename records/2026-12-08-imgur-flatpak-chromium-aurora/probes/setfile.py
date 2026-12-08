#!/usr/bin/env python3
# Put a staged file into a page's <input type=file> over the CDP pipe and read its size back in the page.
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
buf = b""; n = [0]
def cmd(m, p=None, s=None, t=30):
    global buf
    n[0] += 1; i = n[0]
    o = {"id": i, "method": m, "params": p or {}}
    if s: o["sessionId"] = s
    os.write(w_to, json.dumps(o).encode() + b"\0")
    end = time.time() + t
    while time.time() < end:
        while b"\0" in buf:
            msg, buf = buf.split(b"\0", 1); r = json.loads(msg)
            if r.get("id") == i: return r
        r, _, _ = select.select([r_from], [], [], 0.5)
        if r:
            d = os.read(r_from, 65536)
            if not d: return {"eof": True}
            buf += d
    return {"timeout": True}
tg = cmd("Target.getTargets", t=60)["result"]["targetInfos"]
print("targets:", [(x["type"], x["url"][:60]) for x in tg])
t = next((x["targetId"] for x in tg if x["type"] == "page"), None) or cmd("Target.createTarget", {"url": "about:blank"})["result"]["targetId"]
s = cmd("Target.attachToTarget", {"targetId": t, "flatten": True})["result"]["sessionId"]
T0=time.time(); r=cmd("Page.enable", {}, s, t=60); print("Page.enable answered after %.1fs:" % (time.time()-T0), json.dumps(r)[:80]); cmd("Runtime.enable", {}, s)
print("nav:", json.dumps(cmd("Page.navigate", {"url": "data:text/html,<input type=file id=f>"}, s))[:160])
time.sleep(3)
q = cmd("Runtime.evaluate", {"expression": "document.querySelector('#f')"}, s); print("query:", json.dumps(q)[:400]); print("url:", cmd("Runtime.evaluate", {"expression": "location.href", "returnByValue": True}, s)); obj = q["result"]["result"]["objectId"]
print("setFile:", cmd("DOM.setFileInputFiles", {"files": [stagedfile], "objectId": obj}, s))
r = cmd("Runtime.evaluate", {"expression": "(async()=>{const f=document.querySelector('#f').files[0]; if(!f) return 'none'; const b=await f.arrayBuffer(); return f.name+' '+b.byteLength;})()", "awaitPromise": True, "returnByValue": True}, s)
print("page reads:", r.get("result", {}).get("result", {}).get("value"))
cmd("Browser.close", t=10)
for _ in range(40):
    if os.waitpid(pid, os.WNOHANG)[0]: break
    time.sleep(0.05)
else:
    os.killpg(pid, signal.SIGKILL); os.waitpid(pid, 0)
