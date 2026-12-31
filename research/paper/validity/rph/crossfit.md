# How often does the same person get a different recommendation?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcrossfit.md). Please use public evidence only.

In [Mayo](https://www.stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html), the estimated advantage of personalisation over choosing D-penicillamine for everyone went from −3.24 points in [one half-split](transport.md) to +0.89 points here. The two analyses changed training size, averaging and evaluation population together. Neither identifies the sign of a real clinical benefit.

We locked [the plan](crossfit_plan.md) in a7c9358 after seeing earlier results. Each patient was held out once per partition. The rule uses the larger of two averaged forecasts across 20 partitions, then contributes once per endpoint. These are internal reanalyses. Clinical pregnancy and birth share participants.

## What improved?

Brier loss changes compare interaction forecasts with arm means and with additive logistic regression. Lower is better. The latter already has patient predictors but imposes a shared treatment effect on the log odds scale. Its choices and the arm-mean choices agreed throughout this run. The last two columns give estimated percentage point changes versus that shared decision, using two adjustments. Ranges cover every completion of unknown evaluation outcomes with fitted models fixed. They exclude sampling uncertainty and bias from incomplete training follow-up.

| Endpoint | vs means | vs additive | Changed choices | Additive adjustment | Means adjustment |
|---|---:|---:|---:|---:|---:|
| COMPETE birth | +.00118 | +.00079 | 13 | −1.09 | −0.98 |
| COMPETE pregnancy | +.00266 | +.00152 | 0 | 0 | 0 |
| Colon | −.01734 to −.01710 | +.00025 to +.00026 | 17 | −1.17 | −1.08 |
| Veteran | −.09427 to −.07809 | −.00255 to −.00170 | 0 | 0 | 0 |
| Mayo | −.04996 to −.04753 | +.00020 to +.00034 | 35 | +0.89 | +1.27 |
| GBSG* | −.02797 to −.00428 | −.00057 to +.00211 | 72 | −3.50 to −2.45 | −3.67 to −2.63 |
| UDCA1* | −.01057 to +.00049 | −.00043 to +.00057 | 0 | 0 | 0 |

In [colon cancer](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html) the apparent contradiction depends on the benchmark. Prognosis improved over arm means. Adding interactions to an already informed forecast slightly worsened both scores. Veteran improved over both benchmarks and changed zero decisions. No endpoint showed a clear forecast gain over the additive model together with a lower estimated yield.

## Fixed choices and stability

Each value cell gives additive / means adjustment in points. Arm order follows [the survival plan](transport_plan.md) and [COMPETE](rule_value.md) uses natural / programmed. None lost to both fixed assignments across all completions and adjustments. Asterisks mark stress tests with uncertain assignment provenance.

| Endpoint | vs all arm 0 | vs all arm 1 | Any change / n | Divided | Pair disagreement |
|---|---:|---:|---:|---:|---:|
| Birth | −1.09 / −0.98 | +9.52 / +10.09 | 179/902 | 37 | 4.34% |
| Pregnancy | 0 / 0 | +6.83 / +7.01 | 305/902 | 39 | 6.21% |
| Colon | +7.27…7.59 / +7.87…8.18 | −1.17 / −1.08 | 237/619 | 70 | 9.87% |
| Veteran | 0 / 0 | +14.75…19.14 / +15.40…19.79 | 4/137 | 0 | 0.34% |
| Mayo | +1.71…4.92 / +2.47…5.69 | +0.89 / +1.27 | 252/312 | 70 | 20.74% |
| GBSG* | −6.66…10.03 / −4.54…12.14 | −3.50…−2.45 / −3.67…−2.63 | 205/686 | 85 | 8.63% |
| UDCA1* | +12.96…15.98 / +13.45…16.46 | 0 / 0 | 0/170 | 0 | 0% |

Any change counts even a single dissenting partition. Added after seeing those counts, divided means 25–75% of assignment votes for arm 1 inclusive. Pair disagreement averages 2p(1−p) for patient vote share p, drawing two partitions with replacement. Ties get half a vote. These measure sensitivity to training composition. They cannot tell which choice is correct.

[Lean](ForecastGeometry.lean) proves an identity for scaled integer arm forecast errors a and b. Twice their summed squares equals (a+b)² + (b−a)². Better estimation of the common component can outweigh worse estimation of the treatment contrast. Only the latter error can reverse a strict preference at fixed true probabilities. This concerns equal arm weighting and conditional risks. Observed outcomes reveal one arm per person, so the tables cannot recover both errors for an individual. [Code](crossfit.py) estimates aggregate performance.

[Margin analysis](margin.md) measures how often conflicting choices persist away from a tie and bounds errors in estimated benefit.
