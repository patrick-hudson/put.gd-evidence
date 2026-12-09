"""Find catalog ids whose generated slug leaves out a "not" its English has, and propose new ids.

The migration's slug (tools/strings/migrate.py _slug) dropped every C++ reserved word, "not" among
them, so "The clipboard is not available" became the_clipboard_is_available. The new slug keeps
"not"; other dropped reserved words (and, or, delete...) don't turn the meaning round and stay out.
Prints a JSON map {old id: new id}.
"""
import json, re, sys
from pathlib import Path
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "tools/strings"))
import generate, migrate

entries = generate.load(root / "src/strings/en")
ids = {e.id for e in entries}

def words_of(text):
    return re.findall(r"[a-z0-9]+", migrate.QT_ARG.sub(" ", text).lower().replace("'", ""))

def slug(words, keep=()):
    kept = [w for w in words if w not in generate.CPP_RESERVED or w in keep]
    return kept[:5]

AUXILIARY = {"is", "are", "was", "were", "be", "been", "does", "did", "do", "could", "can", "has", "have", "had",
             "will", "would", "should", "may", "might", "must"}
renames = {}
for e in entries:
    seg = e.segments[-1]
    base = re.sub(r"_\d+$", "", seg)
    forms = [t for t in (e.text, e.other, e.one) if t]
    found = None
    for text in forms:
        # The migration slugged the source text, with %1 or with the param's name in its place: try both.
        for variant in (re.sub(r"%\{[a-z0-9_]+\}", " ", text), re.sub(r"%\{([a-z0-9_]+)\}", r" \1 ", text)):
            words = words_of(variant)
            old = slug(words)
            if not old or "_".join(old) not in (base, base.removesuffix("_label")) or "not" not in words:
                continue
            positions = [i for i, w in enumerate(words) if w not in generate.CPP_RESERVED][:5]
            first_not = words.index("not")
            # "not" inside the slug's span turns it round; right after a closing auxiliary ("..._does") too.
            if first_not < positions[-1] or (first_not == positions[-1] + 1 and words[positions[-1]] in AUXILIARY):
                kept = slug(words, keep={"not"})
                if "not" not in kept:
                    kept = old + ["not"]
                found = kept
                break
        if found:
            break
    if found:
        renames[e.id] = (e, found)

taken = ids - set(renames)
out = {}
for ident in sorted(renames):
    e, new_words = renames[ident]
    prefix = ".".join(e.segments[:-1])
    seg = migrate._segment("_".join(new_words), "words")
    new, n = f"{prefix}.{seg}", 2
    while new in taken:
        new, n = f"{prefix}.{seg}_{n}", n + 1
    taken.add(new)
    out[ident] = new
json.dump(out, sys.stdout, indent=1)
print(f"\n{len(out)} renames", file=sys.stderr)
