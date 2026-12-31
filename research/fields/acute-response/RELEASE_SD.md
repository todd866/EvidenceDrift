# What happened to the three largest depression effects between releases?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRELEASE_SD.md). Please use public evidence only.

The three largest Hedges g estimates in [Metapsy 22.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/22.0.2) came from two trials. We checked them against [24.0.0](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.0) and [24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2). The [release dates](https://github.com/metapsy-project/data-depression-psyctr/releases) are October 2022 and August 2025 respectively.

| Outcome | 2022 g | Both 2025 files |
|---|---:|---|
| Diabetes trial, Beck | 15.962 | No match |
| Prison trial, Beck | 9.562 | 2.469 |
| Diabetes trial, observation checklist | 8.563 | No match |

The later files contain neither the diabetes trial reference under the searched bibliography strings nor either exact pair of endpoint means. A missing record alone cannot distinguish eligibility changes, recoding or deliberate exclusion. We found no study-specific reason in the release descriptions or [calculation note](https://github.com/metapsy-project/data-depression-psyctr/blob/24.0.2/metadata/outcome_calculation.txt).

## A change that can be dated

For the [prison trial](https://doi.org/10.1177/0306624X16687046), the earlier file used the printed SDs of 2.52 and 4.51. The later files display 9.76 and 17.47. Dividing the earlier g by √15 reproduces the later g within 10⁻¹². The other two studies in our [four-outcome audit](SD_PATH.md) first appear under their study labels in the later files, so we cannot date a similar revision for them.

To check how common this was, we joined mean/SD rows on study label, instrument, both condition codes, both endpoint means and both sample sizes. We dropped incomplete or nonunique keys on each side. Of **517 matched rows from 298 study IDs, only this one changed g** by more than 10⁻⁹. Dropping condition codes gave 540 matches. Dropping instrument too gave 662. Both checks found the same single change. This design cannot see revisions to matching fields. Of 826 older rows, 309 fall outside the strict comparison, including other outcome types.

## A separate check of the diabetes trial

[SoGive previously highlighted the very large effect](https://forum.effectivealtruism.org/posts/sJKgLxipgXn7TwiF5/floors-and-ceilings-frameworks-and-feelings-sogive-s-impact). We compared the [original tables](https://pmc.ncbi.nlm.nih.gov/articles/PMC4979825/) with the identity partial η² = F/(F + 79) for the reported F(1,79) tests. We allowed half a last decimal on F and partial η². Three of six pairs disagree.

| Source | Outcome | F | Printed partial η² | Implied |
|---|---|---:|---:|---:|
| [Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4979825.1/medi-95-e4444-g004.jpg) | Beck | 0.75 | .09 | .0094 |
| Table 2 | Checklist | 0.03 | .02 | .00038 |
| [Table 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC4979825.1/medi-95-e4444-g008.jpg) | Checklist | 8373.42 | .95 | .99065 |

Both [Table 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC4979825.1/medi-95-e4444-g006.jpg) pairs and Table 4's Beck pair pass this check. The discrepancies do not by themselves invalidate the means or explain the release change.

## What a raw-score interpretation requires

If the Beck entries are ordinary means and SDs for 40 people per arm, the two distributions must be completely separated. For one score at distance d from the mean, the other 39 deviations sum to the opposite displacement. Their squared sum is at least d²/39 by Cauchy–Schwarz. Thus d is at most √39 SDs even with a population divisor. Using 6.25 and rounding outwards gives these conservative limits.

| Visit | Highest possible treated score | Lowest possible control score |
|---|---:|---:|
| Post-treatment | ≤26.67 | ≥38.06 |
| Six months | ≤26.00 | ≥38.99 |

The tables also mention covariate adjustment. If the means are fitted values and the spreads have a different basis, the individual bounds need not hold. Clarifying that distinction matters for any review using the rows as raw arm summaries. A large standardised difference is mathematically possible.

[Python](release_sd.py) takes the three tagged data.csv files in table order (22.0.2, 24.0.0, 24.0.2) and verifies their hashes. [Lean](ReleaseSD.lean) checks the final separation inequalities conditional on the deviation limits and the follow-up checklist contradiction. Data credit to Metapsy under [ODC-By](https://opendatacommons.org/licenses/by/1.0/).
