# When raising a depression screening threshold appears to find more cases

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCUTMIX.md). Please use public evidence only.

An automated review comparing published PHQ-9 cutoffs could conclude that raising the threshold from 10 to 11 finds an extra case and avoids 18 false positives per 1,000 people. The same studies evaluated at every cutoff imply **seven more missed cases and 27 fewer false positives**. The example assumes 100 people meet interview criteria for major depression and 900 do not.

The underlying evidence comes from [Neupane et al., Table 1](https://doi.org/10.1002/mpr.1873). Their team used individual participant data to compare estimates restricted to thresholds each primary study reported with estimates using all thresholds in all included studies. We used their published meta-analytic estimates to test decision rules. We did not reanalyse individual records.

## How the impossible comparison arises

| PHQ-9 estimates | Studies | Participants | Sensitivity | Specificity | Missed cases per 1,000 | False positives per 1,000 |
|---|---:|---:|---:|---:|---:|---:|
| Reported, ≥10 | 26 | 10,593 | 82% | 86% | 18 | 126 |
| Reported, ≥11 | 15 | 5,292 | 83% | 88% | 17 | 108 |
| All, ≥10 | 30 | 11,773 | 83% | 85% | 17 | 135 |
| All, ≥11 | 30 | 11,773 | 76% | 88% | 24 | 108 |

For the same scored people and diagnosis, everyone reaching 11 also reaches 10. The first two estimates would require **minus one person scoring exactly 10 per 100 cases** if taken literally as one population. They come from different study mixes. This exposes an error in combining the estimates, without implying that any individual paper invented data.

The Edinburgh scale shows the same issue on the other side. Specificity drops from 98% at 16 to 91% at 17 in the reported subset, implying minus seven people scoring 16 per 100 noncases. Only three studies contribute at 16 and one at 17. The all-threshold estimates are 98% and 99% across 19 studies with 3,637 participants. Neither all-threshold series violates nesting at the displayed precision.

## Which threshold would an algorithm choose?

Assign one unit of loss to a false positive and w units to a missed case. We tested every PHQ-9 cutoff from 5 to 15 and Edinburgh cutoff from 5 to 18. The model assumes equal screening cost, 10% prevalence, no capacity constraint and no further outcome differences. These are illustrative choices.

| Loss per missed case | PHQ-9 reported → all | Edinburgh reported → all |
|---|---:|---:|
| 4 | 13 → 10 | 16 → 13 |
| 9 | 11 → 10 | 11 → 11 |

At w = 9 the two diagnostic groups carry equal total weight. The reported PHQ-9 estimates put cutoff 11 ahead of 10 by 27 units per 1,000. The all-threshold estimates put 10 ahead by 36. Rounding each rate by up to half a percentage point cannot reverse either pairwise preference. Sampling uncertainty could. The paper's Table 2 gives a 95% interval of 0.00 to 0.13 for the reported-minus-full sensitivity difference at 11. The table lacks the joint uncertainty needed for a confidence interval on the choice across thresholds.

Using the printed estimates, 11 wins outright from w above 63/13 to below 45/2 in the reported set. In the full set 10 wins outright from w above 27/7 to below 10. Merely forcing the two reported sensitivities to agree at 82.5% restores nesting but still selects 11 at w = 9. A smooth curve can retain the wrong comparison.

## What to preserve

An evidence system should retain which cohorts contributed at each cutoff, the reference interview, and whether each point was reported or reconstructed. A same-cohort comparison needs the score frequencies by diagnostic status or an equivalent set of nested counts. A monotonicity check can reject some invalid combinations. Passing it cannot establish comparability.

[Lean 4.34.1](CutMix.lean) checks nesting, incompatibility of the exact displayed case proportions and the two-cutoff loss inequalities for integer weights. The [calculation](cutmix.py) pins the numeric contents of [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8412225/#mpr1873-tbl-0001), checks all adjacent thresholds and derives the loss intervals by rational arithmetic. The study assessed selective reporting within available studies. It does not identify motives, resolve missing studies or establish that any health service adopted these rules.
