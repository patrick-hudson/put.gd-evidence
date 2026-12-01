#!/usr/bin/env python3
"""Cover the History inspector's link field, crop to the app windows, pad a caption strip: raw/ -> prepped/, and write the annotation spec."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
EV = Path('ev/2026-12-01-issue-2180-markdown-links'); RAW = EV / 'raw'; OUT = Path('prepped'); OUT.mkdir(exist_ok=True)
PR = 'put.gd 26.1201.7513-dev+g49fbadb61109 (PR #2187 head 4bc9d1ca7 merged into nightly d9a09a070)'
NIGHTLY = 'put.gd 26.1130.7495-nightly (before: no Link format, no Copy as Markdown)'
RED = '#D7263D'
# name: (covers [x,y,w,h], crop or None, caption, shapes)
def box(r): return {'kind': 'rectangle', 'rect': r, 'color': RED, 'width': 4}
def txt(at, t, size=22): return {'kind': 'text', 'at': at, 'text': t, 'color': RED, 'fontPixels': size}
def arr(a, b): return {'kind': 'arrow', 'from': a, 'to': b, 'color': RED, 'width': 4}
S = {
 'f44-settings-link-format-open': ([], None, PR + ' - f44 Fedora 44, GNOME Wayland', [box([524, 398, 472, 142]), txt([1030, 420], 'New: Link format'), arr([1026, 432], [1000, 432])]),
 'f44-history-row-menu': ([[1076, 469, 232, 36]], None, PR + ' - f44 Fedora 44, GNOME Wayland', [box([678, 493, 208, 32]), txt([350, 500], 'New: Copy as Markdown'), arr([620, 510], [674, 510])]),
 'f44-pasted-markdown': ([], None, PR + ' - f44 gnome-text-editor', [box([8, 52, 684, 32]), txt([20, 110], 'Pasted after Copy as Markdown', 20)]),
 'k72-settings-link-format-open': ([], None, PR + ' - k72 Kubuntu 26.04, Plasma Wayland', [box([524, 398, 472, 142]), txt([1030, 420], 'New: Link format'), arr([1026, 432], [1000, 432])]),
 'k72-history-row-menu': ([[1076, 468, 234, 38]], None, PR + ' - k72 Kubuntu 26.04, Plasma Wayland', [box([816, 494, 214, 34]), txt([520, 505], 'New: Copy as Markdown'), arr([770, 520], [812, 520])]),
 'k72-pasted-markdown': ([], (10, 9, 900, 482), PR + ' - k72 Kate (presigned query string covered)', [box([76, 146, 752, 28]), txt([90, 250], 'Pasted after Copy as Markdown', 20)]),
 'm74-settings-link-format-open': ([], None, PR + ' - m74 Linux Mint 22.3, Cinnamon X11', [box([524, 444, 472, 138]), txt([1020, 452], 'New: Link format'), arr([1016, 464], [996, 464])]),
 'm74-history-row-menu': ([[930, 514, 180, 36]], None, PR + ' - m74 Linux Mint 22.3, Cinnamon X11', [box([714, 542, 216, 32]), txt([420, 552], 'New: Copy as Markdown'), arr([670, 560], [712, 560])]),
 'm74-pasted-markdown': ([], None, PR + ' - m74 xed (query string off screen)', [box([2, 100, 894, 26]), txt([20, 170], 'Pasted after Copy as Markdown', 20)]),
 'm74-before-settings-output': ([], None, NIGHTLY + ' - m74 Cinnamon X11', [box([248, 388, 760, 134]), txt([1018, 440], 'No Link'), txt([1018, 466], 'format row')]),
 'm74-before-history-row-menu': ([[930, 514, 180, 36]], None, NIGHTLY + ' - m74 Cinnamon X11', [box([696, 276, 236, 258]), txt([380, 400], 'No Copy as Markdown'), arr([640, 410], [692, 410])]),
}
spec = {}
for name, (covers, crop, caption, shapes) in S.items():
    im = Image.open(RAW / (name + '.png')).convert('RGB')
    if crop:
        im = im.crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3]))
    d = ImageDraw.Draw(im)
    for x, y, w, h in covers:
        d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    strip = Image.new('RGB', (im.width, im.height + 44), (244, 244, 244))
    strip.paste(im, (0, 0))
    strip.save(OUT / (name + '.png'))
    spec[name + '.png'] = shapes + [{'kind': 'text', 'at': [14, im.height + 12], 'text': caption, 'color': '#222222', 'fontPixels': 18}]
Path('annot-spec.json').write_text(json.dumps(spec, indent=1))
print(len(spec), 'pictures prepped')
