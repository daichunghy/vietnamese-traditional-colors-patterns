# Using the asset layer (DTCG 2025.10)

The per-group token files provide machine-readable colors while preserving
Vietnamese names, English names, candidate material origins and provenance
status.

## Files

| Need | File |
|---|---|
| Discover groups, counts and paths | `tokens/index.json` |
| DTCG 2025.10 color tokens | `tokens/groups/<group>.json` |
| CSS variables for one group | `tokens/groups/<group>.css` |
| All colors for GIMP / Inkscape / Krita | `tokens/vietnam-traditional.gpl` |
| Labeled swatch sheet (69 colors) | `assets/swatches.svg` |
| Placeable motif assets and rules | `patterns/*.svg`, `patterns/README.md` |
| Cultural context and usage guidance | `groups/<group>.md` |
| Worked examples | `examples/` |

The legacy `tokens/tokens.json` and `tokens/tokens.css` remain for
compatibility. The legacy JSON is a simple slug-to-hex map, not a DTCG
token file. New integrations should use the per-group JSON or CSS.

## Token anatomy

Each color is a DTCG 2025.10 sRGB color value. The components are normalized
to the range 0 to 1; `hex` is a six-digit fallback. The example below shows
the structure, not a claim that the source attribution has been verified.

```json
{
  "$schema": "https://www.designtokens.org/schemas/2025.10/format.json",
  "color": {
    "do-son": {
      "$type": "color",
      "$value": {
        "colorSpace": "srgb",
        "components": [0.6941176471, 0.1058823529, 0.1764705882],
        "hex": "#B1272D"
      },
      "$extensions": {
        "vn.name_vi": "Đỏ son",
        "vn.name_en": "Vermilion Red",
        "vn.origin": "Working pigment/material attribution",
        "vn.source": "unverified",
        "vn.source_urls": [],
        "vn.value_kind": "digital-approximation"
      }
    }
  }
}
```

## Provenance labels

Each color token carries `$extensions.vn.source` and
`$extensions.vn.source_urls`.

| Status | Meaning |
|---|---|
| `official` | Supported by a primary or institutional source |
| `observed` | Directly observed in a cited collection or artefact |
| `approximate` | Digital reconstruction from a cited source |
| `unverified` | No direct source URL is recorded; treat as a working reference |

At this revision, the palette and material-origin entries are marked
`unverified`. The hex values are digital approximations and the origins
are research leads, not definitive historical recipes.

## Color count

The files contain 69 colors: dong-ho 7, son-mai 10, gom 11,
lua-ao-dai 11, and hoa-tiet 30.

## Validating

```bash
python3 scripts/validate.py
python3 scripts/validate_tokens.py
```

The token validator checks DTCG color shapes, provenance metadata,
per-group CSS parity, the manifest and keyed legacy JSON/CSS parity
(including the historical `lua-` prefix), GIMP and SVG
exports, pattern colors, and example links/variables. It is a focused
validator for the value shapes used by this repository, not a full DTCG
processor. The CSS, legacy palette and other exports represent opaque colors;
non-opaque DTCG alpha values are rejected rather than silently discarded.
