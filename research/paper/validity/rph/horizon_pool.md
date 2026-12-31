# The first transfer appears in the cycle group

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fhorizon_pool.md). Please use public evidence only.

A [2026 review, Table 1A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13544563/) separates live birth per initiated cycle or retrieval from live birth per transfer. Its largest row in the cycle group uses 382/576 and 369/594. The [Swedish assessment, appendix 5, p. 9](https://www.sbu.se/contentassets/b661eb53b9c94d2d83d7ca052af7287d/appendix-5-characteristics-of-included-studies.pdf) identifies 576 and 594 as the numbers receiving **first transfers**. The [trial, pp. 2052–53](https://www.obg.cuhk.edu.hk/wp-content/uploads/yan-birth-PGT-A-nejm-2021.pdf) assigned 606 patients to each arm and followed up to three transfers over a year. Randomisation required at least three good-quality blastocysts. Even the randomised population excludes earlier failures.

| Live birth comparison | PGT-A | Conventional | Difference |
|---|---:|---:|---:|
| Review row, first transfers | 382/576 | 369/594 | +4.20 points |
| Same events divided by all assigned | 382/606 | 369/606 | +2.15 points |
| Trial cumulative result | 468/606 | 496/606 | −4.62 points |

The middle row isolates denominator arithmetic. It is not a separately recovered clinical endpoint. The review row contains 1,170 of 2,323 observations in group I. Changing the denominator alone does not reverse the sign. The cumulative numerators add 86 versus 127, enough to reverse it. The trial reports second transfers in 119 versus 192 and third transfers in five versus 49. Aggregate differences cannot assign every extra birth to a specific transfer or explain why patients stopped. The trial tested noninferiority of conventional IVF. Its noninferiority p-value does not test superiority.

## Does the review establish a difference between groups?

[Replaying the 11 rows](horizon_pool.py) reproduces both headline risk ratios and confidence limits to printed precision. Each group uses inverse-variance log risk ratios with separate DerSimonian–Laird heterogeneity estimates and normal intervals. Compare the two log estimates using the sum of their estimated variances, assuming independent studies. This exploratory test ignores uncertainty in heterogeneity. The review specifies random effects without enough detail to establish identical software settings.

| Treatment of the row | Group I RR (95% CI) | Group II RR (95% CI) | Between-group p |
|---|---|---|---:|
| As printed | 1.04 (0.91–1.18) | 1.21 (1.05–1.40) | .111 |
| Omit | 1.02 (0.79–1.32) | 1.21 (1.05–1.40) | .247 |
| Move to transfer group | 1.02 (0.79–1.32) | 1.17 (1.05–1.32) | .332 |
| Substitute cumulative in I | 0.98 (0.86–1.11) | 1.21 (1.05–1.40) | .028 |

The review's separate significance results survive all four choices. The evidence for a difference between groups depends on the choice. Moving the row classifies the estimate actually extracted. Substitution changes follow-up and outcome capture as well. Neither choice isolates a causal effect of denominator, since the groups contain different studies. These scenarios were selected after inspection. Other rows have not all been reconciled against their trials.

A separate discrepancy concerns heterogeneity. Table 1A prints Q=5.12 and I²=44.5%. With four contrasts the usual I² = max(0, 1 − 3/Q) gives 41.4%. Our Q=5.401 gives 44.5%. [Lean](HorizonPool.lean) checks rounding incompatibility under this formula and the trial arithmetic. The pooled estimates remain reproducible.

## Preserve the history of a number

The [2022 conference table P-535](https://academic.oup.com/humrep/article/37/Supplement_1/deac107.493/6620308) already contains both the 382/576 versus 369/594 row and the 75/179 versus 89/177 STAR row. That earlier analysis explicitly focused on younger patients. The latter counts match the [25–34 transfer successes divided by age-specific randomised totals](star_age.md), rather than the complete STAR sample. Matching cells alone cannot establish a copying route. A review database needs separate fields for paper, population, assignment stage, actual denominator, transfer number and follow-up horizon.

The [checker](horizon_pool.py) verifies the review XML, the Swedish PDF and the trial PDF by SHA-256, parses both groups and checks their totals. The conference comparison is manual. First-transfer numerators come from the review, cross-checked against the conference table. We did not independently recover the original supplement. [Tests](test_horizon_pool.py) cover reversal of arm order, grouping and invalid inputs.

[Source-table reconciliation](pool_units.md) checks three additional rows and the influence of counting pregnancies, births and embryos.
