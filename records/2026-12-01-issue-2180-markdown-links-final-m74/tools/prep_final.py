#!/usr/bin/env python3
"""Cover link fields, crop, pad a caption strip: raw/ -> prepped/, and write the annotation spec for put.gd's editor."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
BASE = Path(sys.argv[1]); RAW = BASE / 'raw'; OUT = BASE / 'prepped'; OUT.mkdir(exist_ok=True)
CAP = 'put.gd 26.1201.7545-dev+g2b953893b2d6 (PR #2187 head 7e47ddb6e, CI merge into nightly 6e5673db) - m74 Linux Mint 22.3, Cinnamon X11'
RED = '#D7263D'
def box(r): return {'kind': 'rectangle', 'rect': r, 'color': RED, 'width': 4}
def txt(at, t, size=22): return {'kind': 'text', 'at': at, 'text': t, 'color': RED, 'fontPixels': size}
def arr(a, b): return {'kind': 'arrow', 'from': a, 'to': b, 'color': RED, 'width': 4}
# name: (covers, crop (l,t,r,b) or None, scale, caption, shapes)
S = {
 'm74-settings-link-format-open': ([], None, 1, CAP, [box([524, 444, 472, 138]), txt([1020, 452], 'New: Link format'), arr([1016, 464], [996, 464]), txt([1020, 498], 'Plain link is the default', 18)]),
 'm74-settings-link-format-help': ([], None, 1, CAP, [box([338, 450, 30, 28]), box([256, 482, 740, 44]), txt([1010, 494], 'New: help text', 20), arr([1006, 504], [1000, 504])]),
 'm74-history-row-menu': ([[930, 514, 180, 36]], None, 1, CAP, [box([716, 544, 214, 30]), txt([380, 552], 'Copy as Markdown (no icon)'), arr([682, 568], [712, 562])]),
 'm74-details-more-menu': ([[876, 556, 232, 36]], None, 1, CAP, [box([1008, 676, 154, 30]), txt([520, 690], 'New: Copy as Markdown (this file)', 20), arr([880, 702], [1004, 694])]),
 'm74-selection-more-menu-2w': ([], (0, 0, 1360, 900), 1, CAP, [box([1148, 270, 190, 28]), txt([1000, 540], 'New: Copy 2 links as Markdown', 20), arr([1322, 536], [1322, 302])]),
 'm74-selection-more-menu-3w': ([], (0, 0, 1360, 900), 1, CAP, [box([1148, 270, 190, 28]), txt([1000, 540], 'New: Copy 3 links as Markdown', 20), arr([1322, 536], [1322, 302])]),
 'm74-notification-markdown': ([], None, 2, CAP, [box([74, 74, 445, 48])]),
 'm74-pasted-markdown': ([], None, 1, CAP, [box([6, 100, 902, 26]), txt([32, 170], 'Pasted after Copy as Markdown', 20)]),
}
spec = {}
for name, (covers, crop, scale, caption, shapes) in S.items():
    im = Image.open(RAW / (name + '.png')).convert('RGB')
    if crop:
        im = im.crop(crop)
    d = ImageDraw.Draw(im)
    for x, y, w, h in covers:
        d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
    if name == 'm74-pasted-markdown':
        shifted = Image.new('RGB', (im.width + 12, im.height), (255, 255, 255)); shifted.paste(im, (12, 0)); im = shifted
    wide = max(im.width, 1240)  # room for the caption strip
    extra = 40 if name == 'm74-notification-markdown' else 0
    strip = Image.new('RGB', (wide, im.height + 44 + extra), (244, 244, 244))
    strip.paste(im, (0, 0))
    strip.save(OUT / (name + '.png'))
    if extra:
        shapes = shapes + [txt([80, im.height + 8], 'The banner says: Link copied as Markdown.', 22)]
    spec[name + '.png'] = shapes + [{'kind': 'text', 'at': [14, im.height + 12 + extra], 'text': caption, 'color': '#222222', 'fontPixels': 18}]
(BASE / 'annot-spec.json').write_text(json.dumps(spec, indent=1))
print(len(spec), 'pictures prepped')
