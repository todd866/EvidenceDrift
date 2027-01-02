# Which prostate cancers would a second biopsy find?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBIOPSYGRID.md). Please use public evidence only.

[Ahdoot et al.](https://doi.org/10.1056/NEJMoa1910038) published the table needed to answer this question. Among 2,103 men with MRI-visible lesions who underwent both methods, systematic biopsy found grade group 3 or higher in 41 men whose targeted biopsy fell below that threshold. What if systematic sampling had been restricted to men whose targeted biopsy found **no cancer at all**?

[Figure 3](https://www.mdc-berlin.de/system/files/document/cjc%202020.03.11.pdf#page=22) gives the answer. **Nine of the 41** had no cancer detected by targeted biopsy. Eight had grade group 1 and 24 had grade group 2. Under a retrospective rule using the same observed biopsy findings, sampling only the 1,019 targeted negatives would capture 9 of those 41 additional results and leave 32 below the threshold. Extending eligibility through grade group 1 would capture 17. This is a replay of classifications. Both methods were used in the same setting, so the study does not establish what a staged biopsy pathway would achieve.

## A test of what an evidence summary preserves

Rows in the original table are targeted biopsy grades and columns are systematic grades. At each cutoff, count who reached it on only one method.

| Grade group at least | Targeted | Systematic | Targeted only | Systematic only | Either |
|---|---:|---:|---:|---:|---:|
| 1 | 1,084 | 1,104 | 208 | 228 | 1,312 |
| 2 | 795 | 650 | 268 | 123 | 918 |
| 3 | 425 | 291 | 175 | 41 | 466 |
| 4 | 317 | 218 | 124 | 25 | 342 |
| 5 | 102 | 81 | 33 | 12 | 114 |

At a common cutoff the either-method count minus the targeted count recovers the systematic-only count exactly. Even all five such comparisons together lose the answer when the **trigger** for a second test and the **outcome** sought from it have different thresholds.

To measure that loss, keep both complete grade distributions, the distribution of the higher grade, all six exact agreement cells and both directional disagreement totals. These constraints preserve every entry in the table above. Two synthetic 6 × 6 tables satisfying all of them put **zero or all 41** additional high-grade results in targeted negatives. The original table puts nine there.

The 26 constraints have rank 21 on 36 cell counts. Nonnegativity and integer counts could in principle reduce the remaining freedom. The [numerical check](trio.py) finds feasible integer tables with 15 linearly independent differences from the observed table, using rational elimination to verify rank. Thus the convex hull of compatible tables has affine dimension exactly 15. This measures information lost by this particular summary, not the dimensionality of cancer biology.

The [Lean proof](BiopsyGrid.lean) checks both extreme tables against the transcription, verifies the observed and extreme counts, and proves the common-cutoff identity and arithmetic upper bound. The rank calculation is separate. Source transcription is manual, with file hashes and printed margin checks. Verified with Lean 4.36.0.

## What should travel with the evidence?

For a single grade cutoff, keeping all three counts above suffices for paired classification. For arbitrary pairs of thresholds, retain the aggregated grade-by-grade table. The [bladder cancer example](PAIREDVOTE.md) illustrates the loss when even the paired overlap is unavailable.

The cohort was selected for MRI-visible lesions and 79.3% had a prior biopsy. Only 404 underwent prostatectomy at the study institution. A grade seen on one biopsy is not an independent reference standard for the other. These counts cannot establish survival benefit, quantify harms of repeat sampling or determine a clinical policy.
