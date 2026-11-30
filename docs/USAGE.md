# Using the asset layer (v1.1.0)

## Files

| Need | File |
|---|---|
| Discover groups, counts, file paths | `tokens/index.json` |
| Colors with Vietnamese and English names and pigment origins (W3C DTCG) | `tokens/groups/<group>.json` |
| CSS variables for one group | `tokens/groups/<group>.css` |
| All colors for GIMP / Inkscape / Krita | `tokens/vietnam-traditional.gpl` |
| Labeled swatch sheet (all 69 colors) | `assets/swatches.svg` |
| Placeable motif assets | `patterns/*.svg`, rules in `patterns/README.md` |
| Meaning, history, do's and don'ts | `groups/<group>.md` |
| Worked examples | `examples/patterns-gallery.html`, `examples/son-mai-lotus-page.html`, `examples/gom-waves-page.html` |

The legacy `tokens/tokens.json` and `tokens/tokens.css` keep working;
their values are identical to this layer. What they cannot give you is
the names, the origins, the per-group split, and the patterns.

## Token anatomy

Each color in `tokens/groups/<group>.json` is a DTCG token:

```json
"xanh-ngoc": {
  "$value": "#6F8F7B",
  "$type": "color",
  "$description": "Xanh ngọc / Celadon / Jade Green. Pigment or material origin: Iron oxide in a reducing kiln atmosphere (men ngọc). Digital approximation, as documented in groups/gom.md.",
  "$extensions": { "vn.name_vi": "Xanh ngọc", "vn.name_en": "Celadon / Jade Green", "vn.origin": "..." }
}
```

Colors in the hoa-tiet group also carry `vn.family` (Dong Son bronze
drum, Lotus, Lac bird, Water waves, Stylized clouds), matching the five
families in `groups/hoa-tiet.md`.

## A note on the color count

The repo's files contain 69 colors: dong-ho 7, son-mai 10, gom 11,
lua-ao-dai 11, hoa-tiet 30. Older summaries of this repo said 67; the
count in the files, and in `tokens/index.json`, is 69.

## Validating

```
python3 scripts/validate_tokens.py
```

Checks: every group JSON parses and follows the DTCG shape; per-group
CSS agrees with the JSON; the manifest total matches the files; the GIMP
palette and the swatch sheet cover every color; every pattern SVG is
well-formed XML and uses only palette hexes; examples link files that
exist and use only their group's variables and patterns.
