"""Annotate #2182 drag-out evidence frames: red boxes with a label above or below.
Usage: python3 annotate.py SPEC.json SRC_DIR OUT_DIR
SPEC: {"out.png": {"src": "in.png", "crop": [x0,y0,x1,y1] or null, "marks": [{"box": [x0,y0,x1,y1], "text": "...", "below": false}]}}
Box coordinates are in the source frame."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RED = (215, 38, 61)
FONT = ImageFont.truetype('/usr/share/fonts/google-noto/NotoSans-Bold.ttf', 22)
spec, src, out = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
for name, item in spec.items():
    image = Image.open(src / item['src']).convert('RGB')
    draw = ImageDraw.Draw(image)
    for mark in item['marks']:
        x0, y0, x1, y1 = mark['box']
        draw.rectangle((x0, y0, x1, y1), outline=RED, width=4)
        left, top, right, bottom = draw.textbbox((0, 0), mark['text'], font=FONT)
        w, h = right - left, bottom - top
        tx = max(4, min(x0, image.width - w - 12))
        ty = y1 + 8 if mark.get('below') else y0 - h - 18
        ty = max(4, min(ty, image.height - h - 12))
        draw.rectangle((tx - 6, ty - 4, tx + w + 6, ty + h + 10), fill=(255, 255, 255), outline=RED, width=2)
        draw.text((tx, ty), mark['text'], fill=RED, font=FONT)
    if item.get('crop'):
        image = image.crop(tuple(item['crop']))
    image.save(out / name, optimize=True)
    print(name, image.size)
