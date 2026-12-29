# AGENTS.md

Instructions for coding agents working in `daichunghy/vietnamese-traditional-colors-patterns`.

## Scope

Reference library for Vietnamese traditional palettes and motifs (Markdown guides, CSS/DTCG tokens, SVG assets, provenance notes, and a static gallery).

## Provenance & Honesty Boundaries

- HEX values are unverified digital approximations unless backed by cited primary evidence; see `docs/PROVENANCE.md`.
- Evidence for a named material or motif does not verify an exact HEX value. Never fabricate sources or citations.

## Setup, build and tests (Python 3.12 + Node 20)

```bash
python3 scripts/validate.py
python3 scripts/validate_tokens.py
python3 scripts/check_palette.py --all
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 gallery/validate.py
node --test gallery/search.test.cjs gallery/tradition.test.cjs
node --check gallery/app.js && node --check gallery/tradition.js
```

## Conventions

See `.github/workflows/validate.yml` for the full CI validation and Pages smoke checks.
