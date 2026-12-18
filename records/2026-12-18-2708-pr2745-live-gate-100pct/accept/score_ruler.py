#!/usr/bin/env python3
"""Decode a put.gd scroll capture of the GTK 4 barcode ruler (harness gtk4_ruler.py).

Each ruler row r is 40 logical px tall and carries bits "10"+11-bit r+"01" in 8 px
cells at x = 8 + 8j, y = 40r + 6 .. 40r + 34. The capture's origin relative to the
ruler content is unknown (header bar, capture rectangle), so the scorer finds the
(x, y) origin that decodes the most rows in order, then reads every row band from
there. A row whose bits decode to another row number is WRONG (silent misplacement
or duplication); a row that cannot be read or lies past the image end is MISSING.
Honest truncation therefore shows wrong == 0 and missing > 0.
"""
import argparse, json
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

def main():
    p = argparse.ArgumentParser()
    p.add_argument("capture")
    p.add_argument("--scale", type=float, required=True, help="stream px per logical px")
    p.add_argument("--rows", type=int, required=True, help="ruler rows from 0")
    p.add_argument("--summary", action="store_true")
    a = p.parse_args()
    im = Image.open(a.capture).convert("L")
    W, H = im.size
    px = im.load()
    s = a.scale

    def read(ox, oy, row):
        y = int(round(oy + (40 * row + 20) * s))
        if y < 0 or y >= H:
            return None
        bits = ""
        for j in range(15):
            x = int(round(ox + (12 + 8 * j) * s))
            if x < 0 or x >= W:
                return None
            v = px[x, y]
            bits += "1" if v > 200 else "0" if v < 40 else "?"
        if "?" in bits or not (bits.startswith("10") and bits.endswith("01")):
            return None
        return int(bits[2:-2], 2)

    # Origin search: row 0's band centre anywhere in the top 300 logical px,
    # x origin within +-24 logical px.
    best = (-1, 0, 0)
    for ox in range(int(-24 * s), int(24 * s) + 1):
        hits = sum(read(ox, 0, r) == r for r in range(3)) if False else None
        oxok = False
        for oy in range(int(-40 * 12 * s), int(300 * s)):  # a strict selection may start rows into the page
            got = [read(ox, oy, r) for r in range(min(a.rows, 6))]
            score = sum(1 for r, g in enumerate(got) if g == r)
            if score > best[0]:
                best = (score, ox, oy)
                oxok = True
        if best[0] >= min(a.rows, 6) and oxok:
            break
    _, ox, oy = best
    wrong, missing, ok = [], [], 0
    for r in range(a.rows):
        g = read(ox, oy, r)
        if g is None:
            missing.append(r)
        elif g != r:
            wrong.append([r, g])
        else:
            ok += 1
    # Rows decoded beyond the expected range would also be wrong (none expected).
    rep = {"capture": a.capture, "size": [W, H], "origin": [ox, oy], "rows": a.rows, "ok": ok,
           "wrong": len(wrong), "wrongSample": wrong[:10], "missing": len(missing),
           "firstMissing": missing[0] if missing else None,
           "missingIsTail": bool(missing) and missing == list(range(missing[0], a.rows))}
    print(json.dumps(rep if not a.summary else {k: rep[k] for k in ("origin", "ok", "wrong", "wrongSample", "missing", "firstMissing", "missingIsTail")}))

if __name__ == "__main__":
    main()
