import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
SP = Path(sys.argv[1]); RAW = SP; OUT = SP / 'ann/prepped'; OUT.mkdir(exist_ok=True)
CAP = 'put.gd 26.1201.7566-dev+g693549839c7a (PR #2187 head c9ef58278 merged into nightly 84ec3512c) - f44 Fedora 44, GNOME Wayland'
RED = '#D7263D'
def box(r): return {'kind': 'rectangle', 'rect': r, 'color': RED, 'width': 4}
def txt(at, t, size=22): return {'kind': 'text', 'at': at, 'text': t, 'color': RED, 'fontPixels': size}
def arr(a, b): return {'kind': 'arrow', 'from': a, 'to': b, 'color': RED, 'width': 4}
WIN = (240, 116, 1680, 996)
S = {
 'f44-settings-link-format-open': ('dd', [], WIN,
   lambda: [box([766, 516, 468, 40]), box([766, 560, 468, 94]), txt([1262, 520], 'New: Link format', 22), txt([1262, 556], 'Plain link is the default', 20), arr([1256, 536], [1238, 536])]),
 'f44-settings-link-format-help': ('help', [], WIN,
   lambda: [box([578, 524, 28, 28]), box([592, 563, 320, 94]), txt([944, 590], 'New: help text', 22), arr([938, 602], [916, 602])]),
 'f44-history-row-menu': ('rowmenu', [[1316, 584, 232, 38]], WIN,
   lambda: [box([818, 689, 212, 32]), txt([490, 760], 'Copy as Markdown (no icon)', 22), arr([744, 756], [814, 716])]),
 'f44-history-batch-row-menu': ('bm', [[1316, 442, 222, 40]], WIN,
   lambda: [box([918, 614, 214, 32]), txt([490, 740], 'Batch row: Copy links as Markdown', 22), arr([850, 736], [914, 650])]),
 'f44-history-details-more-menu': ('dm', [[1316, 628, 232, 38]], WIN,
   lambda: [box([1446, 748, 160, 32]), txt([520, 800], 'Details pane ... menu: Copy as Markdown', 22), arr([900, 796], [1442, 770])]),
 'f44-history-selection-menu': ('sel2', [], WIN,
   lambda: [box([1362, 282, 180, 30]), txt([900, 700], 'Two rows selected:', 22), txt([900, 730], 'Copy 2 links as Markdown', 22), arr([1180, 690], [1362, 316])]),
 'f44-notification-copied-as-markdown': ('notify-06', [], (240, 0, 1680, 330),
   lambda: [box([702, 36, 516, 104]), txt([1240, 56], 'Notification after an upload', 22), txt([1240, 86], 'with Link format = Markdown', 22), arr([1234, 80], [1222, 80])]),
 'f44-pasted-markdown': ('paste', [], (710, 396, 1410, 916),
   lambda: [box([712, 452, 696, 52]), txt([724, 540], 'Pasted after Copy as Markdown', 20), txt([724, 568], '(query strings are off-screen)', 20)]),
}
spec = {}
for name, (src, covers, crop, shapes) in S.items():
    im = Image.open(RAW / (src + '.png')).convert('RGB')
    d = ImageDraw.Draw(im)
    for x, y, w, h in covers: d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    x0, y0, x1, y1 = crop
    im = im.crop(crop)
    narrow = im.width < 1100
    strip = Image.new('RGB', (im.width, im.height + (96 if narrow else 44)), (244, 244, 244))
    strip.paste(im, (0, 0)); strip.save(OUT / (name + '.png'))
    def shift(s):
        s = dict(s)
        if 'rect' in s: r = s['rect']; s['rect'] = [r[0] - x0, r[1] - y0, r[2], r[3]]
        if 'at' in s: s['at'] = [s['at'][0] - x0, s['at'][1] - y0]
        if 'from' in s: s['from'] = [s['from'][0] - x0, s['from'][1] - y0]; s['to'] = [s['to'][0] - x0, s['to'][1] - y0]
        return s
    lines = ['put.gd 26.1201.7566-dev+g693549839c7a', '(PR #2187 head c9ef58278 merged into nightly 84ec3512c)', 'f44 Fedora 44, GNOME Wayland']
    cap = ([{'kind': 'text', 'at': [14, im.height + 6 + 28 * i], 'text': l, 'color': '#222222', 'fontPixels': 17} for i, l in enumerate(lines)]
           if narrow else [{'kind': 'text', 'at': [14, im.height + 12], 'text': CAP, 'color': '#222222', 'fontPixels': 18}])
    spec[name + '.png'] = [shift(s) for s in shapes()] + cap
(SP / 'ann/annot-spec.json').write_text(json.dumps(spec, indent=1))
print(len(spec), 'prepped')
