# Can all thirteen classifications agree while the association reverses?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FYAOALL.md). Please use public evidence only.

**Yes.** Two synthetic cohorts match all 26 subgroup sizes, 52 means and 52 spreads in [Yao et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5527481/) under the standard error interpretation. Every synthetic individual keeps the same thirteen labels and the same linear RNA measurement. Only the circular RNA values change.

Among 28 people classified positive for vascular invasion (VI), suppose ten are also positive for microscopic vascular invasion (MVI). The table gives separate summaries for VI and MVI. How does mean circZKSCAN1 differ by MVI status *within* VI?

| Synthetic cohort | Both labels, n = 10 | VI only, n = 18 | Difference |
|---|---:|---:|---:|
| A | 0.1500 | 0.3053 | −0.1553 |
| B | 0.3500 | 0.1942 | +0.1558 |

The two cohorts agree **exactly** with one another on each subgroup's means, variances and covariance between RNAs. They match the published means and spreads to printing precision. The covariance is an extra constraint we imposed. The reversal survives even if a reader knows the entire synthetic classification matrix.

This extends the [two-classification example](YAOOVERLAP.md). It is conditional. The table labels its spreads SD, which fails the [same-cohort consistency check](PARTCHECK.md). We tested the plausible alternative of ordinary standard errors. We have no confirmation of that convention or of the ten-person overlap. We fit the group summaries, not the printed P values, figures, unreported clinical dependencies or assay limits. The examples establish an information limit, not a biological effect or a reconstruction of the authors' patients.

## How much freedom remains?

Fix the labels and treat the two RNA readings per person as 204 positive real coordinates. For a given measurement, fixing each subgroup mean and spread fixes its sum and sum of squares. Each pair of complementary groups sums to the same cohort total. For each statistic we therefore need only 14 totals, one for the whole cohort and one for the first group in each classification.

| Quantities held exactly fixed at a witness | Variable coordinates | Jacobian rank | Local dimension |
|---|---:|---:|---:|
| Group means and variances for both RNAs | 204 | 56 | 148 |
| Also the within-group covariances | 204 | 70 | 134 |
| Also every person's linear RNA value | 102 | 42 | 60 |

These are local dimensions of sets of measurements that give identical summaries, not estimates of biological dimensionality. The [checker](yaoall.py) verifies full row rank at both examples using rational entries reduced modulo 1,000,000,007. A nonzero minor modulo this prime certifies a nonzero rational minor. The implicit function theorem then gives the dimensions shown. The examples are strictly positive, so positivity does not cut the local dimension. Treating the printed rounded values as intervals instead would be a different question.

In every row, appending the sum of circular RNA in the intersection raises rank by one. That sum can vary locally while the other summaries stay fixed. The two explicit examples establish the sign reversal separately. We do not claim a continuous path between them.

## How the certificate works

A numerical search assigned fixed-size groups by exchanging membership, then adjusted positive readings by least squares. The search supplied starting coordinates. Verification needs no optimiser. The embedded bit masks and coefficients are synthetic. The checker pins the numeric table by digest, solves rational linear systems and checks each group directly.

Write the linear measurement as x and the two circular measurements as c + h and c − h. In every group the sums of h, c·h and x·h vanish. Thus the differences in circular totals, squared totals and cross-products vanish because they are respectively 2, 4 and 2 times those sums. [Lean 4.37.1](YaoAll.lean) proves this identity for arbitrary lists after clearing denominators. The table fit, feasibility and rank checks are in Python. The dimension argument is analytic.

One additional aggregate settles this particular question once the labels and counts are fixed. Report the sum of circular RNA in the intersection, or its mean. Comparing that mean with the overall VI-positive mean identifies the sign without disclosing individual records.
