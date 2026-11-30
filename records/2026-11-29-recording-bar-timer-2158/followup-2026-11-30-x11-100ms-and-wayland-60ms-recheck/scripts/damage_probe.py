#!/usr/bin/env python3
"""X Damage on the recording bar's own window: how often, and how big, are the updates the bar sends (client side), for SECONDS."""
import json, re, sys, time
from Xlib import X, display
from Xlib.ext import damage
out, seconds = sys.argv[1], float(sys.argv[2])
d = display.Display()
if not d.has_extension('DAMAGE'): sys.exit('no DAMAGE')
d.damage_query_version()
root = d.screen().root
cands = []
def walk(w):
    try: kids = w.query_tree().children
    except Exception: return
    for c in kids:
        try:
            name = c.get_wm_name() or ''
            net = c.get_full_property(d.intern_atom('_NET_WM_NAME'), 0)
            if net: name = net.value.decode(errors='replace')
            cls = ' '.join(c.get_wm_class() or ())
            g = c.get_geometry(); attrs = c.get_attributes()
            if re.search(r'put\.gd|putgd', name + ' ' + cls, re.I): cands.append((name, cls, g.width, g.height, attrs.map_state))
            if re.search(r'put\.gd|putgd', name + ' ' + cls, re.I) and attrs.map_state == X.IsViewable and 150 < g.width < 1600 and 20 < g.height < 200: found.append((c, name))
        except Exception: pass
        walk(c)
found = []
walk(root)
res = found[0] if found else None
if not res:
    json.dump({'error': 'bar window not found', 'candidates': cands}, open(out, 'w')); sys.exit(0)
win, name = res
g = win.get_geometry()
dm = win.damage_create(damage.DamageReportRawRectangles)
d.sync()
events = []; t0 = time.monotonic()
while time.monotonic() - t0 < seconds:
    while d.pending_events():
        e = d.next_event()
        if e.type == d.extension_event.DamageNotify:
            events.append((time.monotonic() - t0, e.area.width * e.area.height, e.area.width, e.area.height, e.area.x, e.area.y))
    time.sleep(0.001)
areas = sorted({(a[2], a[3], a[4], a[5]) for a in events})[:8]
json.dump({'window': name, 'geometry': [g.x, g.y, g.width, g.height], 'seconds': seconds, 'damageEvents': len(events), 'perSecond': round(len(events) / seconds, 1),
           'meanPixelsPerEvent': round(sum(a[1] for a in events) / len(events), 1) if events else 0, 'distinctRects': areas, 'windowPixels': g.width * g.height, 'candidates': cands}, open(out, 'w'), indent=1)
