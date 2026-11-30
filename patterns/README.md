# Pattern assets

Until v1.1.0 this repo described its motifs in prose only. These SVG
assets make the main motif families placeable: each file renders
standalone, and the tiles repeat seamlessly as CSS backgrounds.

| File | Motif family | Kind | Palette source |
|---|---|---|---|
| `lotus-tile.svg` | Lotus (hoa sen) | Seamless tile, 160px cell | hoa-tiet lotus family |
| `waves-tile.svg` | Water waves (sóng nước) | Seamless tile, 120x60px cell | gom cobalt and glaze white |
| `clouds-tile.svg` | Stylized clouds (mây cuộn) | Seamless tile, 140px cell | hoa-tiet cloud family |
| `dongson-sun.svg` | Dong Son drum sun | Emblem, not a tile | hoa-tiet Dong Son bronze family |
| `sawtooth-border.svg` | Sawtooth band (răng cưa) | Border strip, 40px cell | hoa-tiet Dong Son bronze family |
| `lac-bird.svg` | Lac bird (chim Lạc) | Motif, not a tile | hoa-tiet Lac bird family |

## How to use

As an image: `<img src="patterns/lotus-tile.svg" alt="Lotus pattern">`.

As a background (tiles and the border strip only):

```css
background-image: url("patterns/waves-tile.svg");
background-repeat: repeat;
```

The tiles carry their documented background color inside the pattern, so
they work without extra CSS. To recolor, edit the hex values in the SVG;
every hex used in these files comes from `tokens/groups/hoa-tiet.json` or
`tokens/groups/gom.json`, and the validator checks that.

## Cultural rules (from groups/hoa-tiet.md, binding for these assets)

- One motif family leads a design; at most one complementary family joins
  it. Never blend families into a generic "Asian ornament".
- The Dong Son sun and the Lac bird are ceremonial, archaeological motifs.
  Use them for cultural, editorial and heritage contexts, not as
  throwaway decoration, and never rearrange the drum's bands while
  claiming historical fidelity.
- These are contemporary stylizations. Label work as inspired by the
  tradition, not as an authentic artefact or reproduction. The precise
  zoological identity of the Lac bird is debated by researchers; keep the
  historical name and the uncertainty.
- Lotus also lives in everyday and Buddhist contexts; keep the layered
  petal structure recognizable and do not distort it into a generic
  flower when cultural representation is the goal.
- Wave patterns: do not label Japanese seigaiha or Chinese wave motifs as
  Vietnamese; this tile follows the geometric register described in
  groups/hoa-tiet.md section 5.
