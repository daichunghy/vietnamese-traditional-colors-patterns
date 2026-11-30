# Dong Ho Folk Paintings (Tranh Dân Gian Đông Hồ)

> Warm, joyful, humorous, and deeply rural. Dong Ho expresses the optimism, wit, and everyday life of the Vietnamese village.

## 1. Cultural background

Dong Ho is a traditional Vietnamese woodblock painting village in Thuận Thành, Bắc Ninh. The paintings were traditionally made for Tết (Lunar New Year) and depict rural life, animals, folk stories, and wishes for prosperity, fertility, and protection.

## 2. Core color palette

All hex values are modern digital approximations of natural pigments, not exact historical measurements. Natural pigments vary by source, preparation, ageing, and light.

| Vietnamese name | English name | Hex | Natural pigment / material |
|---|---|---|---|
| Đỏ son | Vermilion Red | `#B1272D` | Red earth / cinnabar-based red pigment, red ochre and mineral reds |
| Vàng nghệ | Turmeric Yellow | `#E3A72F` | Turmeric (củ nghệ) |
| Vàng đất | Earth Yellow / Ochre Yellow | `#C7952B` | Yellow ochre / earth pigment |
| Xanh lá cây | Leaf Green | `#4F7A3A` | Indigo mixed with yellow; green earth pigments |
| Xanh chàm | Indigo Blue | `#2D4E6B` | Indigo (cây chàm) |
| Đen | Black | `#1F1A17` | Burned bamboo leaves / soot-based black |
| Trắng điệp | Iridescent White | `#F2EAD8` | Ground oyster / scallop shell (vỏ điệp) mixed with sticky rice paste |

> **Research status:** The current palette records turmeric as the working yellow-source attribution. This entry has not yet been verified against an item-level source in this repository; treat it as a research lead, not a definitive historical recipe.

The most distinctive Dong Ho material is **trắng điệp**: the shell-based ground is not a flat white, but a warm, slightly pearlescent surface. Traditional paintings use a limited palette, usually 3 to 5 colors per image.

![Dong Ho palette](../assets/palettes/dong-ho.png)

## 3. Characteristic patterns and motifs

| Motif | Vietnamese name | Visual character | Cultural association |
|---|---|---|---|
| Pig | Lợn đàn | Plump, rounded pigs, often in a group, with bold outlines | Fertility, prosperity, abundance |
| Rooster | Gà trống | Upright rooster with a prominent comb and layered feathers | Protection, vigilance, good fortune |
| Mouse wedding | Đám cưới chuột | A procession of mice in human clothing, carrying gifts and instruments | Humour, satire, social commentary |
| Buffalo fighting | Chọi trâu | Two buffaloes facing each other in a dynamic pose | Strength, rural life, festive competition |
| Catching frogs | Bắt ếch | Figures catching frogs in a pond | Rural humour, everyday village life |
| Vinh Hoa (Glory) | Vinh Hoa | A child holding a rooster and a lotus flower | Honour, success, good fortune |
| Phú Quý (Wealth) | Phú Quý | A child holding a duck and lotus leaves | Wealth and prosperity |
| Flock of chickens | Đàn gà | Hens and chicks in a lively group | Family, fertility, domestic harmony |
| Lotus | Hoa sen | Stylized lotus flowers and leaves | Purity and spiritual refinement |
| Decorative borders | Họa tiết trang trí | Repeated floral, geometric, and cloud-like borders | Framing and festive decoration |

## 4. Material and surface character

- **Paper:** Dó paper (giấy dó), made from the bark of the dó tree. Thick, fibrous, absorbent, slightly rough.
- **Ground:** Ground shell powder mixed with sticky rice paste: a warm, subtly shimmering, matte surface.
- **Printing:** Woodblock printing with strong black outlines, then hand-applied color. Each color is printed from a separate block or brushed in.
- **Surface feel:** Matte, slightly textured, visible paper fibres, uneven color edges. Black outlines are bold and slightly irregular.
- **Color behaviour:** Flat and opaque, little blending or gradient. Graphic, direct, folk-like.

## 5. Modern design applications

| Application | Recommended use | Design direction |
|---|---|---|
| Web and UI | Dong Ho colors as accents on a warm, paper-like background | Flat, graphic layouts, bold outlines, generous whitespace, folk motifs as illustrations or icons. Avoid gradients and photorealistic textures |
| Print | Motifs for posters, packaging, book covers, greeting cards | Bold woodblock-style illustrations, flat color blocks, strong black outlines. Uncoated, slightly textured paper |
| Interior | Art prints, wall panels, textile patterns | Frame prints simply. Palette in cushions, ceramics, decorative screens. Keep motifs large and readable |
| Fashion | Simplified animal and floral motifs on T-shirts, scarves, accessories | Bold outlines, flat colors. One or two motifs per garment, not an all-over print |

**Harmonious pairings:** Vermilion Red + Iridescent White (festive posters, Tết packaging); Turmeric Yellow + Leaf Green (rural and food branding); Indigo Blue + Earth Yellow (heritage publications); Vermilion Red + Turmeric Yellow + Black (bold graphic identities); Leaf Green + Iridescent White (natural products, craft packaging).

**Colors to avoid:** neon reds, electric greens, fluorescent yellows (they destroy the earthy character); pure white `#FFFFFF` as the main background (use warm ivory or shell white); Dong Ho red with bright pink or purple; too many colors at once.

**Texture and finish:** dó paper texture (slightly rough, fibrous, warm) for print backgrounds; shell ground as a very low-opacity pearlescent overlay, never glitter; woodblock outlines bold and slightly irregular; flat color with no gradients; matte finish, avoid gloss.

## 6. Do's and don'ts

**Do**

1. Preserve the bold black outline and flat color structure. That is the defining visual grammar of Dong Ho.
2. Use motifs with their folk meanings intact, pigs for prosperity, roosters for protection, and label them correctly.
3. Keep compositions simple, warm, and humorous. Dong Ho is folk art, not formal court art.

**Don't**

1. Don't turn Dong Ho animals into cute, generic cartoon characters without acknowledging the source. Keep the woodblock character.
2. Don't mix Dong Ho motifs with unrelated East Asian folk styles and present the result as Vietnamese.
3. Don't use Dong Ho imagery for solemn, luxury, or minimalist branding without a clear reason. Its cultural feel is joyful and rural.

## 7. Agent prompt guide

When generating a design in the Dong Ho tradition: use the palette in this file on a warm shell-white ground `#F2EAD8`, draw every motif with bold, slightly irregular black outlines and flat opaque color, use at most 3 to 5 colors, keep the composition simple and humorous, and never add gradients, neon colors, or photorealistic shading. Load `tokens/tokens.css` for exact values.

## 8. Tokens

```css
:root {
  --dong-ho-do-son: #B1272D;
  --dong-ho-vang-nghe: #E3A72F;
  --dong-ho-vang-dat: #C7952B;
  --dong-ho-xanh-la: #4F7A3A;
  --dong-ho-xanh-cham: #2D4E6B;
  --dong-ho-den: #1F1A17;
  --dong-ho-trang-diep: #F2EAD8;
}
```
