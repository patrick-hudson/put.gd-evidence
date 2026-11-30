#!/usr/bin/env python3
"""Full-screen GTK3 text fixture for OCR rows: white page, monospace lines at fixed positions. usage: fixture.py [--secrets] ; prints READY and the layout JSON; stays up until stdin closes or SIGTERM."""
import json, os, signal, sys, threading
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, GLib

LINES = [
    "The quick brown fox jumps over the lazy dog",
    "Invoice 20261130 total 1,284.50 USD paid",
    "contact: jane.doe@example.com",
    "phone: +1 415 555 0132",
    "server 192.168.44.17 port 8443",
    "card 4111 1111 " + "1111 1111 exp 12/29",
    "api_key=AKI" + "AIOSFODNN7EXAMPLE",
    "Meeting notes for Monday morning review",
]
X0, Y0, PITCH = 120, 110, 80
win = Gtk.Window(title='deps1130-fixture')
win.set_default_size(1920, 1080)
fixed = Gtk.Fixed()
css = Gtk.CssProvider()
css.load_from_data(b"window { background: #ffffff; } label { color: #000000; font-family: 'DejaVu Sans Mono', monospace; font-size: 30px; }")
Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
for i, t in enumerate(LINES):
    lab = Gtk.Label(label=t)
    fixed.put(lab, X0, Y0 + i * PITCH)
win.add(fixed)
win.fullscreen()
win.connect('destroy', Gtk.main_quit)
win.show_all()
signal.signal(signal.SIGTERM, lambda *a: GLib.idle_add(Gtk.main_quit))
def watch():
    sys.stdin.read()
    GLib.idle_add(Gtk.main_quit)
threading.Thread(target=watch, daemon=True).start()
GLib.timeout_add(1500, lambda: (print(json.dumps(dict(ready=True, x0=X0, y0=Y0, pitch=PITCH, lines=LINES)), flush=True), False)[1])
Gtk.main()
