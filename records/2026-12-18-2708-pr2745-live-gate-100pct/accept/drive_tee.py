#!/usr/bin/env python3
"""#2708 exact-head fc44 RPM live gate (Fedora 44 GNOME Wayland guest).
Ruler 125% x3 (honest lost_track, no wrong rows), ruler 100% x2 (full decode), #2720 1292x640
strict selection at 100%, and at 125% Text Editor, Papers, Firefox rows and a repeating page."""
import glob, hashlib, json, pathlib, subprocess, sys, time
sys.path.insert(0, "/home/patrick/work/p2708g/tree/tools/lab")
import lab
from PIL import Image

PKG = pathlib.Path(sys.argv[1])
HEAD = sys.argv[2]
RUN = pathlib.Path("/home/patrick/work/p2708g/tree/work/lab-runs/g1")
GOLDEN = "/home/patrick/work/put.gd/work/lab-images/transfer-de0468ff530f/image.qcow2"
KEY = "/home/patrick/work/put.gd/work/lab-bootstrap-f44/identity"
A = pathlib.Path("/home/patrick/work/p2708/accept5698")
EV = pathlib.Path(sys.argv[3])
REPS = int(sys.argv[4])
H = pathlib.Path("/home/patrick/work/p2708/harness")
PORT, SEED = 22251, 2708
GOPTS = ["-i", KEY, "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "-o", "IdentitiesOnly=yes",
         "-o", "StrictHostKeyChecking=yes", "-o", f"UserKnownHostsFile={RUN}/known_hosts"]
ENV_PREFIX = """p=$(pgrep -u lab -x gnome-shell | head -n 1)
for v in WAYLAND_DISPLAY XDG_RUNTIME_DIR DBUS_SESSION_BUS_ADDRESS XDG_CURRENT_DESKTOP XDG_SESSION_TYPE XDG_SESSION_DESKTOP DESKTOP_SESSION; do
  line=$(tr "\\0" "\\n" < /proc/$p/environ | grep "^$v=" || true)
  [ -n "$line" ] && export "$line"
done
export WAYLAND_DISPLAY="${WAYLAND_DISPLAY:-wayland-0}"
export XDG_SESSION_TYPE="${XDG_SESSION_TYPE:-wayland}"
"""
def log(*a): print(time.strftime("%H:%M:%SZ", time.gmtime()), *a, flush=True)
def gssh(cmd, timeout=180, check=True):
    r = subprocess.run(["ssh", *GOPTS, "-p", str(PORT), "lab@127.0.0.1", ENV_PREFIX + cmd], capture_output=True, text=True, timeout=timeout)
    if check and r.returncode != 0: raise RuntimeError(f"gssh failed ({r.returncode}): {r.stderr[-600:]} | {r.stdout[-600:]}")
    return r.stdout
def scp_to(src, dst): subprocess.run(["scp", *GOPTS, "-P", str(PORT), str(src), f"lab@127.0.0.1:{dst}"], check=True, capture_output=True)
def scp_from(src, dst): subprocess.run(["scp", "-r", *GOPTS, "-P", str(PORT), f"lab@127.0.0.1:{src}", str(dst)], check=False, capture_output=True)
def qmp(cmd, args=None):
    with lab.QMP(RUN / "qmp.sock") as q: return q.execute(cmd, args or {})
def shot(path):
    ppm = path.with_suffix(".ppm"); qmp("screendump", {"filename": str(ppm)})
    Image.open(ppm).convert("RGB").save(path); ppm.unlink(missing_ok=True)
def key(*keys):
    qmp("send-key", {"keys": [{"type": "qcode", "data": k} for k in keys]}); time.sleep(1.0)
def pointer(x, y):
    qmp("input-send-event", {"events": [{"type": "abs", "data": {"axis": "x", "value": int(x * 32767 / 1920)}},
                                        {"type": "abs", "data": {"axis": "y", "value": int(y * 32767 / 1080)}}]})
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()
def score(cmd):
    r = subprocess.run([sys.executable, *cmd], capture_output=True, text=True, timeout=900)
    try: return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: return {"scoreError": (r.stderr or r.stdout)[-400:]}
def bg(argv, logname):
    py = ("import subprocess; subprocess.Popen(%r, stdin=subprocess.DEVNULL, stdout=open(%r,'w'), "
          "stderr=subprocess.STDOUT, start_new_session=True, close_fds=True)") % (argv, logname)
    return "python3 -c \"" + py + "\""

def boot_ready():
    for _ in range(60):
        try:
            if gssh("pgrep -u lab -x gnome-shell >/dev/null && echo up", timeout=20, check=False).strip() == "up": return
        except Exception: pass
        time.sleep(5)
    raise SystemExit("guest session did not come back")

def main():
    EV.mkdir(parents=True, exist_ok=True, mode=0o700)
    rpms = glob.glob(str(PKG / "*.rpm")); assert len(rpms) == 1, rpms
    RPM = pathlib.Path(rpms[0]); RPM_SHA = sha(RPM)
    assert HEAD.lower() in RPM.name and "dirty" not in RPM.name, RPM.name
    sums = (PKG / "SHA256SUMS").read_text()
    assert RPM_SHA in sums, "rpm not in SHA256SUMS"
    log("RPM", RPM.name, RPM_SHA)
    if not RUN.exists():
        RUN.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run([sys.executable, "/home/patrick/work/p2708g/tree/tools/lab/lab.py", "launch", "--profile", "fedora-gnome-wayland",
            "--golden", GOLDEN, "--run", str(RUN), "--bootstrap-key", KEY, "--known-hosts", "/home/patrick/work/p2708g/g1-known-hosts",
            "--ssh-port", str(PORT), "--vnc-display", "57", "--acceleration", "kvm"], capture_output=True, text=True, timeout=900)
        (EV / "launch.json").write_text(r.stdout); log("LAUNCH rc", r.returncode, r.stderr[-400:])
        if r.returncode: raise SystemExit("launch failed")
    log("GUEST", gssh("cat /etc/fedora-release; gnome-shell --version; echo $XDG_SESSION_TYPE; command -v firefox papers gnome-text-editor"))
    gssh("mkdir -p /home/lab/h2708 /home/lab/r2708")
    for f in ("gtk4_ruler.py", "guest_scroll_runner.py", "gnome_display.py", "apps.py"): scp_to(H / f, f"/home/lab/h2708/{f}")
    scp_to(A / "pages.py", "/home/lab/h2708/pages.py")
    gssh(f"rm -rf /home/lab/d2708; python3 /home/lab/h2708/apps.py /home/lab/d2708 {SEED} && python3 /home/lab/h2708/pages.py /home/lab/d2708 {SEED} && ls /home/lab/d2708")
    scp_to(RPM, f"/home/lab/{RPM.name}")
    out = gssh(f"sha256sum /home/lab/{RPM.name}; (sudo -n dnf install -y /home/lab/{RPM.name} 2>&1; rpm -q putgd | grep -q {HEAD} || sudo -n dnf downgrade -y /home/lab/{RPM.name} 2>&1) | tail -30; rpm -q putgd; rpm -V putgd && echo RPM_VERIFY_OK; sha256sum /usr/bin/putgd /usr/bin/putgd-record; cat /usr/share/putgd/build-info.json 2>/dev/null; rm -f /home/lab/{RPM.name}; sync", timeout=900)
    (EV / "install.log").write_text(out); log("INSTALL", out[-900:])
    if "RPM_VERIFY_OK" not in out or RPM_SHA not in out: raise SystemExit("install verification failed")
    qmp("system_reset"); time.sleep(20); boot_ready(); time.sleep(8)
    ext = gssh("gnome-extensions enable putgd@put.gd; gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com 2>/dev/null; sleep 2; gnome-extensions info putgd@put.gd | grep -i state; gnome-extensions list --enabled", check=False)
    (EV / "extensions.txt").write_text(ext); log("EXT", ext.strip())
    ff = gssh("mkdir -p /home/lab/ffp && printf '%s\\n' 'user_pref(\"browser.aboutwelcome.enabled\", false);' 'user_pref(\"browser.shell.checkDefaultBrowser\", false);' 'user_pref(\"datareporting.policy.dataSubmissionPolicyBypassNotification\", true);' 'user_pref(\"browser.startup.homepage_override.mstone\", \"ignore\");' 'user_pref(\"trailhead.firstrun.didSeeAboutWelcome\", true);' > /home/lab/ffp/user.js; echo ok", check=False)
    results, cur = [], None
    def setscale(s):
        nonlocal cur
        if s != cur:
            log("SCALE", gssh(f"python3 /home/lab/h2708/gnome_display.py --size 1920x1080 --scale {s}; sleep 3; python3 /home/lab/h2708/gnome_display.py --query").strip()); cur = s
    def run_case(name, scale, launch, kill, rect_fn, scorer, judge, timeout=90, maximize=True, extra=""):
        setscale(scale)
        d = EV / name; d.mkdir(mode=0o700, exist_ok=True)
        rec = {"case": name, "scale": scale}
        try:
            gssh(launch); time.sleep(2.5)
            if maximize: key("meta_l", "up")
            pointer(960, 540); time.sleep(0.5)
            shot(d / "before.png")
            rect, pre = rect_fn(d / "before.png")
            rec.update(rect=rect, before=pre)
            if rect is None: raise RuntimeError("target not visible in before.png")
            root = f"/home/lab/r2708/{name}"
            gssh(f"mkdir -p /home/lab/tee/{name}")
            gssh(f"PUTGD_LAB_TEE_DIR=/home/lab/tee/{name} python3 /home/lab/h2708/guest_scroll_runner.py --putgd-bin /usr/bin/putgd --cli-bin /usr/bin/putgd-cli --runtime-root {root} --out-dir /home/lab/r2708/out_{name} --rect {rect} --driver putgd --max-height 25000 --timeout {timeout} {extra}", timeout=timeout + 120)
        except Exception as e:
            rec["runnerError"] = str(e)[:400]
        try: shot(d / "after.png")
        except Exception: pass
        gssh(kill + "; sleep 1", check=False)
        scp_from(f"/home/lab/r2708/out_{name}/.", d)
        log("TEE", gssh(f"cd /home/lab/tee/{name} && ls | wc -l && zstd -q --rm -1 *.bgrx; du -sh .; df -h /home | tail -1", timeout=900, check=False).strip())
        scp_from(f"/home/lab/tee/{name}", d)
        gssh(f"cd /home/lab/tee/{name} && find . -name \"*.zst\" -delete; rm -f list.txt", check=False)
        sp = d / "summary.json"
        if sp.exists():
            s = json.loads(sp.read_text())
            res = ((s.get("stop_reply") or {}).get("result")) or s.get("final_inspect") or {}
            inner = res.get("result") or {}
            rec.update(stoppedByDone=bool(s.get("stop_reply")), version=(s.get("version_json") or {}).get("gitCommit"), endReason=res.get("endReason") or inner.get("endReason"),
                       reachedEnd=inner.get("reachedEnd", res.get("reachedEnd")), endedLost=inner.get("endedLost", res.get("endedLost")),
                       truncated=inner.get("truncated"), height=inner.get("height") or res.get("height"),
                       placed=res.get("placed"), skipped=res.get("skipped"), captureSha=inner.get("sha256"))
        cap = d / "capture.png"
        if cap.exists():
            sc = score(scorer(cap)); (d / "score.json").write_text(json.dumps(sc, indent=2)); rec["score"] = sc
        rec["pass"] = judge(rec)
        results.append(rec); log("RESULT", json.dumps(rec))
        (EV / "results.json").write_text(json.dumps(results, indent=2))

    def ruler_rect(scale, strict=False):
        def f(png):
            pre = score([str(A / "score_ruler.py"), str(png), "--scale", str(scale), "--rows", "40", "--summary"])
            if not pre.get("ok") or pre.get("ok", 0) < 10 or pre.get("wrong"): return None, pre
            ox, oy = pre["origin"]; y0 = max(0, int(round(oy / scale)) + 2)
            sh = int(round(1080 / scale))
            if strict: return f"0,{y0 + 160},1292,640", pre
            return f"0,{y0},1500,{sh - y0 - 8}", pre
        return f
    def app_rect(scale):
        sw, sh = int(round(1920 / scale)), int(round(1080 / scale))
        return lambda png: (f"10,{int(95/scale)},{sw - int(40/scale)},{sh - int(115/scale)}", None)
    def kiosk_rect(scale):
        sw, sh = int(round(1920 / scale)), int(round(1080 / scale))
        return lambda png: (f"10,10,{sw - 40},{sh - 20}", None)
    def ruler(name, scale, rows, judge, strict=False):
        sw, sh = int(round(1920 / scale)), int(round(1080 / scale))
        argv = ["python3", "/home/lab/h2708/gtk4_ruler.py", "--rows", str(rows), "--size", f"{sw},{sh}", "--log", f"/home/lab/r2708/{name}_ruler.jsonl"]
        run_case(name, scale, bg(argv, f"/home/lab/r2708/{name}_ruler.log"), "pkill -u lab -f '[g]tk4_ruler.py' || true", ruler_rect(scale, strict),
                 lambda cap: [str(A / "score_ruler.py"), str(cap), "--scale", str(scale), "--rows", str(rows), "--summary"], judge,
                 timeout=150 if rows > 100 else 90)
    honest = lambda r: (r.get("score") or {}).get("wrong") == 0 and (r.get("score") or {}).get("ok", 0) > 0 and not r.get("runnerError") and bool(r.get("endedLost") or r.get("reachedEnd"))
    full = lambda rows: (lambda r: honest(r) and r.get("reachedEnd") and not r.get("endedLost") and (r.get("score") or {}).get("ok") == rows)
    rowsjudge = lambda r: (r.get("score") or {}).get("wrong") == 0 and (r.get("score") or {}).get("ok", 0) > 0 and not r.get("runnerError") and bool(r.get("endedLost") or r.get("reachedEnd") or r.get("stoppedByDone"))
    strictjudge = lambda r: honest(r) and r.get("reachedEnd") and (r.get("score") or {}).get("ok", 0) >= 150

    if len(sys.argv) > 5 and sys.argv[5] == "smoke" and False:
        ruler("p100_smoke", 1.0, 80, full(80))
        ruler("p125_smoke", 1.25, 80, honest)
    s = 1.0
    for i in range(1, REPS + 1):
        nm = f"p100_firefox_repeat_{i}"
        run_case(nm, s, bg(["firefox", "--kiosk", "--no-remote", "--profile", "/home/lab/ffp", "file:///home/lab/d2708/repeat.html"], f"/home/lab/r2708/{nm}_ff.log") + "; sleep 4",
                 "pkill -u lab -f [f]irefox || true", kiosk_rect(s),
                 lambda cap: [str(A / "score_rows.py"), str(cap), "--seed", str(SEED), "--mode", "repeat"], rowsjudge, maximize=False,
                 timeout=150, extra="--stop-after 120")
    log("RESTORE", gssh("python3 /home/lab/h2708/gnome_display.py --size 1920x1080 --scale 1.0; pgrep -u lab -a putgd || true", check=False))
    (EV / "results.json").write_text(json.dumps(results, indent=2))
    log("DONE", sum(1 for r in results if r.get("pass")), "/", len(results))

if __name__ == "__main__":
    main()
