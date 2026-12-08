import sys, collections
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; px = im.load()
bad = collections.OrderedDict()
for x in range(0, 344):
    c = collections.Counter(px[x, y] for y in range(950, H - 950))
    n = (H - 1900) - c.most_common(1)[0][1]
    if n: bad.setdefault(x // 8, []).append(n)
print('undrawn cells:', {c: (len(v), max(v)) for c, v in bad.items()})
rows = [y for y in range(H) if sum(px[x, y] != (28, 28, 28) for x in range(46, 126)) > 6]
print('ink rows 46..125, first screen foot:', [y for y in rows if 860 <= y < 897], 'image foot:', [y for y in rows if y >= H - 40])
