# Contributing

Contributions that improve source quality, historical accuracy and practical
reuse are welcome.

## Submit a palette without coding

Designers and researchers can submit one UTF-8 CSV with a source,
credit, color values and rights statement. Follow the bilingual
[palette contribution guide](contributions/README.md). You do not need
to edit token files or generate assets. The checker creates independent
previews and CI checks proposed CSV files. Maintainers review and integrate
the proposal into the curated archive separately.

## Ground rules

1. **Cite each changed attribution.** Add a direct URL to a museum,
   heritage institution, academic publication, craft organization, or
   other credible source. Include page numbers or section names when useful.
2. **Separate evidence from interpretation.** Use `official` only for
   primary or institutional documentation, `observed` for a directly
   observed artefact or collection item, and `approximate` for a digital
   value reconstructed from a cited source. Existing entries without
   adequate evidence remain `unverified`.
3. **Record material uncertainty.** Pigments, glazes, dyes and techniques
   can vary by workshop, region and period. Document variants instead of
   forcing one recipe into a universal claim.
4. **One tradition group per pull request.** Work within one file under
   `groups/` and update its matching per-group token JSON and CSS.
5. **Preserve cultural context.** Do not relabel motifs from other traditions
   as Vietnamese, and do not present contemporary stylizations as authentic
   historical artefacts.
6. Keep Vietnamese names fully diacritized.

## Adding or correcting a group

- Follow the structure of an existing file in `groups/`.
- Add source URLs and the confidence status to each affected token's
  `$extensions.vn.source` and `$extensions.vn.source_urls`.
- Keep `vn.name_vi`, `vn.name_en`, `vn.origin`, and `vn.family`
  where applicable.
- Update the matching CSS file, palette card, `tokens/index.json`,
  swatch sheet, GIMP palette and relevant examples when colors change.
- Run both validators before opening a pull request.

## Review expectations

A reviewer must be able to open the cited source and understand which
claim it supports. A source for a broad topic is not enough to verify a
specific pigment, recipe, motif date or hex value. Unsupported claims
must remain marked `unverified`.
