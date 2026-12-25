#!/usr/bin/env python3
"""Check a spreadsheet-friendly palette proposal and optionally export a preview."""
import argparse
import csv
import json
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urlsplit

import validate_tokens as existing


ROOT = Path(__file__).resolve().parents[1]
FIELDS = (
    "group", "color_id", "name_vi", "name_en", "hex", "source_url",
    "source_credit", "source_claim", "value_note", "contributor", "rights",
)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def valid_url(value):
    try:
        url = urlsplit(value)
        return (
            url.scheme == "https" and bool(url.hostname)
            and url.username is None and url.password is None
            and not any(ch.isspace() for ch in value)
        )
    except ValueError:
        return False


def read_palette(path):
    groups = {g["slug"] for g in json.loads(
        (ROOT / "tokens/index.json").read_text(encoding="utf-8")
    )["groups"]}
    slug = path.stem
    errors = []
    rows = []
    ids, hexes = set(), set()
    if path.suffix != ".csv" or not SLUG.fullmatch(slug) or slug in groups:
        errors.append("filename: use a new lowercase hyphenated palette ID ending in .csv")
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            if reader.fieldnames != list(FIELDS):
                return slug, rows, errors + [
                    "header: copy the template exactly; save as UTF-8 comma-separated CSV"
                ]
            group = None
            for raw in reader:
                where = f"line {reader.line_num}"
                if None in raw or any(value is None for value in raw.values()):
                    errors.append(f"{where}: wrong number of columns")
                    continue
                row = {key: value.strip() for key, value in raw.items()}
                if not any(row.values()):
                    continue
                for key, value in row.items():
                    if not value:
                        errors.append(f"{where}: {key} is required")
                    elif any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
                        errors.append(f"{where}: {key} must be single-line text without control characters")
                if row["group"] not in groups:
                    errors.append(f"{where}: group must be one of {', '.join(sorted(groups))}")
                if group is None:
                    group = row["group"]
                elif row["group"] != group:
                    errors.append(f"{where}: all rows must use the same group")
                color_id = row["color_id"]
                if not SLUG.fullmatch(color_id):
                    errors.append(f"{where}: color_id must be lowercase ASCII letters, numbers and hyphens")
                if color_id in ids:
                    errors.append(f"{where}: duplicate color_id {color_id}")
                ids.add(color_id)
                hx = row["hex"].upper()
                row["hex"] = hx
                if not existing.HEX.fullmatch(hx):
                    errors.append(f"{where}: hex must be # followed by six hexadecimal digits")
                elif hx in hexes:
                    errors.append(f"{where}: duplicate hex {hx}")
                hexes.add(hx)
                if row["source_url"] and not valid_url(row["source_url"]):
                    errors.append(f"{where}: source_url must be a valid HTTPS URL")
                if row["rights"] != "original-mit":
                    errors.append(f"{where}: rights must be original-mit; submit only original content")
                rows.append(row)
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"cannot read CSV: {exc}")
    if not rows:
        errors.append("palette: at least one color is required")
    return slug, rows, errors


def preview(slug, rows):
    tokens = {}
    css = [":root {"]
    gpl = ["GIMP Palette", f"Name: {slug}", "Columns: 0", "#"]
    expected = {}
    for row in rows:
        name = row["color_id"]
        key = f"{slug}-{name}"
        hx = row["hex"]
        rgb = [int(hx[i:i+2], 16) for i in (1, 3, 5)]
        value = {"colorSpace": "srgb", "components": [v / 255 for v in rgb], "hex": hx}
        ext = {
            "vn.name_vi": row["name_vi"], "vn.name_en": row["name_en"],
            "vn.origin": row["source_claim"],
            "vn.source": "unverified", "vn.source_urls": [],
            "vn.value_kind": "digital-approximation",
            "vn.origin_status": "interpretive", "vn.origin_source_ids": [],
            "vn.context_source_url": row["source_url"],
            "vn.context_source_credit": row["source_credit"],
            "vn.provenance_note": row["value_note"],
            "vn.contributor": row["contributor"], "vn.rights": row["rights"],
        }
        tokens[name] = {"$type": "color", "$value": value, "$extensions": ext}
        existing.color_hex(value, key)
        existing.validate_provenance(ext, key)
        css.append(f"  --{key}: {hx};")
        gpl.append(f"{rgb[0]} {rgb[1]} {rgb[2]}\t{key} {row['name_vi']}")
        expected[key] = (hx, row["name_vi"])
    css.append("}")
    data = {
        "$schema": existing.SCHEMA,
        "$extensions": {"vn.group": rows[0]["group"], "vn.palette_id": slug, "vn.status": "proposal"},
        "color": tokens,
    }
    return {
        "palette.json": json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        "palette.css": "\n".join(css) + "\n",
        "palette.gpl": "\n".join(gpl) + "\n",
    }, expected


def check(path, out=None):
    slug, rows, errors = read_palette(path)
    if not errors:
        # Reuse the canonical token and GIMP validation functions. Keep
        # their module-level error state isolated between proposals.
        previous = existing.errors[:]
        existing.errors.clear()
        try:
            exports, expected = preview(slug, rows)
            with tempfile.TemporaryDirectory() as tmp:
                gpl = Path(tmp) / "palette.gpl"
                gpl.write_text(exports["palette.gpl"], encoding="utf-8")
                existing.validate_gimp_palette(gpl, expected)
            errors.extend(existing.errors)
        finally:
            existing.errors[:] = previous
    if errors:
        for error in errors:
            print(f"{path}: {error}", file=sys.stderr)
        return False
    if out is not None:
        try:
            out.mkdir(exist_ok=False)
            for name, content in exports.items():
                (out / name).write_text(content, encoding="utf-8")
        except OSError as exc:
            print(f"cannot export to {out}: {exc}", file=sys.stderr)
            return False
        print(f"Exported: {out} (CSS, DTCG JSON, GIMP)")
    print(f"PASS {path}: {len(rows)} colors; source and credit fields present; HEX unverified")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palette", type=Path, nargs="?")
    parser.add_argument("--all", action="store_true", help="check examples and proposed palettes")
    parser.add_argument("--out", type=Path, help="export to a new directory")
    args = parser.parse_args()
    if args.all:
        if args.palette or args.out:
            parser.error("--all cannot be combined with a path or --out")
        paths = sorted(
            path for folder in ("examples", "palettes")
            for path in (ROOT / "contributions" / folder).glob("*.csv")
        )
        if not paths:
            parser.error("no palette CSV files found")
        results = [check(path) for path in paths]
        return 0 if all(results) else 1
    if not args.palette:
        parser.error("provide a palette CSV or --all")
    return 0 if check(args.palette, args.out) else 1


if __name__ == "__main__":
    sys.exit(main())
