#!/usr/bin/env python3
"""One put.gd scrolling capture in a lab guest, driven through putgd-cli, with a private configuration.
REBUILT for the #2708 gate on 2026-12-18 (the original lived only on f44); same arguments and summary keys.

Starts the installed resident with XDG config/data/cache/state under --runtime-root (no destination:
nothing uploads; the PNG is kept in the run's archive), runs scroll.prepare/start on --rect with the
given driver, stops at the end of the page, at --stop-after seconds (scroll.stop = Done) or --timeout,
then writes --out-dir/summary.json and --out-dir/capture.png."""
import argparse, json, os, shutil, subprocess, sys, time
from pathlib import Path

SESSION = ("WAYLAND_DISPLAY", "XDG_RUNTIME_DIR", "DBUS_SESSION_BUS_ADDRESS", "XDG_CURRENT_DESKTOP",
           "XDG_SESSION_TYPE", "XDG_SESSION_DESKTOP", "DESKTOP_SESSION", "DISPLAY", "LANG", "HOME", "PATH", "USER")

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--putgd-bin", default="/usr/bin/putgd"); a.add_argument("--cli-bin", default="/usr/bin/putgd-cli")
    a.add_argument("--runtime-root", required=True); a.add_argument("--out-dir", required=True)
    a.add_argument("--rect", required=True, help="x,y,w,h logical desktop pixels")
    a.add_argument("--driver", choices=("putgd", "user"), default="putgd")
    a.add_argument("--max-height", type=int, default=25000)
    a.add_argument("--timeout", type=float, default=90); a.add_argument("--stop-after", type=float, default=0)
    o = a.parse_args()
    root, out = Path(o.runtime_root), Path(o.out_dir)
    if root.exists() or out.exists(): raise SystemExit(f"{root} or {out} exists: every run gets new directories")
    out.mkdir(parents=True); root.mkdir(parents=True)
    env = {k: os.environ[k] for k in SESSION if k in os.environ}
    env.update(XDG_CONFIG_HOME=str(root / "config"), XDG_DATA_HOME=str(root / "data"), XDG_CACHE_HOME=str(root / "cache"),
               XDG_STATE_HOME=str(root / "state"), PUTGD_VERSION_COUNT="0",
               QT_QPA_PLATFORM="wayland" if env.get("XDG_SESSION_TYPE") == "wayland" else "xcb")
    summary = {"args": vars(o), "events": []}
    def save(): (out / "summary.json").write_text(json.dumps(summary, indent=2))
    def cli(method, params=None, timeout=60):
        r = subprocess.run([o.cli_bin, method, json.dumps(params or {})], env=env, capture_output=True, text=True, timeout=timeout)
        try: return json.loads(r.stdout)
        except ValueError: return {"ok": False, "error": {"code": "no_json", "message": (r.stderr or r.stdout)[-300:]}}
    def ok(method, params=None, timeout=60):
        rep = cli(method, params, timeout)
        if not rep.get("ok"): raise RuntimeError(f"{method}: {rep.get('error')}")
        return rep.get("result") or {}
    # Only this run's resident may own the session socket: quit any other one first.
    other = subprocess.run([o.cli_bin, "ui.quit", "{}"], capture_output=True, text=True, timeout=20, env={**env, "XDG_CONFIG_HOME": os.path.expanduser("~/.config")})
    summary["quitOther"] = other.stdout[-200:]
    for _ in range(40):
        if subprocess.run(["pgrep", "-u", str(os.getuid()), "-x", "putgd"], capture_output=True).returncode: break
        time.sleep(0.5)
    else:
        subprocess.run(["pkill", "-u", str(os.getuid()), "-x", "putgd"]); time.sleep(2)
    res = subprocess.Popen([o.putgd_bin, "--background"], env=env, stdin=subprocess.DEVNULL,
                           stdout=open(out / "resident.log", "w"), stderr=subprocess.STDOUT, start_new_session=True)
    try:
        t0 = time.monotonic()
        while True:
            rep = cli("recording.capabilities", timeout=40)
            if rep.get("ok"): break
            if time.monotonic() - t0 > 60: raise RuntimeError(f"resident did not answer: {rep.get('error')}")
            time.sleep(0.5)
        st = ok("settings.get")
        ok("settings.patch", {"patch": {"archive": {"keepUploads": True, "root": str(root / "archive")},
                                        "preferences": {"notifications": False}},
                              "expectedRevision": (st.get("metadata") or {}).get("observedRevision")})
        # A fresh configuration opens Settings for setup over the page. Close that window
        # (the UI process) once notifications are off; the resident keeps running.
        subprocess.run(["pkill", "-u", str(os.getuid()), "-x", "putgd-ui"]); time.sleep(3)
        summary["uiClosed"] = subprocess.run(["pgrep", "-u", str(os.getuid()), "-x", "putgd-ui"], capture_output=True).returncode != 0
        bi = Path("/usr/share/putgd/build-info.json")
        summary["version_json"] = json.loads(bi.read_text()) if bi.exists() else {}
        # Never run the putgd launcher here: with a resident up it opens put.gd's window over the page.
        summary["scroll_capabilities"] = ok("scroll.capabilities")
        x, y, w, h = (int(v) for v in o.rect.split(","))
        prep = ok("scroll.prepare", {"rect": [x, y, w, h], "maxHeight": o.max_height, "driver": o.driver})
        sid = prep["id"]; summary["prepare"] = prep; save()
        summary["start"] = ok("scroll.start", {"id": sid}, timeout=60)
        t0 = time.monotonic(); last = None
        while True:
            view = ok("scroll.inspect", {"id": sid}, timeout=40)
            key = (view.get("state"), view.get("activity"), view.get("paused"), view.get("pausedBy"))
            if key != last: summary["events"].append({"t": round(time.monotonic() - t0, 2), **dict(zip(("state", "activity", "paused", "pausedBy"), key))}); last = key
            if view.get("state") in ("done", "failed", "cancelled"): summary["final_inspect"] = view; break
            el = time.monotonic() - t0
            if (o.stop_after and el >= o.stop_after) or el >= o.timeout:
                summary["stop_reply"] = {"result": ok("scroll.stop", {"id": sid}, timeout=60)}
                summary["final_inspect"] = ok("scroll.inspect", {"id": sid}, timeout=40); break
            time.sleep(0.5)
        save()
        pngs = sorted((root / "archive").rglob("*.png"), key=lambda p: p.stat().st_mtime) if (root / "archive").exists() else []
        for _ in range(20):
            if pngs: break
            time.sleep(0.5)
            pngs = sorted((root / "archive").rglob("*.png"), key=lambda p: p.stat().st_mtime) if (root / "archive").exists() else []
        if pngs: shutil.copy(pngs[-1], out / "capture.png"); summary["archivePng"] = str(pngs[-1])
    except Exception as e:
        summary["error"] = str(e)[:600]
    finally:
        save()
        cli("ui.quit", timeout=15)
        try: res.wait(20)
        except subprocess.TimeoutExpired: res.terminate()
        save()
    if summary.get("error"): print(summary["error"], file=sys.stderr); sys.exit(1)
    print(json.dumps({k: (summary.get("final_inspect") or {}).get(k) for k in ("state", "endReason", "reachedEnd", "endedLost", "height", "placed", "skipped")}))

if __name__ == "__main__":
    main()
