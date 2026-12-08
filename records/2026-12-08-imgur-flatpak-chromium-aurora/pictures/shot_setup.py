#!/usr/bin/env python3
"""#2475 picture, step 1: a private resident of the dev build on aurora's Plasma session (own XDG folders, own
runtime dir; the real HOME so the installed Flatpaks are found), Destinations open with a new Imgur destination and
Check browser run. Prints the Imgur form's inspect. Usage: shot_setup.py BUILD_DIR RUN_DIR"""
import json, os, subprocess, sys, time
build, run = sys.argv[1], sys.argv[2]
uid = os.getuid()
env = {k: v for k, v in os.environ.items() if k in ("HOME", "PATH", "LANG", "USER", "LOGNAME", "SHELL")}
pid = subprocess.run(["pgrep", "-u", str(uid), "-x", "plasmashell"], capture_output=True, text=True).stdout.split()[0]
for item in open("/proc/%s/environ" % pid, "rb").read().split(b"\0"):
    k, _, v = item.decode(errors="replace").partition("=")
    if k in ("WAYLAND_DISPLAY", "DISPLAY", "DBUS_SESSION_BUS_ADDRESS", "XDG_CURRENT_DESKTOP", "XDG_SESSION_TYPE", "XDG_SESSION_DESKTOP", "KDE_FULL_SESSION", "QT_QPA_PLATFORMTHEME", "XDG_DATA_DIRS", "XDG_CONFIG_DIRS"): env[k] = v
env["WAYLAND_DISPLAY"] = "/run/user/%d/%s" % (uid, env.get("WAYLAND_DISPLAY", "wayland-0").split("/")[-1])
runtime = "/run/user/%d/ishot" % uid
os.makedirs(runtime, mode=0o700, exist_ok=True)
env["XDG_RUNTIME_DIR"] = runtime
for name, sub in (("XDG_CONFIG_HOME", "config"), ("XDG_DATA_HOME", "data"), ("XDG_CACHE_HOME", "cache"), ("XDG_STATE_HOME", "state")):
    env[name] = os.path.join(run, sub); os.makedirs(env[name], exist_ok=True)
env["QT_ACCESSIBILITY"] = "1"
env["QT_LINUX_ACCESSIBILITY_ALWAYS_ON"] = "1"
# Flatpak finds its user installation under XDG_DATA_HOME; the real one, while put.gd keeps its own data private.
env["FLATPAK_USER_DIR"] = os.path.join(env["HOME"], ".local/share/flatpak")
sock = runtime + "/putgd/session.sock"
assert len(sock.encode()) <= 107, sock
json.dump(env, open(os.path.join(run, "env.json"), "w"))
if not os.path.exists(sock):
    subprocess.Popen(["setsid", "-f", os.path.join(build, "putgd"), "--background"], env=env, stdin=subprocess.DEVNULL,
                     stdout=open(os.path.join(run, "resident.log"), "a"), stderr=subprocess.STDOUT)
    for _ in range(100):
        if os.path.exists(sock): break
        time.sleep(0.2)
def cli(method, params=None):
    r = subprocess.run([os.path.join(build, "putgd-cli"), method, json.dumps(params or {})], env=env, capture_output=True, text=True, timeout=60)
    try: return json.loads(r.stdout)
    except Exception: return {"raw": r.stdout[:300], "err": r.stderr[:300]}
print("show:", json.dumps(cli("ui.show", {"view": "destinations"}))[:300])
for _ in range(60):
    a = cli("ui.imgurDestination", {"action": "add", "label": "Imgur"})
    if (a.get("error") or {}).get("code") != "ui_view_closed": break
    time.sleep(0.5)
print("viewState:", json.dumps(cli("ui.viewState", {}))[:400])
print("add:", a.get("ok"), (a.get("error") or {}).get("code"))
for _ in range(60):
    i = cli("ui.imgurDestination", {"action": "inspect"})
    if (i.get("result") or {}).get("setupRunning") is False: break
    time.sleep(0.5)
c = cli("ui.imgurDestination", {"action": "check"})
print("check:", c.get("ok"), (c.get("error") or {}).get("code"))
for _ in range(120):
    i = cli("ui.imgurDestination", {"action": "inspect"})
    r = i.get("result") or {}
    if r.get("busy") == "none" and r.get("browsers"): break
    time.sleep(0.5)
r = i.get("result") or {}
print("browserChoice:", r.get("browserChoice"), "| checkResult:", r.get("checkResult"))
for b in r.get("browsers", []): print("  ", b)
print("saved:", r.get("saved"))
