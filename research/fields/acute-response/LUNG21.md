# Does a repeat result change the lung cancer estimate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLUNG21.md). Please use public evidence only.

A [2022 miR-21 review](https://doi.org/10.1042/BSR20211653) gives two papers identical diagnostic counts and area under the curve. Counting that result once changes pooled specificity by less than half a percentage point. The more consequential question for interpreting a specimen comparison is which group those measurements belong to.

## What survives the source check?

In Table 2, references 51 and 58 share first and second authors Wei and Gao. Both rows give 48 true positives, 9 false positives, 15 false negatives and 21 true negatives, with AUC 0.775. Both appear in [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9093699.1/bsr-42-bsr20211653-g2.jpg) with sensitivity 0.76 and specificity 0.70. The 2016 row lists 64 cases but its cells sum to 63. This is the only group-size mismatch among the 32 rows.

Both rows say serum. Both cited titles say plasma. The [2011 primary study](https://pubmed.ncbi.nlm.nih.gov/21627863/) confirms plasma, 63 cases and 30 controls. The 2016 title alone cannot establish cohort identity. Recruitment periods, sites and participant overlap need checking before merging records. Reuse of a cohort, independent results and an extraction error remain possible.

## Refit the comparisons

Using the [bivariate fit](BIVARIATE.md) with Table 2 cells, all 32 rows yield sensitivity 0.7686 and specificity 0.8565, matching the abstract at its precision. Omitting reference 51 yields 0.7691 and 0.8611. The diagnostic odds ratio moves from 19.82 to 20.65. The overall headline survives this challenge.

Table 5 compares specimens. Reassigning the two rows changes the apparent specificity gap more than the overall figures suggest.

| Scenario | Serum rows | Plasma rows | Serum specificity | Plasma specificity | Gap in percentage points |
|---|---:|---:|---:|---:|---:|
| Table 2 labels | 17 | 10 | 87.22% | 81.99% | 5.23 |
| Both plasma | 15 | 12 | 89.17% | 80.28% | 8.89 |
| 2011 plasma, omit 2016 | 15 | 11 | 89.17% | 81.08% | 8.09 |

These are differences between study groups. Patient mix, assays and thresholds can differ. There is no paired comparison here establishing superiority of serum. The last scenario gives overlapping marginal 95% intervals of 78.93–94.76% and 74.23–86.44%. No formal test of the gap was performed.

The first plasma reassignment fit stopped abnormally during line search. Raising the line-search step allowance to 70 resolved it with the original convergence checks. All subgroup estimates and interval limits agree to within 0.1% relative at 15 and 25 quadrature nodes per axis.

## Can the method distinguish ordinary sampling uncertainty?

A [2014 review of the same marker and cancer](https://doi.org/10.1371/journal.pone.0097460) provides a comparison for the [breast cancer denominator audit](HUNDRED.md). All 14 study intervals in [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4035254.1/pone.0097460.g002.jpg) match exact binomial intervals from Table 1. Only one matches when each percentage is treated as a count out of 100. For Li, 10 correct out of 10 controls gives a lower 95% limit of 0.69. Using 100 out of 100 would give 0.96. This checks internal arithmetic only.

[Replay](lung21.py) takes the [2014 XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC4035254.1/PMC4035254.1.xml), its Figure 2, the [2022 XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC9093699.1/PMC9093699.1.xml) and its Figure 2 in that order. All four are hash checked. Figure readings are manual. These two reviews were selected for inspectable tables and comparable plots. They cannot establish prevalence.
