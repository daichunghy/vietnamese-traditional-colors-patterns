---
name: vietnamese-traditional-colors-patterns
description: Use when an AI design agent needs authentic Vietnamese traditional colors or motifs: Dong Ho folk painting palettes, lacquerware (son mai), Bat Trang and other ceramics, silk and ao dai colors and patterns, and classic motifs (bronze drum, lotus, lac bird, water waves, clouds). Provides measured hex palettes with pigment origins, design tokens (JSON and CSS), real SVG pattern assets, palette exports, and modern usage guidance with do's and don'ts.
---

# Vietnamese Traditional Colors and Patterns

Two layers:

- **Prose layer**: `groups/<group>.md` for the five traditions (dong-ho,
  son-mai, gom, lua-ao-dai, hoa-tiet), with cultural background, named
  color tables with pigment or material origins, motif libraries, and
  modern usage do's and don'ts. This is the source of truth for meaning.
- **Asset layer** (v1.1.0): `tokens/groups/<group>.json` (W3C DTCG tokens
  carrying every color's Vietnamese name, English name and origin),
  `tokens/groups/<group>.css`, `tokens/index.json` (manifest, 69 colors),
  `tokens/vietnam-traditional.gpl` (GIMP palette), `assets/swatches.svg`
  (labeled swatch sheet), and `patterns/` with real SVG motif assets.
  The legacy `tokens/tokens.json` and `tokens/tokens.css` (slug to hex,
  all groups in one file) remain for compatibility.

## Workflow (follow in order)

1. **Identify the tradition** the user asked for and open
   `groups/<group>.md`. If they named a motif (lotus, waves, clouds,
   bronze drum, Lac bird), the group is `hoa-tiet`.
2. **Take exact values from the asset layer.** Colors with their names
   and origins: `tokens/groups/<group>.json`. CSS variables:
   `tokens/groups/<group>.css`. Never retype hex values from memory, and
   never present a color without its name when the design is about the
   tradition: the name and the pigment origin are the content.
3. **Place patterns from `patterns/`, do not redraw them from the prose
   descriptions.** Tiles (`lotus-tile.svg`, `waves-tile.svg`,
   `clouds-tile.svg`) repeat seamlessly as images or CSS backgrounds;
   `dongson-sun.svg`, `lac-bird.svg` and `sawtooth-border.svg` are
   emblem, motif and border assets. Read `patterns/README.md` for which
   is which and for the cultural rules attached to each.
4. **Follow the group's material character and do's and don'ts** in
   `groups/<group>.md`: Dong Ho is flat natural pigment on shell-white
   diep paper; lacquer is deep, glossy and layered; ceramics are glaze
   colors on clay; silk colors are luminous dyes.
5. **Check a worked example.** `examples/patterns-gallery.html` shows
   every pattern asset; `examples/son-mai-lotus-page.html` and
   `examples/gom-waves-page.html` show a palette and a pattern applied
   together, using only this repo's files.

## Rules

- Never mix palettes from different traditions in one design unless the
  user explicitly asks for a fusion, and then say so.
- One motif family leads; at most one complementary family joins. Never
  blend families into a generic "Asian ornament", and never label
  Japanese seigaiha or Chinese cloud and wave motifs as Vietnamese.
- Sacred or ceremonial motifs (bronze drum patterns, altar lacquer) must
  not be used in demeaning or purely decorative throwaway contexts.
- Label generated work as inspired by the tradition, not as authentic
  craft or an archaeological reproduction. The Lac bird's precise
  zoological identity is debated; keep the historical name and the
  uncertainty.
- Hex values are careful digital approximations of natural pigments and
  materials, as documented in the group files. Say so when it matters.
