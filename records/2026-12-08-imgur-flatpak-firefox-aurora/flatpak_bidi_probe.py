#!/usr/bin/env python3
"""#2419 probe: can a Flatpak Firefox be driven over WebDriver BiDi on a loopback port from the host,
with a profile and an image file the sandbox can read? Headless, one run, its own process group.
Prints one JSON line per step."""
import base64, json, os, re, select, signal, socket, struct, subprocess, sys, time, zlib

APP = "org.mozilla.firefox"
base = os.path.expanduser(f"~/.var/app/{APP}/putgd-probe")
profile = os.path.join(base, "profile")
os.makedirs(profile, exist_ok=True)
os.chmod(base, 0o700)

def say(**kw):
    print(json.dumps(kw), flush=True)

def png():
    raw = b"".join(b"\x00" + b"\xff\x80\x00" * 8 for _ in range(8))
    c = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return b"\x89PNG\r\n\x1a\n" + c(b"IHDR", struct.pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0)) + c(b"IDAT", zlib.compress(raw)) + c(b"IEND", b"")

image = os.path.join(base, "probe.png")
open(image, "wb").write(png())

argv = ["flatpak", "run", APP, "--headless", "--no-remote", "--new-instance", "--profile", profile,
        "--remote-debugging-port=0", "about:blank"]
say(step="start", argv=argv)
t0 = time.time()
proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                        start_new_session=True)
url = None
buf = b""
while time.time() - t0 < 60 and url is None:
    r, _, _ = select.select([proc.stderr], [], [], 1)
    if r:
        chunk = os.read(proc.stderr.fileno(), 4096)
        if not chunk:
            break
        buf += chunk
        m = re.search(rb"WebDriver BiDi listening on (ws://[^\s]+)", buf)
        if m:
            url = m.group(1).decode()
say(step="listening", url=url, seconds=round(time.time() - t0, 1), stderr_tail=buf.decode(errors="replace")[-400:] if not url else None)

def cleanup():
    try:
        os.killpg(proc.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL); proc.wait()
    left = subprocess.run(["pgrep", "-f", "putgd-probe/profile"], capture_output=True, text=True).stdout.split()
    say(step="cleanup", leftover=[p for p in left if p != str(os.getpid())])

if not url:
    cleanup(); sys.exit(1)

# Minimal RFC 6455 client.
host, port = re.match(r"ws://([^:/]+):(\d+)", url).groups()
s = socket.create_connection((host, int(port)), timeout=20)
key = base64.b64encode(os.urandom(16)).decode()
s.sendall((f"GET /session HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
           f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
head = b""
while b"\r\n\r\n" not in head:
    head += s.recv(1)
say(step="handshake", status=head.split(b"\r\n")[0].decode())

def send(obj):
    data = json.dumps(obj).encode(); mask = os.urandom(4)
    hdr = bytes([0x81]) + (bytes([0x80 | len(data)]) if len(data) < 126 else bytes([0x80 | 126]) + struct.pack(">H", len(data)))
    s.sendall(hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

def recv_exact(n):
    out = b""
    while len(out) < n:
        out += s.recv(n - len(out))
    return out

def recv():
    b0, b1 = recv_exact(2)
    n = b1 & 0x7f
    if n == 126: n = struct.unpack(">H", recv_exact(2))[0]
    elif n == 127: n = struct.unpack(">Q", recv_exact(8))[0]
    return json.loads(recv_exact(n))

ids = iter(range(1, 1000))
def call(method, params):
    i = next(ids); send({"id": i, "method": method, "params": params})
    while True:
        m = recv()
        if m.get("id") == i:
            return m

try:
    r = call("session.new", {"capabilities": {}})
    say(step="session.new", type=r.get("type"), browser=r.get("result", {}).get("capabilities", {}).get("browserVersion"))
    tree = call("browsingContext.getTree", {})
    ctx = tree["result"]["contexts"][0]["context"]
    page = "data:text/html,<input type=file id=f>"
    r = call("browsingContext.navigate", {"context": ctx, "url": page, "wait": "complete"})
    say(step="navigate", type=r.get("type"))
    node = call("script.evaluate", {"expression": "document.getElementById('f')", "target": {"context": ctx}, "awaitPromise": False})
    ref = node["result"]["result"]
    r = call("input.setFiles", {"context": ctx, "element": {"sharedId": ref.get("sharedId")}, "files": [image]})
    say(step="input.setFiles", type=r.get("type"), error=r.get("error"), message=r.get("message"))
    js = ("(async()=>{const f=document.getElementById('f').files[0];if(!f)return 'none';"
          "const b=new Uint8Array(await f.arrayBuffer());return f.name+' '+f.size+' '+b[1]+b[2]+b[3];})()")
    r = call("script.evaluate", {"expression": js, "target": {"context": ctx}, "awaitPromise": True})
    say(step="file read in page", value=r.get("result", {}).get("result", {}).get("value"), expectBytes=len(png()))
    r = call("browsingContext.navigate", {"context": ctx, "url": "https://imgur.com/upload", "wait": "complete"})
    title = call("script.evaluate", {"expression": "document.title", "target": {"context": ctx}, "awaitPromise": False})
    say(step="imgur page", type=r.get("type"), title=title.get("result", {}).get("result", {}).get("value"))
    call("session.end", {})
finally:
    s.close(); cleanup()
