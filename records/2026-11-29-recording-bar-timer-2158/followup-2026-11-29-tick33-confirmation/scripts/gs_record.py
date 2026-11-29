#!/usr/bin/env python3
"""Records the whole screen with GNOME Shell's own screencast service for SECONDS (or until STOPFILE exists).
The service ties a recording to the caller's D-Bus connection, so this process holds it open."""
import os, sys, time
import gi
from gi.repository import Gio, GLib
template, seconds, stopfile = sys.argv[1], float(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else ''
fps = int(os.environ.get('GS_FPS', '60'))
bus = Gio.bus_get_sync(Gio.BusType.SESSION, None)
opts = {'framerate': GLib.Variant('u', fps), 'draw-cursor': GLib.Variant('b', True)}
if os.environ.get('GS_PIPELINE'):
    opts['pipeline'] = GLib.Variant('s', os.environ['GS_PIPELINE'])
area = os.environ.get('GS_AREA')
if area:
    x, y, w, h = [int(v) for v in area.split(',')]
    ok, used = bus.call_sync('org.gnome.Shell.Screencast', '/org/gnome/Shell/Screencast', 'org.gnome.Shell.Screencast', 'ScreencastArea',
                             GLib.Variant('(iiiisa{sv})', (x, y, w, h, template, opts)), GLib.VariantType('(bs)'), Gio.DBusCallFlags.NONE, 20000, None)
else:
    ok, used = bus.call_sync('org.gnome.Shell.Screencast', '/org/gnome/Shell/Screencast', 'org.gnome.Shell.Screencast', 'Screencast',
                             GLib.Variant('(sa{sv})', (template, opts)), GLib.VariantType('(bs)'), Gio.DBusCallFlags.NONE, 20000, None)
print('started', ok, used, flush=True)
t0 = time.monotonic()
while time.monotonic() - t0 < seconds and not (stopfile and os.path.exists(stopfile)):
    time.sleep(0.05)
res = bus.call_sync('org.gnome.Shell.Screencast', '/org/gnome/Shell/Screencast', 'org.gnome.Shell.Screencast', 'StopScreencast', None,
                    GLib.VariantType('(b)'), Gio.DBusCallFlags.NONE, 20000, None)
print('stopped', res.unpack(), 'after', round(time.monotonic() - t0, 2), flush=True)
