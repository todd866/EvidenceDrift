# Can the Swedish pregnancy ECT results be recovered from the matched counts?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FECTMATCH.md). Please use public evidence only.

[Arnison et al.](https://doi.org/10.1111/acps.13623) give an odds ratio of **2.33 (95% CI 1.15–4.73)** for premature birth in pregnancies with ECT compared with matched psychiatric inpatients. The [abstract](https://pubmed.ncbi.nlm.nih.gov/37852926/) gives **p = 0.008** and section 4.4 gives **p = 0.002** for that same comparison. Both appear in the [archived PDF, pages 2 and 9](https://www.diva-portal.org/smash/get/diva2%3A1806137/FULLTEXT01.pdf#page=9).

The printed discrepancy is directly observable. A second result depends on the model. I tried every possible distribution of the published events across complete 1:4 matched sets. The odds ratio is attainable. Its reported precision and both p-values remain unexplained under a conditional logistic model with ECT as the only predictor.

## The comparison group matters

| Table 4 group | Premature births | Crude rate | Crude ECT minus comparator | Reported OR for ECT |
|---|---:|---:|---:|---:|
| ECT during pregnancy | 14/97 | 14.4% | — | — |
| Matched psychiatric inpatients without ECT | 35/388 | 9.0% | +5.4 percentage points | 2.33 (1.15–4.73) |
| Other pregnancies without ECT among 55 women in the ECT cohort | 10/92 | 10.9% | +3.6 percentage points | 2.16 (0.75–6.22) |

The last crude contrast uses the full exposed column. It is not a paired estimate for those 55 women. The two published point estimates are similar and the second interval is wider. There is no demonstrated reversal or difference between comparator effects. Illness severity and the circumstances of delivery can differ across pregnancies. The study cannot isolate a causal effect of ECT from these counts.

## Exhausting the unknown matches

The methods describe 1:4 propensity matching and conditional logistic regression. Assume 97 strata with one exposed pregnancy and four controls each, one binary outcome per pregnancy, all observations retained, no weights, additional predictors or clustering correction, and a common odds ratio r. Let n[k] count sets with k premature births. Then

* The six counts sum to 97 and their event-weighted sum is 49.
* Sets with five events force an exposed event. Empty sets preclude one. Exactly 14 exposed events are feasible if and only if n[5] ≤ 14 ≤ 97 − n[0].
* Conditional on k, the exposed pregnancy has event probability q = kr/(5−k+kr). This follows by counting subsets that include or exclude the exposed position. The score for log r is 14 minus the sum of q across sets. Observed information is the sum of q(1−q).

The [checker](ectmatch.py) enumerates 3,410 feasible histograms. It brackets the score root using rational arithmetic at 2.325 and 2.335, including both endpoints conservatively. **15 histograms** survive. Across them the lower model-based Wald limit ranges from 0.946 to 1.015 and the upper from 5.364 to 5.736. The two-sided asymptotic p-values range from 0.0461 to 0.0658 (Wald), 0.0414 to 0.0593 (score) and 0.0539 to 0.0604 (likelihood ratio).

For example, in order from zero to five events per set, (69, 20, 3, 0, 2, 3) gives Wald p = 0.0461. Another feasible arrangement (75, 2, 15, 3, 2, 0) gives p = 0.0658. Both give 2.33 after rounding. These are mathematical witnesses, with no claim that either is the actual arrangement. Histogram counts give no probability distribution over matches.

## What would resolve this?

The methods mention conditional regression for significance testing. They do not establish that the OR, interval and test all came from this single fit. A different estimator, adjustment, analytic subset, variance calculation or matching structure would require a different check. There is no basis here for choosing a replacement p-value.

For the specified model, six aggregate counts and the exposed event total suffice to reproduce the fit. The matching specification, analysis code and a mapping of each printed statistic to its model would establish whether that check applies. No identifiable pregnancy histories are needed. This audit is distinct from [the historical ECT case-report denominators](ECTUNITS.md).
