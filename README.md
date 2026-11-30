# Vietnamese Traditional Colors and Patterns

![Banner](assets/hero.png)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Groups](https://img.shields.io/badge/groups-5-blue)
![Format](https://img.shields.io/badge/format-Markdown%20%2B%20JSON%20%2B%20CSS-green)
![For](https://img.shields.io/badge/for-AI%20design%20agents-purple)

A curated, machine-readable reference of Vietnam's traditional color palettes
and motifs, packaged as a **skill for AI design agents**: Dong Ho folk
paintings, lacquerware, Bat Trang and other Vietnamese ceramics, silk and the
ao dai, and the classic motif library (bronze drum, lotus, lac bird, water
waves, clouds). Every group documents its colors with pigment or material
origins, its characteristic patterns, and how to use them respectfully in
modern design.

## Groups

| # | Group | File |
|---|---|---|
| 1 | Dong Ho folk paintings | [dong-ho](groups/dong-ho.md) |
| 2 | Lacquerware (son mai) | [son-mai](groups/son-mai.md) |
| 3 | Ceramics: Bat Trang and other Vietnamese lines | [gom](groups/gom.md) |
| 4 | Silk and ao dai | [lua-ao-dai](groups/lua-ao-dai.md) |
| 5 | Traditional motifs | [hoa-tiet](groups/hoa-tiet.md) |

## Palette gallery

| Dong Ho | Son Mai | Ceramics |
|---|---|---|
| ![Dong Ho palette](assets/palettes/dong-ho.png) | ![Son Mai palette](assets/palettes/son-mai.png) | ![Ceramics palette](assets/palettes/gom.png) |

| Silk and Ao Dai | Traditional Motifs |
|---|---|
| ![Silk and Ao Dai palette](assets/palettes/lua-ao-dai.png) | ![Traditional Motifs palette](assets/palettes/hoa-tiet.png) |


## Use it as an AI agent skill

This repo ships a `SKILL.md`. Point your agent at it and ask for a design "in
Dong Ho colors" or "with lotus motifs and lacquer reds": the agent loads the
matching group file, takes exact values from `tokens/tokens.json` or
`tokens/tokens.css`, and follows the do's and don'ts for modern usage.

## Accuracy and cultural note

Traditional colors come from natural pigments and materials (son stone red,
hoe flower yellow, indigo leaf blue, bamboo charcoal black, diep shell white;
lacquer, gold and silver leaf; ceramic glazes; silk dyes). Hex values here are
careful digital approximations of those materials, reconstructed from public
references, and are labeled as such. These palettes belong to Vietnamese
cultural heritage; use them with respect, credit the tradition, and avoid
sacred motifs in demeaning contexts.

## License

MIT for the documentation and tokens. The cultural heritage itself belongs to
its tradition and communities.
