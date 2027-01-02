# Which assumption changes the direction of the oldest genetic gradient?

> **Working reanalysis · open for review.** AI-assisted comparison of public genetic summaries. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Oldest%20gradient%20correction). Matched-site estimates and their joint uncertainties would help most.

[How secure is the Goyet–Tianyuan connection?](GOYET.md)

**Two assumptions give opposite answers for the same six European groups. Each answer survives removing any single group.** In [the earlier comparison](HUBHOLDOUT.md), corrected allele sharing with Kostenki14 decreased with distance from the Iranian uplands in the oldest band. The uncorrected relationship is nearly flat. Assigning zero Basal Eurasian ancestry to these groups while recalculating the eastern contribution gives a positive relationship.

Neither analysis samples a population near the proposed Southwest Asian hub during its proposed lifetime. The six group means span 29,800–35,208 years ago. A later network around the Gulf could have transmitted ancestry or technology even if the earlier European pattern were flat. These results weaken the case for using that European pattern to decide between histories.

## Follow the adjustment

[Vallini et al.](https://doi.org/10.1038/s41467-024-46161-7) estimate the contribution of an early diverging lineage, called Basal Eurasian, from reduced sharing with Ust’-Ishim. They then use sharing with Tianyuan to estimate an eastern contribution. KB estimates what the remaining western component would share with Kostenki14. A positive relationship with distance fits their proposed expansion gradient.

We repeated the two adjustments in that order. The table gives slopes in units of 0.0001 of the sharing score per 1,000 modelled route kilometres from our [upland comparison point](HUBPOWER.md). Group membership stays fixed.

| Mean ages in millennia | Groups | Unadjusted | After basal step | Both steps |
|---|---:|---:|---:|---:|
| Through 5 | 26 | +52.08 | +15.67 | +28.52 |
| Over 5 through 10 | 17 | +72.68 | +45.10 | +54.39 |
| Over 10 through 20 | 5 | +84.50 | +43.15 | +57.12 |
| Over 20 | 6 | −0.66 | −48.63 | −40.50 |

In the oldest band, Bacho Kiro alone contributes −26.38 to the change at the first step. Goyet contributes +44.89 at the second, largely offset by other groups. Each contribution is the group's score increment times its centred distance divided by the sum of squared centred distances, scaled as above. Changing the first adjustment also changes the second.

## How much variation in basal ancestry matters?

We multiplied each of the six fitted basal proportions by a common factor and refitted the eastern contribution. The published proportions range from zero to about 6%. We held the raw measurements and reference choices fixed. All six clear the 75% western component cutoff at all five settings.

| Fraction of fitted basal contribution retained | Upland correlation | Hormuz correlation |
|---|---:|---:|
| None | +.543 | +.494 |
| One quarter | +.375 | +.321 |
| Half | +.153 | +.097 |
| Three quarters | −.146 | −.200 |
| All | −.427 | −.473 |

At zero, single omissions give upland correlations from +.279 to +.919. At the published setting they give −.592 to −.387. The five factors are sensitivity choices with no probability attached. The full model uses information the zero scenario discards. If the differences in sharing reflect genuine differences in basal ancestry, correcting them could improve the reconstruction.

We also gave all six the same basal percentage from zero through six in one-point steps. Every fixed-panel upland slope was positive. Reapplying the cutoff left only two groups at six percent. The contrast is especially sensitive to **which groups receive larger adjustments**.

## Does earlier work justify assuming zero?

[Fu et al., supplement section 8, especially Table S8.5 on p. 62](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf#page=62) argued against detectable Basal Eurasian ancestry in pre-Neolithic Europeans. This motivates our zero scenario. The two studies use partly overlapping samples, different groupings and different statistics.

We checked the two printed 12 by 12 matrices for antisymmetry and counted each pair once. Leaving out the early farmer Stuttgart gives 55 pairs per reference. None reaches |Z| ≥ 3 with Oase1. **Six do with Ust’-Ishim**, including one printed as exactly 3.0. Four involve Goyet, including the comparison with the central European Věstonice cluster at Z = 3.9. The corresponding Stuttgart comparisons reach the threshold in five of eleven and ten of eleven cases respectively.

The supplement's general statement that all earlier pairs are consistent with zero needs qualification for Ust’-Ishim. These are dependent comparisons with rounded values, and this threshold does not adjust for multiple testing. The specific Ust’-Ishim comparisons of Kostenki14 with Loschbour, La Braña and the Mal’ta cluster remain below it. A difference in affinity need not come from basal ancestry. Equal contributions to both members could also escape a relative test.

## Can the baseline be reproduced?

The [archived marker lists](https://github.com/leovallini/ValliniHub2024/tree/98e25c0065328907dbbd1ed0d4bcaeca3ac3e597) contain 833,070 retained sites. Of those, 328,826 occur on the Ust’-Ishim derived list. We find 146,731 of these on the Kostenki14 list and 119,534 on the Tianyuan list.

The 104 positive basal fractions in the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) imply a common baseline of .479136723182 using the [published model](HUBBASAL.md). Suppose the two intersections give the matching counts, with one binary call per usable reference site. Allow each denominator to range from its matching count through 328,826. Exactly one pair makes their average agree within 10⁻¹².

| Reference | Conditional ratio | Sharing |
|---|---:|---:|
| Kostenki14 | 146,731 / 306,131 | .479308 |
| Tianyuan | 119,534 / 249,567 | .478966 |

The average reproduces all 111 reported basal fractions, western fractions and KB scores to within 10⁻¹⁰. The target came from the outputs. This verifies internal consistency conditional on the counting model. Using either reference alone still gives a negative oldest slope. The tiny difference between them cannot explain the reversal.

For the five single-person groups, the Ust’-Ishim scores each admit one binary count ratio within 10⁻¹⁵ under the same denominator cap. At Muierii this gives 156,139 matches in 328,627 calls. Even assigning all 199 remaining sites as matches yields only .475443, below the baseline. For the other four, the widest possible completion intervals include the baseline. Sunghir pools four people and we skip this binary calculation. Actual missingness, genotype coding and filtering require the original call masks. No missing calls were imputed into the slope analysis.

## Reproduce

Run `sh replay_hubadjust.sh` here with curl, uv and Lean via elan. The [code](hubadjust.py) checks the source hashes directly or through the [existing reader](oahub.py). It uses Supplementary Data 2, 3, 10 and 11, the reference lists, the retained site list and Fu's supplement. [Numerical report](hubadjust.txt) · [tests](test_hubadjust.py) · [replay](replay_hubadjust.sh). [Lean](HubAdjust.lean) checks the mean bracket and Muierii completion bound. The integer search and empirical interpretation remain outside those proofs.

[The Satsurblia sediment comparison](SATBASAL.md) checks whether the reported standardized scores for four early Eurasian contrasts follow from the listed uncertainties.
