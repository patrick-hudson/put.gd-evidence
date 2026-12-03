#!/usr/bin/env python3
"""enters.py OUTDIR: per case, the wl_pointer.enter events put.gd's press catcher received.

Reads OUTDIR/rows.jsonl (each early case's app.log byte range) and OUTDIR/app.log (the packaged
resident's WAYLAND_DEBUG=1 trace). The catcher's surfaces are the wl_surface ids passed to
get_layer_surface(..., "putgd-region-catcher") in that range; each is bound to a wl_output and
configured with its output's size. Layout: Virtual-1 1280x800 at 0,0, Virtual-2 1024x768 at 1280,0.
Writes OUTDIR/enters.json and prints one line per case.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1])
LOG = (OUT / 'app.log').read_bytes()
OUTPUTS = {(1280, 800): ('Virtual-1', 0), (1024, 768): ('Virtual-2', 1280)}
LAYER = re.compile(r'get_layer_surface\(new id zwlr_layer_surface_v1#(\d+), wl_surface#(\d+), wl_output#(\d+), \d+, "putgd-region-catcher"\)')
CONF = re.compile(r'zwlr_layer_surface_v1#(\d+)\.configure\(\d+, (\d+), (\d+)\)')
ENTER = re.compile(r'^\[([\d:.]+)\] .*wl_pointer#\d+\.enter\(\d+, wl_surface#(\d+), (-?[\d.]+), (-?[\d.]+)\)')
BUTTON = re.compile(r'^\[([\d:.]+)\] .*wl_pointer#\d+\.button\(\d+, \d+, 272, 1\)')

results = []
for line in (OUT / 'rows.jsonl').read_text().splitlines():
    row = json.loads(line)
    if row.get('logFrom') is None:
        continue
    text = LOG[row['logFrom']:row['logTo']].decode('utf-8', 'replace')
    layer_of_surface, size_of_layer = {}, {}
    for m in LAYER.finditer(text):
        layer_of_surface[m.group(2)] = m.group(1)
    for m in CONF.finditer(text):
        size_of_layer.setdefault(m.group(1), (int(m.group(2)), int(m.group(3))))
    rect = row.get('expectRect') or [300, 300, 600, 500]
    gx, gy = rect[0], rect[1]  # the pointer rests here when the key is pressed
    enters, first_press = [], None
    for raw in text.splitlines():
        b = BUTTON.match(raw)
        if b and first_press is None:
            first_press = b.group(1)
        m = ENTER.match(raw)
        if not m or m.group(2) not in layer_of_surface:
            continue
        if first_press is not None:
            break  # only the enters that came as the catcher's surfaces mapped, before any press
        size = size_of_layer.get(layer_of_surface[m.group(2)])
        name, ox = OUTPUTS.get(size, ('?', 0))
        x, y = float(m.group(3)), float(m.group(4))
        inside = 0 <= x < size[0] and 0 <= y < size[1] if size else None
        enters.append({'time': m.group(1), 'output': name, 'local': [x, y], 'insideSurface': inside,
                       'trueLocal': [gx - ox, gy], 'pointerOnThisOutput': ox <= gx < ox + (size[0] if size else 0)})
    case = {'case': row['case'], 'pointer': [gx, gy], 'pointerMonitor': 2 if gx >= 1280 else 1,
            'kind': row.get('kind'), 'driver': row.get('driver'), 'state': row.get('state'),
            'earlyDragCarried': row.get('secondDrag') is False, 'selectorOpenedForSecondDrag': row.get('secondDrag') is True,
            'size': row.get('size'), 'meanDiffVsFrame': row.get('meanDiffVsFrame'), 'enters': enters,
            # Off by more than a pixel from global minus the output's offset (the QEMU tablet rounds to 0.05 px).
            'wrongEnters': sum(1 for e in enters if max(abs(e['local'][0] - e['trueLocal'][0]), abs(e['local'][1] - e['trueLocal'][1])) > 1),
            'enterCount': len(enters),
            'lastEnter': enters[-1]['output'] if enters else None}
    results.append(case)
    print('%-34s mon%d carried=%-5s wrong=%d/%d %s' % (case['case'], case['pointerMonitor'], case['earlyDragCarried'],
          case['wrongEnters'], case['enterCount'], ' | '.join('%s %g,%g (due %g,%g)' % (e['output'], *e['local'], *e['trueLocal']) for e in enters)))
(OUT / 'enters.json').write_text(json.dumps(results, indent=1) + '\n')
