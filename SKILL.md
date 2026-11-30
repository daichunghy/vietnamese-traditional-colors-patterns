---
name: vietnamese-traditional-colors-patterns
description: Research-oriented reference for Vietnamese traditional color palettes and motifs. Use its digital approximations and SVG assets only with their provenance status and cultural limitations; do not present unverified attributions as settled historical facts.
---

# Vietnamese Traditional Colors and Patterns

This repository is an independent, research-oriented reference. It is not
a definitive catalogue of historical recipes or an official cultural
heritage standard.

## Layers

- **Research layer**: `groups/<group>.md` documents working palette entries,
  candidate pigment/material origins, motif families, surface character,
  modern applications and cultural-use guidance.
- **Token layer**: `tokens/groups/<group>.json` uses DTCG Format Module
  2025.10 color objects. Each token includes Vietnamese and English names,
  an origin note, a source status and source URLs.
- **Pattern assets**: `patterns/` contains reusable SVG tiles and motifs.
  Read `patterns/README.md` before placing ceremonial or historical motifs.
- **Exports**: per-group CSS, the GIMP palette, swatch sheet and examples.
  The legacy `tokens/tokens.json` and `tokens/tokens.css` remain for
  compatibility; prefer the per-group files for new work.

## Workflow

1. Identify the tradition and read `groups/<group>.md`.
2. Load values from `tokens/groups/<group>.json` or its matching CSS file.
   Do not retype hex values from memory.
3. Inspect `$extensions.vn.source` and `$extensions.vn.source_urls`:
   - `official`: supported by a primary or institutional source.
   - `observed`: directly observed in a cited collection or artefact.
   - `approximate`: digital reconstruction from a cited source.
   - `unverified`: no direct source URL is recorded; treat the attribution
     and color as a working reference, not a settled historical fact.
4. Read `patterns/README.md` for motif provenance and usage constraints.
   Place the provided SVG assets rather than redrawing them from memory.
5. Check the worked examples and preserve the tradition's material character.

## Rules

- Hex values are digital approximations, not measurements of historical
  pigments or materials.
- Do not present an unverified pigment, dye or material attribution as
  established fact. Record regional and workshop variations where known.
- Do not blend unrelated traditions into a generic "Asian" visual style.
- Treat ceremonial and archaeological motifs with care. Label new artwork
  as inspired by the tradition, not as an authentic artefact or reproduction.
- The precise zoological identity of the Lac bird is debated; preserve that
  uncertainty when discussing it.

## Groups

The five group slugs and their file paths are listed in `tokens/index.json`.
