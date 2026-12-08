#!/usr/bin/env python3
"""Flatpak Chromium-family Imgur proof on aurora (#2419), from #2435's Firefox driver: detectBrowsers, testUpload
(unless --skip-test), a real anonymous upload, fetch its link, delete, check the link is gone. BROWSER is "auto" or a
Flatpak's exported launcher (<installation>/exports/bin/<id>), saved as the destination's Chromium-family program.
Delete keys are redacted in everything printed and kept only in a 0600 file until the delete is confirmed.
Usage: flatpak_chromium_run.py WORKER OUTDIR BROWSER [--skip-test]"""
import http.client, json, os, struct, subprocess, sys, time, uuid, zlib, datetime
from urllib.parse import urlparse

worker, out, browser = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
settings = {"account": "anonymous", "browser": "auto" if browser == "auto" else "chromium", "browserPath": "" if browser == "auto" else browser, "uploadUrl": "https://imgur.com/upload", "requestTimeoutMs": 180000}
destination = {"providerId": "imgur", "profileId": "imgur-flatpak-chromium-proof", "profileRevision": "r1", "settings": settings,
               "credentials": {"mode": "session", "reference": None}}
log = open(os.path.join(out, "live-run.jsonl"), "a")
log.write(json.dumps({"browser": browser}) + "\n")

def redact(v):
    if isinstance(v, dict):
        return {k: ("[redacted]" if k in ("deletehash", "albumDeletehash") and isinstance(x, str) else redact(x)) for k, x in v.items()}
    if isinstance(v, list):
        return [redact(x) for x in v]
    return v

def note(**kw):
    kw["utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    line = json.dumps(redact(kw))
    log.write(line + "\n"); log.flush(); print(line, flush=True)

def call(method, **extra):
    req = {"schemaVersion": 1, "method": method, "destination": destination, **extra}
    p = subprocess.Popen([worker, "--stdio"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    p.stdin.write(json.dumps(req) + "\n"); p.stdin.flush()
    answer = None
    for line in p.stdout:
        msg = json.loads(line)
        if msg.get("event") == "checkpoint":
            note(method=method, checkpoint=msg.get("journal", {}).get("phase", "?"))
            p.stdin.write(json.dumps({"ack": True}) + "\n"); p.stdin.flush(); continue
        if "ok" in msg:
            answer = msg; break
    p.stdin.close(); p.wait(timeout=30)
    note(method=method, answer=answer)
    return answer

def get(url):
    u = urlparse(url)
    c = http.client.HTTPSConnection(u.netloc, timeout=30)
    c.request("GET", u.path, headers={"User-Agent": "Mozilla/5.0"})
    r = c.getresponse(); body = r.read()
    return r.status, r.getheader("Location"), r.getheader("Content-Type"), body

def png(w, h, seed):
    rows = b"".join(b"\x00" + bytes(v for x in range(w) for v in ((x * 7 + y * 3 + seed) % 256, (x * y + seed) % 256, (seed * 13 + y) % 256)) for y in range(h))
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")

call("detectBrowsers")
t = call("testUpload") if "--skip-test" not in sys.argv else None
bytes_ = png(64, 48, int(time.time()) % 251)
path = os.path.join(out, "flatpak-proof.png")
open(path, "wb").write(bytes_)
artifact = {"id": str(uuid.uuid4()), "path": path, "name": "flatpak-proof.png", "mime": "image/png", "category": "images", "sha256": "0", "bytes": len(bytes_)}
u = call("upload", artifact=artifact, candidate="flatpak-proof.png", publicationId=str(uuid.uuid4()), objectReference={"nonce": uuid.uuid4().hex})
receipt = (u or {}).get("result", {}).get("receipt")
if not receipt:
    note(stop="no receipt"); sys.exit(1)
# The delete keys, kept only in a private file on this host until the deletion is confirmed.
keep = os.path.join(out, "receipt.private.json")
fd = os.open(keep, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
with os.fdopen(fd, "w") as f: json.dump(receipt, f)
link = receipt.get("directUrl") or ""
if not link:
    for k, v in receipt.items():
        if isinstance(v, str) and v.startswith("https://i.imgur.com/"): link = v
status, loc, ctype, body = get(link)
note(fetch=link, status=status, contentType=ctype, bytes=len(body), sameBytes=body == bytes_, location=loc)
r = call("remove", receipt=receipt)
time.sleep(3)
status, loc, ctype, body = get(link)
note(after_delete=link, status=status, location=loc)
if (r or {}).get("ok"):
    os.remove(keep); note(receipt_file="removed after confirmed deletion")

for a in {receipt.get("objectReference", {}).get("albumId")} - {None}:
    c = http.client.HTTPSConnection("api.imgur.com", timeout=30)
    c.request("GET", "/3/album/" + a, headers={"Authorization": "Client-ID " + receipt["objectReference"].get("clientId", "")})
    note(album=a, status=c.getresponse().status)
