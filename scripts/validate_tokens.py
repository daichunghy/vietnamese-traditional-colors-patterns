#!/usr/bin/env python3
"""Validate the asset layer (v1.1.0) of this repository.

Run from the repository root:  python3 scripts/validate_tokens.py

Checks:
  1. tokens/groups/<group>.json parses; every color token has $value,
     $type and the vn.name_vi / vn.name_en / vn.origin extensions.
  2. tokens/groups/<group>.css declares the same hex for every color.
  3. tokens/index.json total_colors equals the number of colors found,
     and, when the legacy tokens/tokens.json is present, the per-group
     hex sets agree with it exactly.
  4. tokens/vietnam-traditional.gpl has one entry per color;
     assets/swatches.svg contains every hex.
  5. Every patterns/*.svg is well-formed XML and uses only hexes from
     the palettes; patterns/README.md exists.
  6. Every examples/*.html links files that exist (relative to the repo
     root) and, when it uses var(--...), only variables its linked group
     CSS declares.
Exits 1 and prints every problem; exits 0 when clean.
"""
import json, os, re, sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
errors = []

def main():
    idx = json.load(open(os.path.join(ROOT, "tokens", "index.json"), encoding="utf-8"))
    total = 0
    all_hex = set()
    group_vars = {}
    legacy = None
    legacy_path = os.path.join(ROOT, "tokens", "tokens.json")
    if os.path.exists(legacy_path):
        legacy = json.load(open(legacy_path, encoding="utf-8")).get("group", {})
    for g in idx["groups"]:
        gslug = g["slug"]
        jp = os.path.join(ROOT, "tokens", "groups", gslug + ".json")
        if not os.path.exists(jp):
            errors.append(f"{gslug}: missing tokens/groups/{gslug}.json"); continue
        data = json.load(open(jp, encoding="utf-8"))
        colors = data.get("color", {})
        if len(colors) != g["color_count"]:
            errors.append(f"{gslug}: manifest says {g['color_count']} colors, JSON has {len(colors)}")
        hexset = set()
        for slug, tok in colors.items():
            total += 1
            v = tok.get("$value")
            if not isinstance(v, str) or not HEX.match(v or ""):
                errors.append(f"{gslug}/{slug}: bad color value {v!r}"); continue
            hexset.add(v.upper()); all_hex.add(v.upper())
            ext = tok.get("$extensions", {})
            for key in ("vn.name_vi", "vn.name_en", "vn.origin"):
                if not ext.get(key):
                    errors.append(f"{gslug}/{slug}: missing extension {key}")
        cp = os.path.join(ROOT, "tokens", "groups", gslug + ".css")
        if not os.path.exists(cp):
            errors.append(f"{gslug}: missing tokens/groups/{gslug}.css")
        else:
            css = open(cp, encoding="utf-8").read()
            group_vars[gslug] = set(re.findall(r"--([\w-]+):", css))
            css_map = dict(re.findall(r"--" + re.escape(gslug) + r"-([\w-]+):\s*(#[0-9A-Fa-f]{6});", css))
            for slug, tok in colors.items():
                if css_map.get(slug, "").upper() != (tok.get("$value") or "").upper():
                    errors.append(f"{gslug}/{slug}: CSS value differs from JSON")
        if legacy is not None and gslug in legacy:
            legacy_hex = set(x.upper() for x in legacy[gslug].values())
            if legacy_hex != hexset:
                errors.append(f"{gslug}: hex set differs from legacy tokens.json "
                              f"({sorted(legacy_hex ^ hexset)})")
        if not os.path.exists(os.path.join(ROOT, "groups", gslug + ".md")):
            errors.append(f"{gslug}: missing groups/{gslug}.md")
    if total != idx.get("total_colors"):
        errors.append(f"manifest total_colors {idx.get('total_colors')} != counted {total}")
    gpl_path = os.path.join(ROOT, "tokens", "vietnam-traditional.gpl")
    if not os.path.exists(gpl_path):
        errors.append("missing tokens/vietnam-traditional.gpl")
    else:
        lines = [l for l in open(gpl_path, encoding="utf-8").read().splitlines()
                 if re.match(r"^\s*\d+\s+\d+\s+\d+\s", l)]
        if len(lines) != total:
            errors.append(f".gpl has {len(lines)} entries, expected {total}")
    sw_path = os.path.join(ROOT, "assets", "swatches.svg")
    if not os.path.exists(sw_path):
        errors.append("missing assets/swatches.svg")
    else:
        sw = open(sw_path, encoding="utf-8").read().upper()
        for h in all_hex:
            if h not in sw:
                errors.append(f"swatches.svg is missing {h}")
    pat_dir = os.path.join(ROOT, "patterns")
    if not os.path.isdir(pat_dir) or not os.path.exists(os.path.join(pat_dir, "README.md")):
        errors.append("patterns/ or patterns/README.md missing")
    else:
        for fn in sorted(os.listdir(pat_dir)):
            if fn.endswith(".svg"):
                p = os.path.join(pat_dir, fn)
                try:
                    ET.parse(p)
                except Exception as e:
                    errors.append(f"patterns/{fn}: not well-formed XML: {e}"); continue
                for h in set(x.upper() for x in re.findall(r"#[0-9A-Fa-f]{6}\b", open(p, encoding="utf-8").read())):
                    if h not in all_hex and h != "#CCCCCC":
                        errors.append(f"patterns/{fn}: hex {h} is not in any palette")
    ex_dir = os.path.join(ROOT, "examples")
    if os.path.isdir(ex_dir):
        for fn in sorted(os.listdir(ex_dir)):
            if not fn.endswith(".html"): continue
            html = open(os.path.join(ex_dir, fn), encoding="utf-8").read()
            for ref in re.findall(r'(?:href|src)="(\.\./[^"]+)"', html) + \
                       re.findall(r'url\("(\.\./[^"]+)"\)', html):
                target = os.path.normpath(os.path.join(ex_dir, ref))
                if not os.path.exists(target):
                    errors.append(f"examples/{fn}: referenced file missing: {ref}")
            linked = re.findall(r'href="\.\./tokens/groups/([\w-]+)\.css"', html)
            allowed = set()
            for gslug in linked:
                allowed |= group_vars.get(gslug, set())
            for var in set(re.findall(r"var\(--([\w-]+)\)", html)):
                if allowed and var not in allowed:
                    errors.append(f"examples/{fn}: uses var --{var} not declared by its linked group CSS")
    print(f"groups checked: {len(idx['groups'])}; colors checked: {total}")
    if errors:
        print("ERRORS:")
        for e in errors: print(" -", e)
        sys.exit(1)
    print("ASSET LAYER OK")

if __name__ == "__main__":
    main()
