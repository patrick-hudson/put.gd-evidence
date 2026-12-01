#!/usr/bin/env python3
"""r2: cover link fields, pad a caption strip: raw/ -> prepped/, write the annotation spec for put.gd's editor."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
BASE = Path(sys.argv[1]); RAW = BASE / 'raw'; OUT = BASE / 'prepped'; OUT.mkdir(exist_ok=True)
CAP = 'put.gd 26.1201.7566-dev+g693549839c7a (PR #2187 head c9ef58278, CI merge into nightly 84ec3512) - m74 Linux Mint 22.3, Cinnamon X11'
RED = '#D7263D'
def box(r): return {'kind': 'rectangle', 'rect': r, 'color': RED, 'width': 4}
def txt(at, t, size=22): return {'kind': 'text', 'at': at, 'text': t, 'color': RED, 'fontPixels': size}
def arr(a, b): return {'kind': 'arrow', 'from': a, 'to': b, 'color': RED, 'width': 4}
S = {
 'm74-batch-row-menu': ([[876, 556, 232, 36]], [box([508, 385, 214, 30]), txt([330, 392], 'Batch row:', 20), arr([440, 400], [504, 400])]),
 'm74-single-row-menu': ([[876, 512, 232, 36]], [box([508, 309, 214, 30]), txt([250, 576], 'Single file row still reads: Copy as Markdown', 18)]),
 'm74-settings-link-format-help': ([], [box([338, 450, 30, 28]), box([258, 484, 738, 42]), txt([1016, 492], 'New wording', 20), arr([1012, 506], [1000, 506])]),
}
spec = {}
for name, (covers, shapes) in S.items():
    im = Image.open(RAW / (name + '.png')).convert('RGB')
    d = ImageDraw.Draw(im)
    for x, y, w, h in covers:
        d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    strip = Image.new('RGB', (max(im.width, 1240), im.height + 44), (244, 244, 244))
    strip.paste(im, (0, 0))
    strip.save(OUT / (name + '.png'))
    spec[name + '.png'] = shapes + [{'kind': 'text', 'at': [14, im.height + 12], 'text': CAP, 'color': '#222222', 'fontPixels': 18}]
(BASE / 'annot-spec.json').write_text(json.dumps(spec, indent=1))
print(len(spec), 'pictures prepped')
