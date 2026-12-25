# Vietnamese Traditional Colors and Patterns

![Banner](assets/hero.png)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Groups](https://img.shields.io/badge/groups-5-blue)
![Format](https://img.shields.io/badge/format-Markdown%20%2B%20JSON%20%2B%20CSS-green)
![For](https://img.shields.io/badge/for-AI%20design%20agents-purple)
[![Validate](https://github.com/daichunghy/vietnamese-traditional-colors-patterns/actions/workflows/validate.yml/badge.svg)](https://github.com/daichunghy/vietnamese-traditional-colors-patterns/actions/workflows/validate.yml)

A reference for designers, researchers and design agents working with
Vietnamese traditional palettes and motifs. Browse the studies for material
context, or reuse the CSS, DTCG tokens and SVG assets in a project.

The HEX values are unverified digital approximations. Evidence for a named
material or motif does not verify its exact HEX value. See
[Data provenance](docs/PROVENANCE.md) before citing a color.

**[Open the live demo](https://daichunghy.github.io/vietnamese-traditional-colors-patterns/)** - no install needed.

## Start here

| To | Start with |
| --- | --- |
| Contribute a sourced palette without coding | [10-minute CSV guide / Hướng dẫn đóng góp](contributions/README.md) |
| Explore without installing anything | [Five tradition guides](#groups) and the [labeled swatch sheet](assets/swatches.svg) |
| Inspect a palette and try the contrast checker | [Open the live gallery](https://daichunghy.github.io/vietnamese-traditional-colors-patterns/) or [run it locally](#interactive-gallery) |
| Use colors in a site or design tool | Đông Hồ [CSS variables](tokens/groups/dong-ho.css), [DTCG JSON](tokens/groups/dong-ho.json), or the [full GIMP palette](tokens/vietnam-traditional.gpl) |
| Reuse a motif | [SVG example source](examples/patterns-gallery.html) and [motif usage notes](patterns/README.md) |
| Give a design agent the research context | [Use it as an AI agent skill](#use-it-as-an-ai-agent-skill) |

## Groups

| # | Group | File |
|---|---|---|
| 1 | Dong Ho folk paintings | [dong-ho](groups/dong-ho.md) |
| 2 | Lacquerware (son mai) | [son-mai](groups/son-mai.md) |
| 3 | Ceramics: Bat Trang and other Vietnamese lines | [gom](groups/gom.md) |
| 4 | Silk and ao dai | [lua-ao-dai](groups/lua-ao-dai.md) |
| 5 | Traditional motifs | [hoa-tiet](groups/hoa-tiet.md) |

## Interactive gallery

From a checkout of this repository, run this command at its root:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open <http://127.0.0.1:8000/gallery/>. Try the
[Đông Hồ study](http://127.0.0.1:8000/gallery/tradition.html?group=dong-ho#palette):
choose two colors to check their contrast, then use **CSS variables** or
**DTCG JSON** to download that tradition's palette. **Full GIMP palette**
downloads the combined collection, not just Đông Hồ.

See [gallery setup](gallery/README.md) for details and [the asset guide](docs/USAGE.md)
for the other formats.

## Palette gallery

| Dong Ho | Son Mai | Ceramics |
|---|---|---|
| ![Dong Ho palette](assets/palettes/dong-ho.svg) | ![Son Mai palette](assets/palettes/son-mai.png) | ![Ceramics palette](assets/palettes/gom.png) |

| Silk and Ao Dai | Traditional Motifs |
|---|---|
| ![Silk and Ao Dai palette](assets/palettes/lua-ao-dai.png) | ![Traditional Motifs palette](assets/palettes/hoa-tiet.png) |


## Repository layout

- `groups/` holds one guide per tradition: cultural background, the
  full color palette with pigment or material origins, motif library,
  material and surface character, modern usage, pairings, colors to
  avoid, texture guidance, do's and don'ts, and an agent prompt guide.
- `tokens/` holds the machine-readable layer: `tokens.json` and
  `tokens.css` with every color, per-group W3C DTCG files and CSS in
  `tokens/groups/`, an `index.json` manifest, and a GIMP palette
  export, `vietnam-traditional.gpl`.
- `patterns/` holds real, reusable SVG pattern assets (lotus, water
  waves, cloud curls, a Dong Son drum sun emblem, a sawtooth border
  and a Lac bird), each documented in `patterns/README.md`.
- `examples/` holds worked pages that combine palette and pattern,
  including a gallery of every pattern asset.
- `assets/` holds the hero banner, one palette card per group and a
  labeled swatch sheet of all colors, `assets/swatches.svg`.
- `docs/USAGE.md` explains the formats and the labeling rule for
  approximate hex values.

## Use it as an AI agent skill

This repo ships a `SKILL.md`. Point your agent at it and ask for a design "in
Dong Ho colors" or "with lotus motifs and lacquer reds": the agent loads the
matching group file, reads the per-group DTCG tokens and CSS, checks each value's provenance status, and follows the do's and don'ts for modern usage.

Install directly from GitHub with the Skills CLI:

```bash
npx skills add daichunghy/vietnamese-traditional-colors-patterns
```

## Accuracy and cultural note

The repository now separates two confidence questions: whether a material or historical origin claim is supported, and whether the digital HEX value itself is verified. Museum and heritage sources support selected Dong Ho pigment materials, lacquer techniques, ceramic glaze families, textile history and Đông Sơn artefacts. They do not verify the palette's HEX values or every workshop recipe. All current HEX values remain `unverified` digital approximations; see `vn.origin_status` for documented, partially documented, interpretive and unverified material claims. Do not treat a color or material attribution as a definitive historical recipe. These traditions belong to Vietnamese cultural heritage; use them with respect, credit the tradition, and avoid sacred motifs in demeaning contexts.

## Data provenance

See [docs/PROVENANCE.md](docs/PROVENANCE.md) for the evidence model and [research/sources.json](research/sources.json) for the source registry, including each source's scope and limitations.

## Validation

Every push and pull request runs both validators in GitHub Actions
(see `.github/workflows/validate.yml`):

- `python3 scripts/validate.py` checks the group guides against the
  shared token files: palette tables, per-group token blocks,
  `tokens.json` and `tokens.css` must agree, every referenced image
  and link must exist, and no Markdown file may contain em dash or
  en dash characters.
- `python3 scripts/validate_tokens.py` checks the asset layer,
  including that pattern SVGs use only palette hexes and that
  examples reference files that exist.

Run both locally before opening a pull request.

## License

MIT for the documentation and tokens. The cultural heritage itself belongs to
its tradition and communities.
