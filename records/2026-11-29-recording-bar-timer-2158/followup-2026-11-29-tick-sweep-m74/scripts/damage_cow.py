#!/usr/bin/env python3
"""X Damage on the compositor's overlay window (what Muffin presents) for SECONDS: events per second and pixels per event,
and how much of the damage touches the bar's rectangle (bar rect from argv, x,y,w,h)."""
import json, sys, time
from Xlib import X, display
from Xlib.ext import damage, composite
out, seconds = sys.argv[1], float(sys.argv[2])
bx, by, bw, bh = [int(v) for v in sys.argv[3].split(',')]
d = display.Display()
d.damage_query_version(); d.composite_query_version()
root = d.screen().root
cow = root.composite_get_overlay_window().overlay_window
g = cow.get_geometry()
dm = cow.damage_create(damage.DamageReportRawRectangles)
d.sync()
ev = []; t0 = time.monotonic()
while time.monotonic() - t0 < seconds:
    while d.pending_events():
        e = d.next_event()
        if e.type == d.extension_event.DamageNotify:
            a = e.area
            inter = max(0, min(a.x + a.width, bx + bw) - max(a.x, bx)) * max(0, min(a.y + a.height, by + bh) - max(a.y, by))
            ev.append((a.width * a.height, inter, a.width, a.height, a.x, a.y))
    time.sleep(0.001)
full = g.width * g.height
rects = {}
for a in ev: rects[(a[2], a[3], a[4], a[5])] = rects.get((a[2], a[3], a[4], a[5]), 0) + 1
top = sorted(rects.items(), key=lambda kv: -kv[1])[:6]
json.dump({'overlayGeometry': [g.x, g.y, g.width, g.height], 'seconds': seconds, 'events': len(ev), 'perSecond': round(len(ev) / seconds, 1),
           'meanPixelsPerEvent': round(sum(a[0] for a in ev) / len(ev), 1) if ev else 0, 'fractionOfScreenPerEvent': round(sum(a[0] for a in ev) / len(ev) / full, 4) if ev else 0,
           'eventsTouchingBarRect': sum(1 for a in ev if a[1] > 0), 'mostCommonRects': [{'wxh@xy': list(k), 'count': v} for k, v in top], 'barRect': [bx, by, bw, bh]}, open(out, 'w'), indent=1)
