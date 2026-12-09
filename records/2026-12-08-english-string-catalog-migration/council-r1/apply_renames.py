"""Apply {old id: new id} to a tree: catalog tables, C++ accessor paths, dotted ids (JS, shell, Python,
templates, tests, docs) and C macros, in one pass per file so no rename feeds another.

  apply_renames.py MAP ROOT [FILES...]   FILES default to git ls-files under ROOT.
"""
import json, re, subprocess, sys
from pathlib import Path
mapping = json.loads(Path(sys.argv[1]).read_text())
root = Path(sys.argv[2])
sys.path.insert(0, str(root / "tools/strings"))
import generate

def macro(ident):
    class E:  # generate.c_macro reads only the id
        pass
    e = E(); e.id = ident; e.segments = ident.split(".")
    return generate.c_macro(e)

subs = {}
for old, new in mapping.items():
    subs[old] = new
    subs[old.replace(".", "::")] = new.replace(".", "::")
    subs[macro(old)] = macro(new)
# Longest first, whole tokens only: an id never matches inside a longer one.
pattern = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(re.escape(k) for k in sorted(subs, key=len, reverse=True)) + r")(?![A-Za-z0-9_])")
files = sys.argv[3:] or subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True, check=True).stdout.split()
changed = 0
for rel in files:
    path = root / rel
    if not path.is_file() or path.suffix in (".png", ".jpg", ".webp", ".ico", ".gz", ".zst", ".bin", ".cat", ".svgz", ".ttf", ".otf"):
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    out, n = pattern.subn(lambda m: subs[m.group(1)], text)
    if n:
        path.write_text(out, encoding="utf-8")
        changed += 1
        print(f"{rel}: {n}")
print(f"{changed} files", file=sys.stderr)
