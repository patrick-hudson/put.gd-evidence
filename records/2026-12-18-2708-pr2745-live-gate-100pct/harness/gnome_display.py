#!/usr/bin/env python3
"""Set or query the GNOME (Mutter) display mode and scale over DisplayConfig D-Bus.
REBUILT for the #2708 gate on 2026-12-18 (the original lived only on f44).
gnome_display.py --size 1920x1080 --scale 1.0     # apply, temporary (method 1)
gnome_display.py --query                          # print JSON of the logical monitors"""
import argparse, json
import gi
gi.require_version("Gio", "2.0")
from gi.repository import Gio, GLib

BUS, PATH, IFACE = "org.gnome.Mutter.DisplayConfig", "/org/gnome/Mutter/DisplayConfig", "org.gnome.Mutter.DisplayConfig"

def proxy():
    return Gio.DBusProxy.new_for_bus_sync(Gio.BusType.SESSION, 0, None, BUS, PATH, IFACE, None)

def state(p):
    serial, monitors, logical, props = p.call_sync("GetCurrentState", None, 0, -1, None).unpack()
    return serial, monitors, logical, props

def query():
    serial, monitors, logical, props = state(proxy())
    out = []
    for x, y, scale, transform, primary, mons, _ in logical:
        out.append({"x": x, "y": y, "scale": scale, "primary": primary, "monitors": [m[0] for m in mons]})
    cur = {}
    for (conn, vendor, product, serialno), modes, _ in monitors:
        for mid, w, h, rate, pscale, scales, mprops in modes:
            if mprops.get("is-current"):
                cur[conn] = {"mode": mid, "w": w, "h": h, "rate": round(rate, 2)}
    print(json.dumps({"logical": out, "current": cur}))

def apply(size, scale):
    p = proxy()
    serial, monitors, logical, props = state(p)
    want_w, want_h = (int(v) for v in size.split("x"))
    (conn, *_), modes, _ = monitors[0]
    mode = next((m for m in modes if m[1] == want_w and m[2] == want_h), None)
    if mode is None:
        raise SystemExit(f"no {size} mode on {conn}: {[(m[1], m[2]) for m in modes]}")
    if not any(abs(s - scale) < 1e-3 for s in mode[5]):
        raise SystemExit(f"scale {scale} not supported by {mode[0]}: {list(mode[5])}")
    config = [(0, 0, scale, 0, True, [(conn, mode[0], {})])]
    p.call_sync("ApplyMonitorsConfig", GLib.Variant("(uua(iiduba(ssa{sv}))a{sv})", (serial, 1, config, {})), 0, -1, None)

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--size"); a.add_argument("--scale", type=float, default=1.0); a.add_argument("--query", action="store_true")
    o = a.parse_args()
    if o.query: query()
    else: apply(o.size, o.scale); print("applied")
