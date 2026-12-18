#!/usr/bin/env python3
"""#2708 live gate at 100% (Fedora 44 GNOME Wayland guest): exact-head fc44 RPM and nightly.
drive_gate.py EVDIR HEADPKG HEADSHA BASEPKG BASESHA REPEATS
Per build: ruler x2, Text Editor with the caret inside the scrolled text x2, Papers, Firefox rows,
Firefox text page with a focused input x2, a terminal paging the rows with its cursor visible x2;
head only: repeat.html x REPEATS."""
import glob, hashlib, json, pathlib, subprocess, sys, time
sys.path.insert(0, "/home/patrick/work/p2708g/tree/tools/lab")
import lab
from PIL import Image

RUN = pathlib.Path("/home/patrick/work/p2708g/tree/work/lab-runs/g2")
GOLDEN = "/home/patrick/work/put.gd/work/lab-images/transfer-de0468ff530f/image.qcow2"
KEY = "/home/patrick/work/put.gd/work/lab-bootstrap-f44/identity"
A = pathlib.Path("/home/patrick/work/p2708/accept5698")
EVROOT = pathlib.Path(sys.argv[1])
BUILDS = [("head", pathlib.Path(sys.argv[2]), sys.argv[3]), ("base", pathlib.Path(sys.argv[4]), sys.argv[5])]
REPS = int(sys.argv[6])
G = pathlib.Path("/home/patrick/work/p2708g/gate")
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
def click(x, y):
    pointer(x, y); time.sleep(0.3)
    qmp("input-send-event", {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]}); time.sleep(0.1)
    qmp("input-send-event", {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]}); time.sleep(0.5)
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
    EVROOT.mkdir(parents=True, exist_ok=True, mode=0o700)
    if not RUN.exists():
        RUN.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run([sys.executable, "/home/patrick/work/p2708g/tree/tools/lab/lab.py", "launch", "--profile", "fedora-gnome-wayland",
            "--golden", GOLDEN, "--run", str(RUN), "--bootstrap-key", KEY, "--known-hosts", "/home/patrick/work/p2708g/g1-known-hosts",
            "--ssh-port", str(PORT), "--vnc-display", "57", "--acceleration", "kvm"], capture_output=True, text=True, timeout=900)
        (EVROOT / "launch.json").write_text(r.stdout); log("LAUNCH rc", r.returncode, r.stderr[-400:])
        if r.returncode: raise SystemExit("launch failed")
    log("GUEST", gssh("cat /etc/fedora-release; gnome-shell --version; echo $XDG_SESSION_TYPE; command -v firefox papers gnome-text-editor ptyxis kgx gnome-terminal less"))
    gssh("mkdir -p /home/lab/h2708 /home/lab/r2708")
    for f in ("gtk4_ruler.py", "guest_scroll_runner.py", "gnome_display.py", "apps.py"): scp_to(H / f, f"/home/lab/h2708/{f}")
    scp_to(A / "pages.py", "/home/lab/h2708/pages.py"); scp_to(G / "form_page.py", "/home/lab/h2708/form_page.py")
    gssh(f"rm -rf /home/lab/d2708; python3 /home/lab/h2708/apps.py /home/lab/d2708 {SEED} && python3 /home/lab/h2708/pages.py /home/lab/d2708 {SEED} && python3 /home/lab/h2708/form_page.py /home/lab/d2708 {SEED} && ls /home/lab/d2708")
    term = next((t for t in ("ptyxis", "kgx", "gnome-terminal") if f"/{t}" in gssh(f"command -v {t} || true", check=False)), None)
    log("TERMINAL", term)
    allres = {}
    for label, pkg, sha_expect in BUILDS:
        EV = EVROOT / label; EV.mkdir(mode=0o700, exist_ok=True)
        rpms = glob.glob(str(pkg / "*.rpm")); assert len(rpms) == 1, rpms
        RPM = pathlib.Path(rpms[0]); RPM_SHA = sha(RPM)
        assert sha_expect.lower() in RPM.name and "dirty" not in RPM.name, RPM.name
        assert RPM_SHA in (pkg / "SHA256SUMS").read_text(), "rpm not in SHA256SUMS"
        log("RPM", label, RPM.name, RPM_SHA)
        scp_to(RPM, f"/home/lab/{RPM.name}")
        out = gssh(f"sha256sum /home/lab/{RPM.name}; (sudo -n dnf install -y /home/lab/{RPM.name} 2>&1; rpm -q putgd | grep -q {sha_expect} || sudo -n dnf downgrade -y /home/lab/{RPM.name} 2>&1) | tail -30; rpm -q putgd; rpm -V putgd && echo RPM_VERIFY_OK; sha256sum /usr/bin/putgd /usr/bin/putgd-record; cat /usr/share/putgd/build-info.json 2>/dev/null; rm -f /home/lab/{RPM.name}; sync", timeout=900)
        (EV / "install.log").write_text(out); log("INSTALL", label, out[-700:])
        if "RPM_VERIFY_OK" not in out or RPM_SHA not in out or sha_expect not in gssh("rpm -q putgd"): raise SystemExit("install verification failed")
        qmp("system_reset"); time.sleep(20); boot_ready(); time.sleep(8)
        ext = gssh("gnome-extensions enable putgd@put.gd; gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com 2>/dev/null; sleep 2; gnome-extensions info putgd@put.gd | grep -i state; gnome-extensions list --enabled", check=False)
        (EV / "extensions.txt").write_text(ext); log("EXT", ext.strip())
        # A caret that keeps blinking for the whole capture (GNOME stops it after 10 s idle by default).
        log("BLINK", gssh("gsettings set org.gnome.desktop.interface cursor-blink true; gsettings set org.gnome.desktop.interface cursor-blink-timeout 3600; gsettings get org.gnome.desktop.interface cursor-blink-timeout", check=False).strip())
        gssh("mkdir -p /home/lab/ffp && printf '%s\\n' 'user_pref(\"browser.aboutwelcome.enabled\", false);' 'user_pref(\"browser.shell.checkDefaultBrowser\", false);' 'user_pref(\"datareporting.policy.dataSubmissionPolicyBypassNotification\", true);' 'user_pref(\"browser.startup.homepage_override.mstone\", \"ignore\");' 'user_pref(\"trailhead.firstrun.didSeeAboutWelcome\", true);' > /home/lab/ffp/user.js; echo ok", check=False)
        log("SCALE", gssh("python3 /home/lab/h2708/gnome_display.py --size 1920x1080 --scale 1.0; sleep 3; python3 /home/lab/h2708/gnome_display.py --query").strip())
        results = []
        def run_case(name, launch, kill, rect_fn, scorer, judge, timeout=90, maximize=True, extra="", prep=None):
            d = EV / name; d.mkdir(mode=0o700, exist_ok=True)
            rec = {"case": name, "build": label}
            try:
                gssh(launch); time.sleep(2.5)
                if maximize: key("meta_l", "up")
                if prep: prep()
                pointer(960, 540); time.sleep(0.5)
                shot(d / "before.png")
                rect, pre = rect_fn(d / "before.png")
                rec.update(rect=rect, before=pre)
                if rect is None: raise RuntimeError("target not visible in before.png")
                root = f"/home/lab/r2708/{label}_{name}"
                gssh(f"python3 /home/lab/h2708/guest_scroll_runner.py --putgd-bin /usr/bin/putgd --cli-bin /usr/bin/putgd-cli --runtime-root {root} --out-dir /home/lab/r2708/out_{label}_{name} --rect {rect} --driver putgd --max-height 25000 --timeout {timeout} {extra}", timeout=timeout + 120)
            except Exception as e:
                rec["runnerError"] = str(e)[:400]
            try: shot(d / "after.png")
            except Exception: pass
            gssh(kill + "; sleep 1", check=False)
            scp_from(f"/home/lab/r2708/out_{label}_{name}/.", d)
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
        def ruler_rect(png):
            pre = score([str(A / "score_ruler.py"), str(png), "--scale", "1.0", "--rows", "40", "--summary"])
            if not pre.get("ok") or pre.get("ok", 0) < 10 or pre.get("wrong"): return None, pre
            ox, oy = pre["origin"]; y0 = max(0, int(round(oy)) + 2)
            return f"0,{y0},1500,{1080 - y0 - 8}", pre
        app_rect = lambda png: ("10,95,1880,965", None)
        kiosk_rect = lambda png: ("10,10,1880,1060", None)
        rows_score = lambda cap: [str(A / "score_rows.py"), str(cap), "--seed", str(SEED)]
        honest = lambda r: (r.get("score") or {}).get("wrong") == 0 and (r.get("score") or {}).get("ok", 0) > 0 and not r.get("runnerError") and bool(r.get("endedLost") or r.get("reachedEnd"))
        full = lambda rows: (lambda r: honest(r) and r.get("reachedEnd") and not r.get("endedLost") and (r.get("score") or {}).get("ok") == rows)
        rowsjudge = lambda r: (r.get("score") or {}).get("wrong") == 0 and (r.get("score") or {}).get("ok", 0) > 0 and not r.get("runnerError") and bool(r.get("endedLost") or r.get("reachedEnd") or r.get("stoppedByDone"))
        ff = lambda nm, page: bg(["firefox", "--kiosk", "--no-remote", "--profile", "/home/lab/ffp", f"file:///home/lab/d2708/{page}"], f"/home/lab/r2708/{label}_{nm}_ff.log") + "; sleep 4"
        ffkill = "pkill -u lab -f [f]irefox || true"
        for i in (1, 2):
            nm = f"ruler_{i}"
            argv = ["python3", "/home/lab/h2708/gtk4_ruler.py", "--rows", "80", "--size", "1920,1080", "--log", f"/home/lab/r2708/{label}_{nm}_ruler.jsonl"]
            run_case(nm, bg(argv, f"/home/lab/r2708/{label}_{nm}_ruler.log"), "pkill -u lab -f '[g]tk4_ruler.py' || true", ruler_rect,
                     lambda cap: [str(A / "score_ruler.py"), str(cap), "--scale", "1.0", "--rows", "80", "--summary"], full(80))
        for i in (1, 2):
            # The caret is put in the text a little below the middle, so it rides up through the scrolled region.
            run_case(f"text_editor_caret_{i}", "gsettings set org.gnome.TextEditor wrap-text false; gsettings set org.gnome.TextEditor restore-session false; " + bg(["gnome-text-editor", "--standalone", "/home/lab/d2708/notes.txt"], f"/home/lab/r2708/{label}_te{i}.log"),
                     "pkill -u lab -x gnome-text-editor || true; for n in $(seq 20); do pgrep -u lab -x gnome-text-editor >/dev/null || break; sleep 0.5; done", app_rect, rows_score, rowsjudge, prep=lambda: click(520, 700))
        run_case("papers", bg(["papers", "/home/lab/d2708/pages.pdf"], f"/home/lab/r2708/{label}_papers.log"),
                 "pkill -u lab -x papers || true", app_rect, lambda cap: [str(A / "score_rows.py"), str(cap), "--seed", str(SEED), "--page-rows", "36"], rowsjudge)
        run_case("firefox_rows", ff("firefox_rows", "rows.html"), ffkill, kiosk_rect, rows_score, rowsjudge, maximize=False, timeout=150, extra="--stop-after 120")
        for i in (1, 2):
            run_case(f"firefox_input_{i}", ff(f"firefox_input_{i}", "form.html"), ffkill, kiosk_rect, rows_score, rowsjudge, maximize=False, timeout=150, extra="--stop-after 120")
        if term:
            launch = {"ptyxis": ["ptyxis", "--new-window", "--", "less", "-S", "/home/lab/d2708/notes.txt"],
                      "kgx": ["kgx", "--", "less", "-S", "/home/lab/d2708/notes.txt"],
                      "gnome-terminal": ["gnome-terminal", "--", "less", "-S", "/home/lab/d2708/notes.txt"]}[term]
            for i in (1, 2):
                run_case(f"terminal_less_{i}", bg(launch, f"/home/lab/r2708/{label}_term{i}.log") + "; sleep 2", f"pkill -u lab -x {term} || true; pkill -u lab -x less || true; for n in $(seq 20); do pgrep -u lab -x {term} >/dev/null || break; sleep 0.5; done",
                         lambda png: ("0,95,1900,965", None), rows_score, rowsjudge, timeout=120)
        else:
            results.append({"case": "terminal", "blocked": "no terminal in the golden"})
        if label == "head":
            for i in range(1, REPS + 1):
                nm = f"repeat_{i}"
                run_case(nm, ff(nm, "repeat.html"), ffkill, kiosk_rect,
                         lambda cap: [str(A / "score_rows.py"), str(cap), "--seed", str(SEED), "--mode", "repeat"], rowsjudge, maximize=False,
                         timeout=150, extra="--stop-after 120")
        (EV / "results.json").write_text(json.dumps(results, indent=2))
        allres[label] = results
        log("BUILD DONE", label, sum(1 for r in results if r.get("pass")), "/", len(results))
    log("RESTORE", gssh("pgrep -u lab -a putgd || true", check=False))
    (EVROOT / "results.json").write_text(json.dumps(allres, indent=2))
    log("DONE")

if __name__ == "__main__":
    main()
