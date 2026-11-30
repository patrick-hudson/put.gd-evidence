#!/usr/bin/env python3
"""Full-screen GTK3 moving-bars fixture (or --still: same bars frozen). Stays up until stdin closes or SIGTERM."""
import json, signal, sys, threading, time
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, GLib
still = '--still' in sys.argv
COLORS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1), (0.2, 0.2, 0.2)]
st = dict(off=0.0)
win = Gtk.Window(title='deps1130-motion')
area = Gtk.DrawingArea()
def draw(w, cr):
    a = w.get_allocation()
    bw = 120
    for i in range(-1, a.width // bw + 3):
        c = COLORS[(i + int(st['off'] // bw)) % len(COLORS)]
        cr.set_source_rgb(*c)
        cr.rectangle(i * bw - (st['off'] % bw), 0, bw, a.height)
        cr.fill()
    return False
area.connect('draw', draw)
win.add(area)
win.fullscreen()
win.connect('destroy', Gtk.main_quit)
win.show_all()
def tick():
    if not still:
        st['off'] += 7
        area.queue_draw()
    return True
GLib.timeout_add(16, tick)
signal.signal(signal.SIGTERM, lambda *a: GLib.idle_add(Gtk.main_quit))
threading.Thread(target=lambda: (sys.stdin.read(), GLib.idle_add(Gtk.main_quit)), daemon=True).start()
GLib.timeout_add(1200, lambda: (print(json.dumps(dict(ready=True)), flush=True), False)[1])
Gtk.main()
