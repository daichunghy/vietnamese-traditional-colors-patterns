#!/usr/bin/env python3
"""Static checks for the traditional archive and its deployable study pages."""
from html.parser import HTMLParser
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT / "gallery"
errors = []

class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        key = "src" if tag in {"script", "img"} else "href"
        value = attrs.get(key, "") if tag in {"script", "img", "link"} else ""
        if value and not value.startswith(("http:", "https:", "data:", "#", "mailto:")):
            self.refs.append(value)

def main():
    required = ("index.html", "styles.css", "app.js", "tradition.html", "tradition.css", "tradition.js")
    for name in required:
        if not (GALLERY / name).exists():
            errors.append(f"missing gallery/{name}")
    for name in ("index.html", "tradition.html"):
        path = GALLERY / name
        if path.exists():
            parser = Assets()
            parser.feed(path.read_text(encoding="utf-8"))
            for ref in parser.refs:
                if not (GALLERY / ref).exists():
                    errors.append(f"gallery/{name} references missing asset: {ref}")
    if not (ROOT / "research/sources.json").exists():
        errors.append("missing research/sources.json")
    manifest_path = ROOT / "tokens/index.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for group in manifest.get("groups", []):
            for key in ("tokens_json", "tokens_css", "guide", "palette_card"):
                path = ROOT / group["files"][key]
                if not path.exists():
                    errors.append(f"{group['slug']} missing {group['files'][key]}")
    js = (GALLERY / "tradition.js").read_text(encoding="utf-8") if (GALLERY / "tradition.js").exists() else ""
    for feature in ("vn.origin", "vn.origin_status", "vn.origin_source_ids", "research/sources.json", "Agent prompt guide", "Modern design applications", "Download SVG", "contrast"):
        if feature not in js:
            errors.append(f"tradition.js missing expected feature: {feature}")
    for motif in ("lotus-tile.svg", "waves-tile.svg", "clouds-tile.svg", "dongson-sun.svg", "sawtooth-border.svg", "lac-bird.svg"):
        if not (ROOT / "patterns" / motif).exists():
            errors.append(f"missing pattern asset: {motif}")
    swatches = ROOT / "assets/swatches.svg"
    if swatches.exists():
        swatch_text = swatches.read_text(encoding="utf-8")
        if "Vàng nghệ" in swatch_text or "Turmeric Yellow" in swatch_text:
            errors.append("assets/swatches.svg still contains the superseded Dong Ho turmeric attribution")
    if not (ROOT / "assets/palettes/dong-ho.svg").exists():
        errors.append("missing corrected Dong Ho vector palette card")
    if errors:
        print("GALLERY CHECK FAILED")
        for error in errors:
            print(" -", error)
        raise SystemExit(1)
    print("GALLERY CHECK PASSED")

if __name__ == "__main__":
    main()
