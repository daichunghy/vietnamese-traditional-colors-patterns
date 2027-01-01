#!/usr/bin/env python3
"""Validate the DTCG 2025.10 traditional-color token layer.

Run from the repository root: python3 scripts/validate_tokens.py

Checks DTCG sRGB values and provenance, per-group CSS parity, the legacy
palette, GIMP and SVG exports, pattern assets, and worked examples. This is
a focused validator for the token shapes used here, not a full DTCG engine.
"""
import json, os, re, sys
import unicodedata
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = "https://www.designtokens.org/schemas/2025.10/format.json"
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
VALID_SOURCES = {"official", "observed", "approximate", "unverified"}
VALID_ORIGIN_STATUS = {"documented", "partially-documented", "interpretive", "unverified"}
SOURCE_IDS = set()
errors = []

def color_hex(value, where):
    if not isinstance(value, dict) or value.get("colorSpace") != "srgb":
        errors.append(f"{where}: expected an sRGB DTCG color object")
        return None
    components = value.get("components")
    if not isinstance(components, list) or len(components) != 3:
        errors.append(f"{where}: sRGB color must have three components")
        return None
    if any(not isinstance(c, (int, float)) or isinstance(c, bool) or not 0 <= c <= 1 for c in components):
        errors.append(f"{where}: sRGB components must be numbers from 0 to 1")
        return None
    alpha = value.get("alpha", 1)
    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)) or alpha != 1:
        errors.append(f"{where}: opaque exports require alpha 1")
        return None
    hx = value.get("hex")
    if not isinstance(hx, str) or not HEX.fullmatch(hx):
        errors.append(f"{where}: expected a six-digit hex fallback")
        return None
    expected = [int(hx[i:i+2], 16) for i in (1, 3, 5)]
    actual = [round(c * 255) for c in components]
    if expected != actual:
        errors.append(f"{where}: hex fallback does not match sRGB components")
    return hx.upper()

def compare_color_map(actual, expected, where):
    if not isinstance(actual, dict):
        errors.append(f"{where}: expected a color map")
        return
    for key in sorted(expected.keys() - actual.keys()):
        errors.append(f"{where}: missing key {key}")
    for key in sorted(actual.keys() - expected.keys()):
        errors.append(f"{where}: unexpected key {key}")
    for key in sorted(expected.keys() & actual.keys()):
        value = actual[key]
        if not isinstance(value, str) or value.upper() != expected[key]:
            errors.append(f"{where}: {key}: {value!r} differs from token {expected[key]}")


def read_css_colors(path, where):
    with open(path, encoding="utf-8") as stream:
        css = re.sub(r"/\*[\s\S]*?\*/", "", stream.read())
    colors = {}
    for key, value in re.findall(r"--([\w-]+)\s*:\s*([^;]+);", css):
        if key in colors:
            errors.append(f"{where}: duplicate CSS variable --{key}")
        colors[key] = value.strip()
    return colors


def validate_gimp_palette(path, expected):
    # GPL permits free-form color names. This repository prefixes each
    # display name with its stable group-token key so we can verify both RGB
    # and the Vietnamese label that people see in GIMP.
    with open(path, encoding="utf-8") as palette:
        if palette.readline().rstrip("\n") != "GIMP Palette":
            errors.append(".gpl: missing GIMP Palette header")
            return
        seen = set()
        has_name = False
        for line_no, raw in enumerate(palette, 2):
            # The optional column count belongs immediately after the name.
            if line_no == 2 and raw.startswith("Name: "):
                has_name = True
                continue
            if line_no == 3 and has_name and raw.startswith("Columns: "):
                columns = raw[len("Columns: "):].strip()
                if not re.fullmatch(r"[0-9]+", columns):
                    errors.append(".gpl:3: expected a Columns value between 0 and 255")
                    return
                normalized = columns.lstrip("0") or "0"
                if len(normalized) > 3 or int(normalized) > 255:
                    errors.append(".gpl:3: expected a Columns value between 0 and 255")
                    return
                continue
            line = raw.rstrip("\n")
            # GIMP skips only empty lines and comments starting in column one.
            # Its RGB fields use ASCII spaces/tabs, not Unicode whitespace.
            if not line or line.startswith("#"):
                continue
            parts = re.split(r"[ \t]+", line.strip(" \t"), maxsplit=4)
            if len(parts) < 4 or any(not re.fullmatch(r"[0-9]{1,3}", x) for x in parts[:3]):
                errors.append(f".gpl:{line_no}: expected RGB components and a token key")
                continue
            key = parts[3]
            if key in seen:
                errors.append(f".gpl:{line_no}: duplicate entry {key}")
                continue
            seen.add(key)
            rgb = tuple(map(int, parts[:3]))
            if any(c > 255 for c in rgb):
                errors.append(f".gpl:{line_no}: {key}: RGB components must be between 0 and 255")
                continue
            if key not in expected:
                errors.append(f".gpl:{line_no}: unknown entry {key}")
                continue
            expected_hex, expected_label = expected[key]
            actual = "#{:02X}{:02X}{:02X}".format(*rgb)
            if actual != expected_hex:
                errors.append(f".gpl:{line_no}: {key}: RGB {actual} differs from token {expected_hex}")
            label = parts[4] if len(parts) == 5 else ""
            if isinstance(expected_label, str):
                expected_label = unicodedata.normalize("NFC", expected_label)
            if unicodedata.normalize("NFC", label) != expected_label:
                errors.append(f".gpl:{line_no}: {key}: Vietnamese label {label!r} differs from token {expected_label!r}")
        for key in sorted(expected.keys() - seen):
            errors.append(f".gpl: missing entry {key}")


def validate_provenance(ext, where):
    source = ext.get("vn.source")
    urls = ext.get("vn.source_urls")
    if source not in VALID_SOURCES:
        errors.append(f"{where}: missing or invalid vn.source status")
    if not isinstance(urls, list) or any(not isinstance(url, str) or not url.startswith(("https://", "http://")) for url in urls):
        errors.append(f"{where}: vn.source_urls must be an array of HTTP(S) URLs")
    elif source in {"official", "observed", "approximate"} and not urls:
        errors.append(f"{where}: {source} status requires at least one source URL")
    origin_status = ext.get("vn.origin_status")
    if origin_status not in VALID_ORIGIN_STATUS:
        errors.append(f"{where}: missing or invalid vn.origin_status")
    origin_ids = ext.get("vn.origin_source_ids", [])
    if not isinstance(origin_ids, list) or any(not isinstance(x, str) for x in origin_ids):
        errors.append(f"{where}: vn.origin_source_ids must be an array of source IDs")
    else:
        for source_id in origin_ids:
            if source_id not in SOURCE_IDS:
                errors.append(f"{where}: unknown origin source ID {source_id!r}")
        if origin_status in {"documented", "partially-documented"} and not origin_ids:
            errors.append(f"{where}: {origin_status} origin status requires at least one source ID")

def main():
    global SOURCE_IDS
    source_path = os.path.join(ROOT, "research", "sources.json")
    if not os.path.exists(source_path):
        errors.append("missing research/sources.json")
        sources = []
    else:
        try:
            registry = json.load(open(source_path, encoding="utf-8"))
            sources = registry.get("sources", [])
        except Exception as exc:
            errors.append(f"research/sources.json does not parse: {exc}")
            sources = []
    for source in sources:
        source_id = source.get("id")
        if not isinstance(source_id, str) or not source_id:
            errors.append("research/sources.json contains a source without an ID")
            continue
        if source_id in SOURCE_IDS:
            errors.append(f"duplicate source ID {source_id}")
        SOURCE_IDS.add(source_id)
        if not source.get("title") or not source.get("publisher"):
            errors.append(f"{source_id}: source title and publisher are required")
        if not isinstance(source.get("url"), str) or not source["url"].startswith("https://"):
            errors.append(f"{source_id}: source URL must be HTTPS")
        if not isinstance(source.get("supports"), list) or not source["supports"]:
            errors.append(f"{source_id}: supports must be a non-empty array")
        if not isinstance(source.get("limitations"), list) or not source["limitations"]:
            errors.append(f"{source_id}: limitations must be a non-empty array")
    idx = json.load(open(os.path.join(ROOT, "tokens", "index.json"), encoding="utf-8"))
    total = 0
    all_hex = set()
    gimp_tokens = {}
    group_vars = {}
    legacy_expected = {}
    for group in idx["groups"]:
        slug = group["slug"]
        path = os.path.join(ROOT, "tokens", "groups", slug + ".json")
        if not os.path.exists(path):
            errors.append(f"{slug}: missing tokens/groups/{slug}.json")
            continue
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{slug}: JSON does not parse: {exc}")
            continue
        if data.get("$schema") != SCHEMA:
            errors.append(f"{slug}: missing DTCG 2025.10 $schema")
        if data.get("$extensions", {}).get("vn.group") != group.get("name"):
            errors.append(f"{slug}: root vn.group metadata differs from tokens/index.json")
        group_source_ids = data.get("$extensions", {}).get("vn.group_source_ids", [])
        if not isinstance(group_source_ids, list):
            errors.append(f"{slug}: vn.group_source_ids must be an array")
        else:
            for source_id in group_source_ids:
                if source_id not in SOURCE_IDS:
                    errors.append(f"{slug}: unknown group source ID {source_id!r}")
        colors = data.get("color", {})
        if len(colors) != group["color_count"]:
            errors.append(f"{slug}: manifest says {group['color_count']} colors, JSON has {len(colors)}")
        expected_colors = {}
        # The original public CSS/JSON used "lua-" before per-group files.
        legacy_prefix = "lua" if slug == "lua-ao-dai" else slug
        legacy_expected[slug] = {}
        for name, token in colors.items():
            total += 1
            if token.get("$type") != "color":
                errors.append(f"{slug}/{name}: token type must be color")
            value = color_hex(token.get("$value"), f"{slug}/{name}")
            ext = token.get("$extensions", {})
            for key in ("vn.name_vi", "vn.name_en", "vn.origin"):
                if not ext.get(key):
                    errors.append(f"{slug}/{name}: missing extension {key}")
            validate_provenance(ext, f"{slug}/{name}")
            if ext.get("vn.value_kind") != "digital-approximation":
                errors.append(f"{slug}/{name}: missing digital-approximation value label")
            if value:
                expected_colors[f"{slug}-{name}"] = value
                legacy_expected[slug][f"{legacy_prefix}-{name}"] = value
                all_hex.add(value)
                gimp_tokens[f"{slug}-{name}"] = (value, ext.get("vn.name_vi"))
        css_path = os.path.join(ROOT, "tokens", "groups", slug + ".css")
        if not os.path.exists(css_path):
            errors.append(f"{slug}: missing tokens/groups/{slug}.css")
        else:
            css_map = read_css_colors(css_path, f"{slug} CSS")
            group_vars[slug] = set(css_map)
            compare_color_map(css_map, expected_colors, f"{slug} CSS")
        if not os.path.exists(os.path.join(ROOT, "groups", slug + ".md")):
            errors.append(f"{slug}: missing groups/{slug}.md")
    if total != idx.get("total_colors"):
        errors.append(f"manifest total_colors {idx.get('total_colors')} != counted {total}")
    legacy_path = os.path.join(ROOT, "tokens", "tokens.json")
    if not os.path.exists(legacy_path):
        errors.append("missing tokens/tokens.json")
    else:
        try:
            with open(legacy_path, encoding="utf-8") as stream:
                legacy = json.load(stream)["group"]
            if not isinstance(legacy, dict):
                raise ValueError("expected a group color map")
            for slug in sorted(legacy_expected.keys() - legacy.keys()):
                errors.append(f"legacy JSON: missing group {slug}")
            for slug in sorted(legacy.keys() - legacy_expected.keys()):
                errors.append(f"legacy JSON: unexpected group {slug}")
            for slug in sorted(legacy.keys() & legacy_expected.keys()):
                compare_color_map(legacy[slug], legacy_expected[slug], f"legacy JSON {slug}")
        except (ValueError, KeyError, TypeError) as exc:
            errors.append(f"tokens/tokens.json: invalid legacy palette: {exc}")
    legacy_css = os.path.join(ROOT, "tokens", "tokens.css")
    if not os.path.exists(legacy_css):
        errors.append("missing tokens/tokens.css")
    else:
        expected = {key: value for colors in legacy_expected.values() for key, value in colors.items()}
        compare_color_map(read_css_colors(legacy_css, "legacy CSS"), expected, "legacy CSS")
    gpl_path = os.path.join(ROOT, "tokens", "vietnam-traditional.gpl")
    if not os.path.exists(gpl_path):
        errors.append("missing tokens/vietnam-traditional.gpl")
    else:
        validate_gimp_palette(gpl_path, gimp_tokens)
    sw_path = os.path.join(ROOT, "assets", "swatches.svg")
    if not os.path.exists(sw_path):
        errors.append("missing assets/swatches.svg")
    else:
        swatches = open(sw_path, encoding="utf-8").read().upper()
        for hx in all_hex:
            if hx not in swatches:
                errors.append(f"swatches.svg is missing {hx}")
    pattern_dir = os.path.join(ROOT, "patterns")
    if not os.path.isdir(pattern_dir) or not os.path.exists(os.path.join(pattern_dir, "README.md")):
        errors.append("patterns/ or patterns/README.md missing")
    else:
        for filename in sorted(os.listdir(pattern_dir)):
            if not filename.endswith(".svg"):
                continue
            path = os.path.join(pattern_dir, filename)
            try:
                ET.parse(path)
            except Exception as exc:
                errors.append(f"patterns/{filename}: not well-formed XML: {exc}")
                continue
            source = open(path, encoding="utf-8").read()
            for hx in set(value.upper() for value in re.findall(r"#[0-9A-Fa-f]{6}\b", source)):
                if hx not in all_hex and hx != "#CCCCCC":
                    errors.append(f"patterns/{filename}: hex {hx} is not in any palette")
    examples_dir = os.path.join(ROOT, "examples")
    if os.path.isdir(examples_dir):
        for filename in sorted(os.listdir(examples_dir)):
            if not filename.endswith(".html"):
                continue
            html = open(os.path.join(examples_dir, filename), encoding="utf-8").read()
            refs = re.findall(r'(?:href|src)="(\.\./[^"]+)"', html)
            refs += re.findall(r'url\("(\.\./[^"]+)"\)', html)
            for ref in refs:
                target = os.path.normpath(os.path.join(examples_dir, ref))
                if not os.path.exists(target):
                    errors.append(f"examples/{filename}: referenced file missing: {ref}")
            linked = re.findall(r'href="\.\./tokens/groups/([\w-]+)\.css"', html)
            allowed = set()
            for group_slug in linked:
                allowed |= group_vars.get(group_slug, set())
            for var in set(re.findall(r"var\(--([\w-]+)\)", html)):
                if allowed and var not in allowed:
                    errors.append(f"examples/{filename}: uses var --{var} not declared by its linked group CSS")
    print(f"groups checked: {len(idx['groups'])}; colors checked: {total}")
    if errors:
        print("ERRORS:")
        for error in errors:
            print(" -", error)
        sys.exit(1)
    print("DTCG TOKEN LAYER OK")

if __name__ == "__main__":
    main()
