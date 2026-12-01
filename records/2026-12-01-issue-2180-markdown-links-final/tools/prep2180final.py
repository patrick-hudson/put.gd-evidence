#!/usr/bin/env python3
"""Cover secrets, crop to put.gd's windows, pad a caption strip: raw frames -> prepped/, and write the annotation spec for put.gd's editor."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
RAW = Path('pull'); OUT = Path('prepped'); OUT.mkdir(exist_ok=True)
CAP = 'put.gd 26.1201.7545-dev+g2b953893b2d6 (PR #2187 head 7e47ddb6e merged into nightly 6e5673db) - k72 Kubuntu 26.04, Plasma Wayland'
RED = '#D7263D'
def box(r): return {'kind': 'rectangle', 'rect': r, 'color': RED, 'width': 4}
def txt(at, t, size=22): return {'kind': 'text', 'at': at, 'text': t, 'color': RED, 'fontPixels': size}
def arr(a, b): return {'kind': 'arrow', 'from': a, 'to': b, 'color': RED, 'width': 4}
WIN = (230, 65, 1690, 960)
# name: (source, covers in full-frame coords [x,y,w,h], crop (x0,y0,x1,y1) in full-frame coords, caption suffix, shapes in FULL-frame coords)
S = {
 'k72-settings-link-format-open': ('dropdown', [], WIN, '',
     lambda: [box([500, 470, 740, 44]), box([768, 514, 468, 98]), txt([1250, 474], 'New: Link format', 22), txt([1250, 516], 'Plain link is the default', 20), arr([1244, 528], [1100, 528])]),
 'k72-settings-link-format-help': ('helptip', [], WIN, '',
     lambda: [box([580, 478, 26, 28]), box([600, 524, 312, 92]), txt([960, 540], 'New: help text', 22), arr([952, 552], [916, 552])]),
 'k72-history-row-menu': ('rowmenu1', [[1314, 538, 238, 42]], WIN, '',
     lambda: [box([904, 640, 224, 30]), txt([520, 700], 'Copy as Markdown (no icon)', 22), arr([760, 690], [900, 664])]),
 'k72-history-details-more-menu': ('dmenu', [[1314, 584, 238, 40]], WIN, '',
     lambda: [box([1452, 706, 152, 30]), txt([640, 760], 'Details pane ... menu: Copy as Markdown', 22), arr([1110, 752], [1446, 726])]),
 'k72-history-selection-menu': ('selmenu', [], (230, 65, 1800, 960), '',
     lambda: [box([1590, 298, 198, 30]), txt([760, 700], 'Two rows selected:', 22), txt([760, 730], 'Copy 2 links as Markdown', 22), arr([1060, 700], [1580, 318])]),
 'k72-notification-copied-as-markdown': ('notify-06', [], (1000, 660, 1920, 1080), '',
     lambda: [box([1548, 892, 336, 102]), txt([1210, 700], 'Notification after an upload', 22), txt([1210, 730], 'with Link format = Markdown', 22), arr([1500, 750], [1620, 890])]),
}
# the pasted Kate picture: query strings covered
S['k72-pasted-markdown'] = ('pasted4', [[1124, 303, 698, 44], [1058, 317, 764, 30], [1128, 360, 694, 14], [1058, 374, 764, 28]], (975, 135, 1885, 625), '',
     lambda: [box([1048, 286, 780, 118]), txt([1060, 470], 'Pasted after Copy as Markdown (query strings covered)', 20)])
spec = {}
for name, (src, covers, crop, extra, shapes) in S.items():
    im = Image.open(RAW / (src + '.png')).convert('RGB')
    d = ImageDraw.Draw(im)
    for x, y, w, h in covers:
        d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    x0, y0, x1, y1 = crop
    im = im.crop(crop)
    narrow = im.width < 1100
    strip = Image.new('RGB', (im.width, im.height + (70 if narrow else 44)), (244, 244, 244))
    strip.paste(im, (0, 0))
    strip.save(OUT / (name + '.png'))
    def shift(shape):
        s = dict(shape)
        if 'rect' in s: r = s['rect']; s['rect'] = [r[0] - x0, r[1] - y0, r[2], r[3]]
        if 'at' in s: s['at'] = [s['at'][0] - x0, s['at'][1] - y0]
        if 'from' in s: s['from'] = [s['from'][0] - x0, s['from'][1] - y0]; s['to'] = [s['to'][0] - x0, s['to'][1] - y0]
        return s
    spec[name + '.png'] = [shift(s) for s in shapes()] + ([{'kind': 'text', 'at': [14, im.height + 8], 'text': CAP.split(' (')[0], 'color': '#222222', 'fontPixels': 18}, {'kind': 'text', 'at': [14, im.height + 38], 'text': '(' + CAP.split(' (', 1)[1], 'color': '#222222', 'fontPixels': 18}] if narrow else [{'kind': 'text', 'at': [14, im.height + 12], 'text': CAP, 'color': '#222222', 'fontPixels': 18}])
Path('annot-spec.json').write_text(json.dumps(spec, indent=1))
print(len(spec), 'pictures prepped')
