# Which inherited differences could change the eye’s exposure?

> **Working note · open for review.** AI-assisted reanalysis of published aggregate associations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Ocular%20traits%20and%20projection). An independent check of the refraction test family would help resolve two flags.

**A longer eye can change a genetic study's measure of protrusion while leaving the front of the eye exactly where it was.** This matters for [simulations in which moving the eye forward can cancel the benefit of a projecting brow](ADVANCE.md). We need to know which part of the eye moved and which bone served as the reference.

## One face, three different genetic questions

A [2025 conference abstract, number 74, pp. 25–26](https://iges.memberclicks.net/assets/docs/2025Items/2025%20IGES%20Abstract%20Submissions-final.pdf#page=25) reports 48 genetic signals in a UK Biobank MRI study of 55,227 people. It highlights RARB. The measurement uses the back of the globe and a lateral rim estimate based on the cheekbone. The abstract describes a maximum distance. It supplies no paired upper rim and corneal measurements. Of the participants, 52,916 were classified as European. The summary mentions nominal results in other groups without the full estimates needed to compare them. This is preliminary evidence for an imaging trait.

A [separate association near UBE2O](PROFILE_BROW.md) concerns the visible profile. Neither result identifies the position of the arch relative to the cornea. Even if both associations were precisely estimated, their combination would still leave out eye length and the position of the upper rim relative to the side of the socket.

Take a simplified side view with forward positive. Let U and L be the upper and lateral rims, and A and P the front and back of the eye. In a common axis,

    upper rim lead = U − A = (U − L) + (L − P) − (A − P).

If the back of the eye moves back by one unit with everything else fixed, both the lateral-to-back distance and eye length rise by one. The lead stays unchanged. If the entire eye moves back one unit, the same lateral-to-back change gives one extra unit of lead. If only the front advances, lead falls with no change in the posterior measure. These are geometric examples. Actual imaging axes, maximum distances and optical axial lengths need not coincide exactly.

## What varies across samples?

I joined [Table 1 of the corneal curvature study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081241/) to [Supplementary Data 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7081241.1/42003_2020_802_MOESM5_ESM.xlsx). The study selected 41 markers in a combined analysis of 29,580 participants classified as European and 14,462 classified as Asian. These are broad study categories. Five markers lack one stratum estimate. For the other 36, the estimated effects on **corneal radius** agree in direction in 36 of 36 pairs.

| Requirement for both strata | Markers out of 36 |
|---|---:|
| Same sign | 36 |
| Both p below 0.05 | 34 |
| Both p below 0.05/41 | 24 |
| Both p below 0.00000005 | 2 |

These comparisons reuse the discovery samples. Selection on the combined effect can itself favour agreement. The changing count illustrates how much using a threshold can obscure. The table gives no evidence that the underlying effects are identical, that mean anatomy differs between populations or that one population faced more fighting.

In the 10,851-person axial length analysis, **12 of 41** pass a 1% Benjamini–Hochberg correction. All 12 have the same effect direction for length and corneal radius. For example, the reported T versus C coefficient for rs11204213 near RBP3 is +0.267 mm for axial length (standard error 0.0742). The corresponding T versus C estimate for rs4074961 near RSPO1 is +0.0821 mm (0.0112). These are associations in the study, not predicted shifts of the cornea relative to the brow. The gene labels name candidate regions. No causal variant, adaptive history or overlap with the MRI signals is established here.

This gives a concrete rival to a fighting explanation for inherited variation near the eye. Changes in length and optical curvature can accompany one another during growth. A developmental change could affect the apparent position of the eye without altering exposure at all. Conversely, a local change to the upper rim might improve protection without registering in the MRI trait. A population could experience both histories at once.

## An unresolved difference in the refraction labels

The workbook has 41 marker rows, one with an empty identifier cell. Chromosome 6, position 22064639, CASC15 and T/C link it uniquely to rs9366426 in Table 1. I matched every row by chromosome, position and allele order and checked every populated identifier.

Using the stored p values for spherical equivalent in 95,505 UK Biobank participants, the same 1% procedure gives **13** positives against **15** flags. Ranks 14 and 15, rs10663094 and rs1548942, have p = 0.0038 and 0.0040, above 0.003415 and 0.003659 respectively. Rank 16 also fails and all later values exceed 0.01. Pooling both traits as 82 tests again gives 12 axial and 13 refraction positives. The intended family or underlying analysis version may differ. I would check the original output before calling this an error.

One of those two markers, rs1548942, also passes for length. Thus the number of length associations without a refraction flag moves from eight to nine under this recalculation. Failure to pass a threshold cannot establish absence of an optical effect. The 12 length associations remain unchanged.

## What would connect this to political history?

The useful comparison would measure the upper rim, lateral rim, front and back of the globe in the same coordinate system alongside the forehead projection. Then ask which inherited differences actually change the order of contact on the paths that matter. Even a demonstrated effect on protection would leave open whether the consequential contacts were public fights, assaults, falls or accidents. The route from [status competition](ESTEEM.md) to facial evolution depends on which risks affected survival and reproduction.

## Reproduce

From this directory with curl, uv and Lean installed, run

~~~sh
set -eu
uv run --python 3.13 --with openpyxl==3.1.5 python axis.py > /tmp/axis.out
diff -u axis.txt /tmp/axis.out
uv run --python 3.13 --with openpyxl==3.1.5 python -m unittest test_axis
lean +leanprover/lean4:v4.36.0 Axis.lean
~~~

[Source](axis.py) · [aggregate results](axis.txt) · [tests](test_axis.py) · [Lean](Axis.lean). The code checks both source digests and recalculates the study table comparisons. The conference abstract is read separately. Lean checks the signed distance identity and refraction rank arithmetic given the tabulated inputs. No individual genotypes or scans are used.
