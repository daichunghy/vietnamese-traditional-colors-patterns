# Contributing

Thanks for helping document Vietnamese traditional colors and patterns accurately.

## Ground rules

1. **Cite a source for every value.** A hex code, font name or rule needs a
   link to an official guideline, brand page or press asset. Unsourced values
   are marked "approximate" or rejected.
2. **One tradition group per pull request**, following the structure of an existing
   file in `groups/` (9 sections: overview, colors and roles, typography,
   imagery, components, layout, do's and don'ts, agent prompt guide, sources).
3. **Regenerate tokens** after changing colors: `tokens/tokens.json` and
   `tokens/tokens.css` must match the group files, and a palette card must
   exist at `assets/palettes/<slug>.png`.
4. **No official logos.** Never commit logo files or traced artwork. Leave a
   labeled placeholder where a logo belongs.
5. Keep Vietnamese names fully diacritized.

## Adding a new brand

- Create `groups/<slug>.md` from the template in an existing file.
- Add the palette card image, the tokens entries and a row in the README
  brand index and palette gallery.
- Note in the PR where each value came from.
