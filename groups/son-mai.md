# Vietnamese Lacquerware (Sơn Mài)

> Luxurious, contemplative, and refined. Vietnamese lacquer expresses patience, craftsmanship, and the beauty of slow, layered making.

## 1. Cultural background

Vietnamese lacquer (sơn mài) uses the sap of the lacquer tree (cây sơn, Rhus succedanea). It developed as both a functional craft and a fine art, particularly in the 20th century, when artists combined traditional lacquer techniques with modern painting.

> **Research status:** Palette hexes and pigment or material-origin descriptions in this guide are working references. Material/process notes are now linked to museum and heritage sources. Exact pigment recipes and all HEX values remain unverified. See [docs/PROVENANCE.md](../docs/PROVENANCE.md) and [the source registry](../research/sources.json).

## 2. Core color palette

Lacquer colors are especially hard to approximate in hex. The depth comes from multiple translucent layers, polishing, and the way light interacts with the surface. Gold and silver are metallic and change with light; eggshell white is a material, not a flat color.

| Vietnamese name | English name | Hex | Natural pigment / material |
|---|---|---|---|
| Đen | Black | `#1B1713` | Natural black lacquer (sơn then) |
| Đỏ son | Vermilion Red | `#A62B24` | Natural red pigments mixed into lacquer; the cited source does not name one universal pigment |
| Đỏ cánh gián | Cockroach-Wing Brown / Deep Reddish Brown | `#6E2A1E` | Cánh gián brown lacquer tone; a warm brown produced by working lacquer |
| Vàng | Gold | `#C9A227` | Gold leaf and gold powder |
| Vàng đồng | Bronze Gold | `#A67C37` | Digital interpretation of metallic gold/silver effects; not a documented historical pigment recipe |
| Bạc | Silver | `#C0C0C0` | Silver leaf and silver powder |
| Trắng vỏ trứng | Eggshell White | `#EDE6D6` | Crushed duck eggshell inlay |
| Xanh lá | Green | `#2F5D3A` | Contemporary colored lacquer pigment; exact historical recipe not established |
| Xanh dương | Blue | `#2E4A6B` | Contemporary colored lacquer pigment; exact historical recipe not established |
| Nâu | Brown | `#5C3A28` | Natural lacquer tones and wood |

![Son mai palette](../assets/palettes/son-mai.png)

## 3. Characteristic patterns and motifs

| Motif | Vietnamese name | Visual character | Cultural association |
|---|---|---|---|
| Lotus | Hoa sen | Layered petals, buds, broad leaves | Purity and spiritual refinement |
| Dragon | Rồng | Serpentine bodies, scales, claws, cloud-like movement | Imperial power and auspiciousness |
| Phoenix | Chim phượng | Stylized birds with long, flowing feathers | Nobility and harmony |
| Clouds | Mây | Spiralling, curling cloud forms | Celestial and auspicious imagery |
| Landscapes | Phong cảnh | Layered mountains, rivers, trees, villages | Harmony between humans and nature |
| Village scenes | Cảnh làng quê | Rural life, water buffaloes, rice fields | Everyday Vietnamese life |
| Abstract / geometric | Họa tiết trừu tượng | Repeated geometric forms, lines, textured areas | Modern lacquer painting |
| Mother-of-pearl inlay | Khảm trai | Iridescent shell inlay in floral and figurative designs | Luxury and craftsmanship |
| Eggshell crackle | Vỏ trứng rạn | Fine, irregular cracks in eggshell inlay | Textural richness and age |

## 4. Material and surface character

- **Base:** Wood, bamboo, or composite panels, coated with multiple layers of lacquer.
- **Technique:** Layers are applied, dried, polished, and sometimes sanded back to reveal underlying colors. Gold leaf, silver leaf, eggshell, and mother-of-pearl are inlaid between layers.
- **Surface feel:** Smooth, hard, glossy when polished, with visible depth. Colors appear to float beneath the top layer.
- **Texture:** Mirror-like polish, subtle crackle, metallic shimmer, tactile inlaid shell.
- **Color behaviour:** Deep, saturated, layered. Black is warm, not flat. Red appears to glow from within.

## 5. Modern design applications

| Application | Recommended use | Design direction |
|---|---|---|
| Web and UI | Black, deep red, and gold as a premium palette for hero sections and branding | Dark backgrounds, gold accents, generous whitespace, restrained motifs. Do not cover the whole interface in lacquer texture |
| Print | Luxury packaging, book covers, invitations | Deep black backgrounds, gold foil, eggshell-white details. Spot UV or foil to suggest depth |
| Interior | Lacquer panels, furniture, decorative objects as focal points | Black lacquer with wood, stone, brass. One feature wall or a set of panels, not every surface |
| Fashion | Lacquer colors and mother-of-pearl effects in accessories and evening wear | Black and deep red garments with gold or shell accents. Avoid literal lacquer textures on fabric |

**Harmonious pairings:** Black + Gold (luxury branding); Vermilion Red + Eggshell White (ceremonial design); Deep Reddish Brown + Bronze Gold (interior accents); Black + Vermilion Red + Gold (heritage identities); Green + Silver (contemporary lacquer-inspired design).

**Colors to avoid:** bright flat red `#FF0000` as a substitute for lacquer red; gold as a large background (accent only); black lacquer with neon colors or pastel gradients; pure white for eggshell inlay (it is warm and slightly irregular).

**Texture and finish:** polished lacquer as deep gloss with layered depth; gold leaf metallic and slightly irregular, not flat yellow; eggshell inlay as fine crackle in warm white; mother-of-pearl iridescent and sparing; matte black deep and warm. For digital design, suggest depth with subtle layering and soft highlights, not heavy drop shadows or 3D effects.

## 6. Do's and don'ts

**Do**

1. Respect the slow, layered nature of lacquer. Use depth, restraint, and high-quality materials in modern interpretations.
2. Distinguish between black lacquer, red lacquer, and gold-leaf work. They are different techniques with different visual effects.
3. Use lacquer motifs, lotus, landscapes, village scenes, with their cultural meanings in mind.

**Don't**

1. Don't imitate lacquer with a simple black-and-gold gradient. That erases the material depth that defines sơn mài.
2. Don't use lacquer imagery as generic "Asian luxury" decoration without identifying it as Vietnamese.
3. Don't overload a design with gold, shell, and red at once. Lacquer works through contrast and negative space.

## 7. Agent prompt guide

When generating a design in the sơn mài tradition: build on deep warm black `#1B1713`, layer vermilion red `#A62B24` so it appears to glow from beneath the surface, use gold `#C9A227` only as a selective accent, keep generous negative space, and suggest depth through translucent layering and soft highlights. Never flatten it into a black-and-gold gradient. Load `tokens/tokens.css` for exact values.

## 8. Tokens

```css
:root {
  --son-mai-den: #1B1713;
  --son-mai-do-son: #A62B24;
  --son-mai-do-canh-gian: #6E2A1E;
  --son-mai-vang: #C9A227;
  --son-mai-vang-dong: #A67C37;
  --son-mai-bac: #C0C0C0;
  --son-mai-trang-vo-trung: #EDE6D6;
  --son-mai-xanh-la: #2F5D3A;
  --son-mai-xanh-duong: #2E4A6B;
  --son-mai-nau: #5C3A28;
}
```


## 9. Research sources and limitations

- [National Gallery Singapore: Vietnamese Lacquer Painting - Between Materiality and History](https://www.nationalgallery.sg/sg/en/learn-about-art/magazine/vietnamese-lacquer-painting-between-materiality-and-history.html) documents sơn ta, black lacquer, cánh gián brown, natural red pigment families, shell and eggshell inlay, metal leaf, layering, sanding and polishing. It does not identify cinnabar as a universal red pigment.
- [UNESCO ICHCAP: Traditional Lacquerware Villages of Vietnam](https://ichcourier.unesco-ichcap.org/board.es?act=view&b_list=12&bid=A102&list_no=304&mid=a10101000000) provides additional craft-material and village context.

The palette is a digital design reference. Metallic leaf, shell inlay and layered lacquer cannot be represented faithfully by a single HEX value. All HEX values remain unverified approximations; green and blue swatches are not presented as fixed historical recipes.
