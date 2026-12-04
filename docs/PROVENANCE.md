# Data provenance and confidence

This is an independent research reference, not an official catalogue of historical recipes, workshop standards or heritage specifications.

## Separate value evidence from origin evidence

A token can have a documented material association while its digital HEX remains an estimate. The repository separates:

- `vn.source`: confidence in the token value itself, especially the digital HEX.
- `vn.origin_status` and `vn.origin_source_ids`: evidence for the named material, pigment, glaze, textile or visual origin.
- `vn.group_source_ids`: sources supporting group-level historical and cultural context. They do not validate every token in that group.

## Digital value status

| Status | Meaning |
|---|---|
| `official` | A primary source publishes the exact value or specification. |
| `observed` | The value is sampled from a cited artefact using a documented method. |
| `approximate` | A cited source and repeatable reconstruction method support the estimate. |
| `unverified` | The HEX has not been sampled or verified against a documented source. |

All current palette HEX values remain `unverified` digital approximations. A museum article describing a pigment does not verify a HEX value.

## Material and historical claim status

| Status | Meaning |
|---|---|
| `documented` | The cited source directly supports the stated material, technique or historical claim. |
| `partially-documented` | The source supports the broad material or technique, but not the specific recipe, composition or color claim. |
| `interpretive` | A contemporary design interpretation inspired by a material, motif or natural subject; not a historical palette specification. |
| `unverified` | No source currently supports the specific origin claim. |

Sources live in [`research/sources.json`](../research/sources.json). Each record states what it supports and what it does not support. Token source IDs must resolve to that registry.

## Findings applied in this revision

- The Vietnam National Museum of History describes Đông Hồ yellow as coming from hoa hòe, green from copper corrosion and indigo leaves, red from sỏi son and gỗ vang, black from xoan wood or bamboo charcoal, and the điệp ground from crushed shell powder. The former turmeric and cinnabar claims were not supported by that source and have been removed.
- The museum source does not provide digital color measurements. Đông Hồ HEX values remain unverified.
- National Gallery Singapore documents Vietnamese lacquer's layered process, cánh gián brown, black lacquer, natural red pigment families, shell/eggshell inlay and metal leaf. It does not establish cinnabar as a universal red pigment or publish HEX values.
- Vietnam National Museum of History documents Bát Tràng glaze families and visual characteristics. Unsupported cobalt/iron-oxide formulas are no longer stated as settled facts.
- Motif and natural-subject palettes are design references, not historical color standards.

## Contributor rules

1. Cite the exact source that supports each factual claim.
2. Do not infer a chemical recipe from a color name or glaze family.
3. Do not assign a source to a HEX value unless it supports the value or documented sampling method.
4. Preserve regional, workshop, period and material variation.
5. Use `partially-documented`, `interpretive` or `unverified` when evidence is incomplete.
