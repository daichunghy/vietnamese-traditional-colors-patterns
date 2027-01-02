# Changelog

## Unreleased

- Converted all 69 per-group color tokens to DTCG Format Module 2025.10 sRGB value objects and added per-token provenance status and source URL fields.
- Strengthened token validation for DTCG color values, provenance, CSS parity, legacy palette parity, SVG patterns and examples.
- Corrected the contributor guide and documented that current pigment/material attributions remain unverified until item-level sources are attached.
- Aligned the Dong Ho guide and example with the documented hoa hòe and red pigment materials; clarified the unverified earth-yellow reference and printing order without changing palette values or token IDs.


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
