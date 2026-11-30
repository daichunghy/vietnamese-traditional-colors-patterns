# Data provenance and confidence

This repository is an independent working reference. It does not claim
to be a definitive catalogue of historical pigment recipes or material
attributions.

## Status values

Each color token records `$extensions.vn.source` and
`$extensions.vn.source_urls`.

| Status | Required evidence | How to present it |
|---|---|---|
| `official` | Primary or institutional documentation | A sourced attribution |
| `observed` | A cited museum collection, artefact or documented example | An observation tied to that item |
| `approximate` | A cited source and a stated sampling/reconstruction method | A digital estimate, not a measured historical pigment |
| `unverified` | No direct source URL yet | A working research lead only |

Statuses `official`, `observed`, and `approximate` require at least
one HTTP(S) source URL. Do not promote an entry based only on a second
file in this repository.

## Current limitation

The 69 palette entries currently have no item-level source URLs attached.
They are therefore marked `unverified`. Hex values are digital
approximations. Pigment, glaze, dye and material-origin descriptions
should be treated as candidate attributions until a credible source
supports the specific claim.

The Dong Ho palette currently records turmeric as its working yellow
attribution. That entry has not yet been source-verified in this
repository and should not be presented as a definitive historical recipe.
Other traditions may also vary by workshop, region, period and material.

## Contributor standard

Prefer museum catalogues, heritage institutions, academic publications,
craft organizations and primary documentation. Record the exact URL and,
where possible, the relevant page, section, collection item or publication
details. For hex estimates, describe which source image or artefact was
sampled and how the digital value was derived.
