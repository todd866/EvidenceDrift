# Why did no swallowing score worsen between years one and three?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMRPATH.md). Please use public evidence only.

**All 367 paired swallowing scores in the released MRLN radiotherapy workbook move in one direction or stay still.** Between years one and three, 292 entries are exactly unchanged, 74 improve by 8⅓ points and one improves by 16⅔. None increases. Higher scores indicate worse symptoms. This is a feature of the released change scores. The original questionnaire responses and derivation logs are needed to explain it.

The [three-year BMJ paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9900470/) reports 174 and 193 paired baseline and three-year respondents. Those counts match the workbook. All also have year-one change scores. Both fields use the same baseline, so subtraction cancels it. The entries are stored values without worksheet formulas. Receipt flags match availability at each visit. The [five-year release](https://doi.org/10.17632/vvnswtgdz8.1) supplies baseline and five-year swallowing levels for 284 people, all consistent with the five-year change field.

## Same people, adjacent intervals

Restricting to the 253 people measured at all four follow-ups removes changes in group membership across these comparisons.

| Interval | Improved | Unchanged | Worsened |
|---|---:|---:|---:|
| Six months to year one | 135 | 47 | 71 |
| Year one to year three | 52 | 201 | 0 |
| Year three to year five | 107 | 64 | 82 |

The other 114 pairs without a five-year score also have zero increases. Both arms and all three centre groups show the pattern. Among the 293 paired respondents with additional quality-of-life measurements, role, social, fatigue and global scores each move in both directions between years one and three. The domains and intervals are different. None provides a calibrated null model for swallowing recovery.

## Did this produce the treatment difference?

| Same 367 respondents | Mean change at one year | Mean change at three years |
|---|---:|---:|
| Sparing (174) | +7.95 | +6.75 |
| Standard (193) | +19.86 | +17.66 |
| Standard minus sparing | 11.91 | 10.91 |

The gap **narrows by 1.00 point**. Keeping every year-one value unchanged would give a larger difference. The paper reports an adjusted three-year difference of 11.0 points. Our calculation uses unadjusted mean changes. It does not independently validate the measurements at either visit. The [five-year analysis](https://doi.org/10.1136/bmj-2025-086050) and our [imaging and clinical cross-check](MRLN.md) provide additional context.

## How much information did the summary lose?

Within the same arm and centre group, rematching the year-three change scores while keeping both visits' distributions fixed can produce **222 increases** instead of zero. Even within the 253 complete records, fixing arm, centre group and recorded baseline score allows 128. These are mathematical alternatives under the stated constraints, not estimates of how many patients deteriorated.

[Lean 4.37.1](MrPath.lean) verifies that total absolute movement equals net improvement plus twice the upward movement. At fixed visit totals the observed linkage therefore attains the smallest possible absolute movement. Lean also proves the upper bound used for rematching. At any cut, each increase must start below it or end above it. [The checker](mrpath.py) matches each successive later value to the smallest available earlier value it exceeds, then verifies the count against the smallest cut bound in each stratum. The observed zero and constructed maximum are both attainable.

The next check is to recompute the year-one and year-three columns from dated item responses and compare the result with the analysis file used for the original paper. In particular, check how repeated forms, incomplete items, carried values and baseline subtraction were handled. Genuine recovery, data processing and release-specific transformations remain possible. We have no evidence of intent.

Source credit to Ma and Mao, MRLN-sparing Radiotherapy Trial v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Our checker takes the original BMJ.xlsx, verifies its digest and reports aggregates. It uses FU, GB, GI and GP on the second sheet. No individual trajectories are published.
