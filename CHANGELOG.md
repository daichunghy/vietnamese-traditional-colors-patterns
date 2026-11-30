# Changelog

## 1.2.0 - 2026-11-30

- GitHub Actions validation: `.github/workflows/validate.yml` runs
  `scripts/validate.py` and `scripts/validate_tokens.py` on every
  push to main and every pull request, with a status badge in the
  README.
- README gains a repository layout section covering the group
  guides, the token layer, the SVG pattern assets and the examples,
  plus a validation section.

## 1.1.0 - 2026-11-30

- Real pattern assets in `patterns/`: seamless SVG tiles for lotus,
  water waves and stylized cloud curls, a Dong Son drum sun emblem, a
  sawtooth border strip and a stylized Lac bird, each documented with
  its motif family, palette and cultural usage rules in
  `patterns/README.md`. Before this release the motifs existed only as
  prose descriptions.
- Per-group token files: `tokens/groups/<group>.json` in W3C DTCG
  format carrying every color's Vietnamese name, English name and
  pigment or material origin (previously only in Markdown tables), plus
  `tokens/groups/<group>.css` per group.
- Palette exports: `tokens/vietnam-traditional.gpl` (GIMP palette) and
  `assets/swatches.svg` (labeled swatch sheet of all colors).
- `tokens/index.json` manifest. It also corrects the color count: the
  files contain 69 colors (hoa-tiet has 30), not 67 as older summaries
  said.
- Worked examples that apply palette plus pattern together:
  `examples/son-mai-lotus-page.html` and
  `examples/gom-waves-page.html`, plus `examples/patterns-gallery.html`
  showing every pattern asset.
- `scripts/validate_tokens.py` validates the asset layer, including
  that pattern SVGs use only palette hexes and examples reference files
  that exist. SKILL.md rewritten as a step-by-step consumption contract.

## 1.0.0 - 2026-11-30

- Initial release: 5 tradition groups (Dong Ho, son mai lacquerware, ceramics,
  silk and ao dai, traditional motifs) with palettes, pigment and material
  origins, motif libraries, and modern usage guidance.
- SKILL.md agent skill definition, design tokens in JSON and CSS formats,
  palette card images for every group.
