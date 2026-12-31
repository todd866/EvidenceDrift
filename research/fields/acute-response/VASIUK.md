# Which patients did the depression screen detect?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVASIUK.md). Please use public evidence only.

[Wan Figure 2B](https://doi.org/10.1186/s12888-025-06843-y) attributes its largest symptom benefit to Vasiuk (2010). The label has no matching entry in the review's Table 1 or bibliography. We found a [candidate article](https://pubmed.ncbi.nlm.nih.gov/21341460/) by that author in that year. The [journal abstract](https://ter-arkhiv.ru/0040-3660/article/view/30670) lets us test two different questions. The screening result is informative even if this turns out to be the wrong source for Wan.

## Recover the diagnostic target

The investigators screened 108 patients after acute myocardial infarction. The questionnaire flagged 45.4%. A psychiatric examination found affective disorders in 40.7%, with mild or moderate depressive episodes reported in 26.9%. These round from 49, 44 and 29 patients respectively.

Assume all 108 received both assessments, percentages were rounded to the nearest tenth and the reported 86.2% sensitivity and 69.6% specificity came from a single unweighted table. Only one table fits, **without supplying either diagnosis count to the reconstruction**.

| Screen | Reference positive | Reference negative | Total |
|---|---:|---:|---:|
| Positive | 25 | 24 | 49 |
| Negative | 4 | 55 | 59 |
| Total | 29 | 79 | 108 |

The target size matches depressive episodes. This cannot tell us the identities of the 29. The separately printed 13.8% for adjustment disorders does not round from any integer over 108. The difference between the two rounded headline percentages is 13.8 points, whereas 15/108 rounds to 13.9%. A reporting or denominator difference could explain this.

Suppose the 29 are a subset of the 44. How well would the same screen detect the broader condition? Let k be the number of the 15 additional cases among the 24 original false positives. Every k from zero to 15 fits those margins.

| Broad target | k = 0 | k = 15 |
|---|---:|---:|
| Sensitivity | 25/44 (56.8%) | 40/44 (90.9%) |
| Specificity | 40/64 (62.5%) | 55/64 (85.9%) |
| Positive predictive value | 25/49 (51.0%) | 40/49 (81.6%) |

These are logical limits, not sampling intervals. One extra cross-tabulation would resolve all three. The observed 86.2% cannot simply travel with the name of the screen when a service changes whom it wants to identify.

## Could this be Wan's treatment comparison?

The candidate abstract describes tianeptine and a comparison group who declined antidepressants. It reports changes from baseline. The trial identity, group sizes and between-group data for Wan's −3.74 (−4.42 to −3.05) remain unverified. Wan describes including SSRIs and mirtazapine in its limitations.

For the ordinary two-independent-group standardized difference calculation that [reproduces another row](CGI_SCALE.md), let n = a + b. The full 95% interval width is 3.92 times the square root of 1/a + 1/b + d²/(2n). Since 1/a + 1/b ≥ 4/n, even the most favourable balance, |d| ≥ 3.735 and width ≤ 1.38 after rounding require **n ≥ 89**.

* A comparison confined to the 44 interview cases would need a width of at least 1.958. The displayed interval is too narrow under this model.
* A comparison using all 108 could fit. Hypothetical groups of 22 and 86 with d = −3.736 reproduce all three printed numbers. Those group sizes are a mathematical example, not an extraction.

This does not exclude another estimator, a different analysis population or another paper. The abstract alone cannot identify the contrast. The next decisive evidence is the row's source citation, arm sizes, endpoint, dispersions and variance method.

[Lean](Vasiuk.lean) proves the unique table, the feasible range under nesting and the integer implication of the width inequality. [Python](vasiuk.py) independently enumerates the counts and checks the numerical examples. See [sensitivity of the pooled result](WAN_PATH.md).
