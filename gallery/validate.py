#!/usr/bin/env python3
"""Small static checks for the interactive tradition archive."""
from html.parser import HTMLParser
from pathlib import Path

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
        if value and not value.startswith(("http:", "https:", "data:", "#")):
            self.refs.append(value)

def main():
    for path in (GALLERY / "index.html", GALLERY / "styles.css", GALLERY / "app.js"):
        if not path.exists():
            errors.append(f"missing {path.relative_to(ROOT)}")
    html_path = GALLERY / "index.html"
    if html_path.exists():
        parser = Assets()
        parser.feed(html_path.read_text(encoding="utf-8"))
        for ref in parser.refs:
            if not (GALLERY / ref).exists():
                errors.append(f"gallery/index.html references missing asset: {ref}")
        html = html_path.read_text(encoding="utf-8")
        for element_id in ("group-grid", "search", "source", "motif-grid", "detail-dialog", "dialog-content"):
            if f'id="{element_id}"' not in html:
                errors.append(f"gallery/index.html is missing #{element_id}")
    js_path = GALLERY / "app.js"
    if js_path.exists():
        js = js_path.read_text(encoding="utf-8")
        for required in ("tokens/index.json", "group.files.tokens_json", "patterns/", "data-copy-css"):
            if required not in js:
                errors.append(f"gallery/app.js is missing expected integration: {required}")
    css_path = GALLERY / "styles.css"
    if css_path.exists() and "@media" not in css_path.read_text(encoding="utf-8"):
        errors.append("gallery/styles.css is missing responsive breakpoints")
    if errors:
        print("GALLERY CHECK FAILED")
        for error in errors:
            print(" -", error)
        raise SystemExit(1)
    print("GALLERY CHECK PASSED")

if __name__ == "__main__":
    main()
