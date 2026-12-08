#!/usr/bin/env python3
"""SIGKILL putgd-imgur-worker while its Flatpak browser is up, as the resident's watchdog or OOM would, and list
what is left. The upload page is a dead loopback address, so nothing reaches Imgur.
Usage: killworker.py WORKER LAUNCHER APP_ID"""
import json, os, signal, socket, subprocess, sys, threading, time, uuid
worker, launcher, app = sys.argv[1:4]
# A loopback "page" that accepts and never answers, so the browser stays up waiting for it.
hold = socket.socket(); hold.bind(("127.0.0.1", 0)); hold.listen(16); held = []
threading.Thread(target=lambda: [held.append(hold.accept()) for _ in iter(int, 1)], daemon=True).start()
settings = {"account": "anonymous", "browser": "chromium", "browserPath": launcher, "uploadUrl": "http://127.0.0.1:%d/upload" % hold.getsockname()[1], "requestTimeoutMs": 60000}
dest = {"providerId": "imgur", "profileId": "imgur-killtest", "profileRevision": "r1", "settings": settings, "credentials": {"mode": "session", "reference": None}}
path = os.path.expanduser("~/work/imgur-chromium-fp/kill.png")
open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + os.urandom(64))
art = {"id": str(uuid.uuid4()), "path": path, "name": "kill.png", "mime": "image/png", "category": "images", "sha256": "0", "bytes": 72}
p = subprocess.Popen([worker, "--stdio"], stdin=subprocess.PIPE, stdout=open(os.path.expanduser("~/work/imgur-chromium-fp/kill-worker.out"), "w"), stderr=subprocess.DEVNULL, text=True)
p.stdin.write(json.dumps({"schemaVersion": 1, "method": "upload", "destination": dest, "artifact": art, "candidate": "kill.png", "publicationId": str(uuid.uuid4()), "objectReference": {"nonce": "k"}}) + "\n"); p.stdin.flush()
folder = os.path.expanduser("~/.var/app/%s/putgd/imgur-run-" % app)
def mine():
    out = subprocess.run(["ps", "-u", str(os.getuid()), "-o", "pid=,args="], capture_output=True, text=True).stdout.splitlines()
    return [l for l in out if folder in l]
def zygotes():
    out = subprocess.run(["ps", "-u", str(os.getuid()), "-o", "args="], capture_output=True, text=True).stdout.splitlines()
    return sum(1 for l in out if l.startswith("/usr/bin/bwrap") and "type=zygote" in l)
z0 = zygotes()
for _ in range(200):
    if len(mine()) >= 3: break
    time.sleep(0.1)
time.sleep(3)
print("browser processes before the kill:", len(mine()), "portal zygotes:", zygotes() - z0)
p.send_signal(signal.SIGKILL); p.wait()
for wait in (1, 3, 6):
    time.sleep(wait)
    print("after %ds: browser processes %d, extra portal zygotes %d" % (wait, len(mine()), zygotes() - z0))
os.remove(path)
