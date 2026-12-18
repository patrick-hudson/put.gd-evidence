#!/usr/bin/env python3
"""Score a put.gd scroll capture of numbered rows by OCR (#2708 live gate).

Rows come from harness apps.py (seed): "NNNN    <16 hex>    Sample invoice MM", or, on the
repeating page, "ROW NNNN" followed by identical filler. A row counts only when its number
is read with its own hex key (repeating page: its number alone). Rows must sit in the
capture in order and evenly spaced: a duplicated, reversed or displaced row is WRONG
(silent corruption). Rows not read are MISSING (truncation or OCR misses), never wrong.
"""
import argparse, json, random, re, subprocess, tempfile, statistics
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

def expected(seed, n=360):
    rng = random.Random(seed)
    return [f"{rng.getrandbits(64):016x}" for _ in range(n)]

def ocr_lines(img, y0, scale):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "c.png"
        img.resize((img.width * scale, img.height * scale)).save(p)
        out = subprocess.run(["tesseract", str(p), "stdout", "--psm", "6", "tsv"], capture_output=True, text=True).stdout
    lines = {}
    for row in out.splitlines()[1:]:
        f = row.split("\t")
        if len(f) < 12 or f[0] != "5" or not f[11].strip(): continue
        key = (f[2], f[3], f[4])
        top, h = int(f[7]) / scale, int(f[9]) / scale
        lines.setdefault(key, []).append((int(f[6]), top + h / 2, f[11]))
    res = []
    for words in lines.values():
        words.sort()
        res.append((y0 + statistics.median(w[1] for w in words), " ".join(w[2] for w in words)))
    return res

def main():
    a = argparse.ArgumentParser()
    a.add_argument("capture"); a.add_argument("--seed", type=int, default=2708)
    a.add_argument("--mode", choices=("rows", "repeat"), default="rows")
    a.add_argument("--page-rows", type=int, default=0, help="rows per PDF page (spacing checked within a page)")
    a.add_argument("--upscale", type=int, default=2)
    o = a.parse_args()
    hexes = expected(o.seed)
    im = Image.open(o.capture).convert("L")
    reads = []
    for y0 in range(0, im.height, 1000):
        reads += ocr_lines(im.crop((0, y0, im.width, min(im.height, y0 + 1200))), y0, o.upscale)
    found = []
    for y, text in reads:
        t = text.replace("O", "0").replace("o", "0")
        if o.mode == "rows":
            m = re.search(r"\b(\d{4})\s+([0-9a-fA-F]{16})\b", t)
            if not m: continue
            n, hx = int(m.group(1)), m.group(2).lower()
            if n >= len(hexes): continue
            if hx != hexes[n]:
                if hx in hexes: found.append((y, hexes.index(hx), "foreign"))
                continue
        else:
            m = re.search(r"R\s*0?W\s*(\d{4})", t.upper())
            if not m: continue
            n = int(m.group(1))
        found.append((y, n, "ok"))
    found.sort()
    merged = []
    for y, n, k in found:
        if merged and merged[-1][1] == n and abs(merged[-1][0] - y) < 6: continue
        merged.append((y, n, k))
    ok = [(y, n) for y, n, k in merged if k == "ok"]
    wrong = [{"y": round(y), "row": n, "why": "hex of another row"} for y, n, k in merged if k == "foreign"]
    steps = [(ok[i + 1][0] - ok[i][0]) / (ok[i + 1][1] - ok[i][1]) for i in range(len(ok) - 1)
             if ok[i + 1][1] > ok[i][1] and (not o.page_rows or ok[i][1] // o.page_rows == ok[i + 1][1] // o.page_rows)]
    L = statistics.median(steps) if steps else 0
    for (ya, na), (yb, nb) in zip(ok, ok[1:]):
        if nb <= na:
            wrong.append({"y": round(yb), "row": nb, "why": f"after row {na}"})
        elif L and (not o.page_rows or na // o.page_rows == nb // o.page_rows) and abs((yb - ya) - (nb - na) * L) > max(4, 0.3 * L):
            wrong.append({"y": round(yb), "row": nb, "why": f"{yb - ya:.0f} px after row {na}, expected {(nb - na) * L:.0f}"})
    nums = sorted({n for _, n in ok})
    print(json.dumps({"ok": len(nums), "wrong": len(wrong), "wrongSample": wrong[:8], "first": nums[0] if nums else None,
                      "last": nums[-1] if nums else None, "lineHeight": round(L, 2),
                      "unreadInside": (nums[-1] - nums[0] + 1 - len(nums)) if nums else None, "height": im.height}))

if __name__ == "__main__":
    main()
