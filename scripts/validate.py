"""Full QA validation for this repository.

Checks, for every brand/group file:
  1. No em dash or en dash characters in any Markdown file.
  2. Every image and internal file link referenced in Markdown exists.
  3. Palette table hexes, per-file CSS token blocks, tokens.json and
     tokens/tokens.css all agree (names and values).
  4. A palette card image exists for every entry, plus assets/hero.png.
Exits 1 and prints every problem found; exits 0 when clean.
"""
import json, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sub = "brands" if os.path.isdir(os.path.join(root, "brands")) else "groups"
errors = []
def flat_hex(obj):
    out = []
    if isinstance(obj, str):
        if re.fullmatch(r"#[0-9A-Fa-f]{6}", obj): out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values(): out += flat_hex(v)
    elif isinstance(obj, list):
        for v in obj: out += flat_hex(v)
    return out
for dirpath, dirs, files in os.walk(root):
    if "research" in dirpath or ".git" in dirpath: continue
    for f in files:
        if not f.endswith(".md"): continue
        p = os.path.join(dirpath, f); t = open(p, encoding="utf-8").read()
        if "\u2014" in t or "\u2013" in t: errors.append(f"dash character in {os.path.relpath(p, root)}")
        for m in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", t):
            if not m.startswith("http") and not os.path.exists(os.path.normpath(os.path.join(dirpath, m))):
                errors.append(f"missing image {m} referenced in {f}")
        for m in re.findall(r"\]\((?!http|#)([^)]+\.(?:md|html|json|css))\)", t):
            if not os.path.exists(os.path.normpath(os.path.join(dirpath, m))):
                errors.append(f"missing link target {m} in {f}")
tj = json.load(open(os.path.join(root, "tokens/tokens.json")))
key = "brand" if "brand" in tj else "group"
css_map = dict(re.findall(r"--([\w-]+):\s*(#[0-9A-Fa-f]{6});", open(os.path.join(root, "tokens/tokens.css")).read()))
for slug, colors in tj[key].items():
    p = os.path.join(root, sub, f"{slug}.md")
    if not os.path.exists(p): errors.append(f"missing {sub}/{slug}.md"); continue
    t = open(p, encoding="utf-8").read()
    table_hex = set(h.upper() for h in re.findall(r"`(#[0-9A-Fa-f]{6})`", "\n".join(l for l in t.split("\n") if l.strip().startswith("|"))))
    tok_hex = set(h.upper() for h in flat_hex(colors))
    if table_hex != tok_hex: errors.append(f"{slug}: table hexes != token hexes ({sorted(table_hex ^ tok_hex)})")
    m = re.search(r"```css\n(.*?)```", t, re.S)
    if not m: errors.append(f"{slug}: no css token block")
    else:
        for name, hx in re.findall(r"--([\w-]+):\s*(#[0-9A-Fa-f]{6});", m.group(1)):
            if css_map.get(name, "").upper() != hx.upper(): errors.append(f"{slug}: var --{name} mismatch with tokens.css")
    if not os.path.exists(os.path.join(root, f"assets/palettes/{slug}.png")): errors.append(f"missing palette card {slug}")
if not os.path.exists(os.path.join(root, "assets/hero.png")): errors.append("missing assets/hero.png")
print(f"entries checked: {len(tj[key])}")
if errors:
    print("ERRORS:"); [print(" -", e) for e in errors]; sys.exit(1)
print("ALL CHECKS PASSED")
