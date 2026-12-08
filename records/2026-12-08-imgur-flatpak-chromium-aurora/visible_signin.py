#!/usr/bin/env python3
"""Visible sign-in window through a Flatpak Chromium on the builder's desktop (#2419): signIn opens imgur.com's sign-in
page in a visible window with the destination's own profile; nobody signs in, so the request is cancelled, the window
must go, and signOut must delete the profile folder. Usage: visible_signin.py WORKER LAUNCHER APP_ID SHOT.png"""
import json, os, subprocess, sys, time
worker, launcher, app, shot = sys.argv[1:5]
# The Plasma session's own environment, so the window opens on the desktop.
env = dict(os.environ)
pid = subprocess.run(["pgrep", "-u", str(os.getuid()), "-x", "plasmashell"], capture_output=True, text=True).stdout.split()[0]
for item in open("/proc/%s/environ" % pid, "rb").read().split(b"\0"):
    k, _, v = item.decode(errors="replace").partition("=")
    if k in ("WAYLAND_DISPLAY", "DISPLAY", "XDG_RUNTIME_DIR", "DBUS_SESSION_BUS_ADDRESS", "XDG_CURRENT_DESKTOP", "XDG_SESSION_TYPE"): env[k] = v
settings = {"account": "signedIn", "browser": "chromium", "browserPath": launcher, "uploadUrl": "https://imgur.com/upload", "requestTimeoutMs": 180000}
dest = {"providerId": "imgur", "profileId": "imgur-flatpak-visible", "profileRevision": "r1", "settings": settings, "credentials": {"mode": "session", "reference": None}}
profile = os.path.expanduser("~/.var/app/%s/putgd/imgur/imgur-flatpak-visible" % app)
def visible():
    out = subprocess.run(["ps", "-u", str(os.getuid()), "-o", "args="], capture_output=True, text=True).stdout.splitlines()
    return [l for l in out if "--user-data-dir=" + profile in l]
p = subprocess.Popen([worker, "--stdio"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env)
p.stdin.write(json.dumps({"schemaVersion": 1, "method": "signIn", "destination": dest}) + "\n"); p.stdin.flush()
time.sleep(12)
first = visible()
print("browser processes with the sign-in profile:", len(first), "| headless:", any("--headless" in l for l in first))
print("profile folder mode:", oct(os.stat(profile).st_mode & 0o777))
r = subprocess.run(["spectacle", "-b", "-n", "-f", "-o", shot], env=env, capture_output=True, text=True, timeout=30)
print("screenshot:", r.returncode, os.path.exists(shot))
p.stdin.write(json.dumps({"cancel": True}) + "\n"); p.stdin.flush()
answer = None
for line in p.stdout:
    m = json.loads(line)
    if "ok" in m: answer = m; break
p.wait(timeout=30)
print("signIn answer:", json.dumps({"ok": answer.get("ok"), "error": (answer.get("error") or {}).get("code")}))
time.sleep(2)
print("browser processes after cancel:", len(visible()))
p = subprocess.run([worker, "--stdio"], input=json.dumps({"schemaVersion": 1, "method": "signOut", "destination": dest}) + "\n", capture_output=True, text=True, env=env, timeout=60)
print("signOut:", p.stdout.strip()[:300])
print("profile folder exists after sign-out:", os.path.exists(profile))
