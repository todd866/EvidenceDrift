# How much disagreement survives a margin?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fmargin.md). Please use public evidence only.

[Mayo](https://www.stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html) had a change of preferred assignment for 252 of 312 people across 20 [held-out fits](crossfit.md). Only 26 had at least one fit predicting an advantage of five percentage points or more for each side. None had five fits on each side at that margin. Even arm means without any patient characteristics gave opposing advantages of at least one point for 250 people. Changing the training arm averages alone can produce extensive near-tie disagreement here.

We [fixed the margins](margin_plan.md) in 6634d0d after seeing vote instability. They are diagnostic choices. No patient-specific threshold for benefit or harm is assumed. Each contrast estimates the difference in success probabilities between assignment 1 and assignment 0. The same records enter multiple fits. No patient was used in training their own prediction.

## Interaction forecasts at five percentage points

| Endpoint | People | Opposite margins | ≥5 fits each way | People with unavoidable miss | Minimum misses / forecasts |
|---|---:|---:|---:|---:|---:|
| COMPETE live birth | 902 | 28 | 0 | 584 | 1162/18040 (6.4%) |
| COMPETE clinical pregnancy | 902 | 35 | 0 | 531 | 1000/18040 (5.5%) |
| Colon | 619 | 43 | 1 | 314 | 883/12380 (7.1%) |
| Veteran | 137 | 0 | 0 | 123 | 566/2740 (20.7%) |
| Mayo | 312 | 26 | 0 | 97 | 388/6240 (6.2%) |
| GBSG* | 686 | 75 | 1 | 246 | 679/13720 (4.9%) |
| UDCA1* | 170 | 0 | 0 | 155 | 395/3400 (11.6%) |

The Veteran lung trial shows why a single measure of reliability fails. Zero people had opposing five-point margins. Yet even granting a different, optimally chosen fixed target for every person, at least 566 of 2740 forecasts must miss by more than five points. Arm means alone already produce 519 such misses. Most of this lower bound is present without personalisation. The two sets of missed forecasts need not coincide.

## What can be known without the true effect?

For one baseline profile consider a fixed conditional risk difference in a fixed population. Predictions within five points of it must all fit inside a closed ten-point interval. Slide that interval to cover as many predictions as possible. The number left outside is the smallest possible miss count. For instance −5 and +5 points both fit around zero, while +1 and +12 cannot both fit around any value. Strong opposite preferences and unavoidable error are distinct tests.

[Lean](Margin.lean) proves that moving the interval start to the smallest covered estimate preserves coverage for integer inputs. [The audit](margin.py) checks those starts on contrasts rounded to millionths. A midpoint outside the feasible risk range can be clipped to the nearest feasible value without losing coverage. The bound is sharp for unrestricted separate targets on the rounded scale. Shared restrictions across profiles could raise it. Tests enumerate all 1,287 multisets of size five on a nine-value grid at two tolerances and compare against direct target search.

This bounds error among these fitted contrasts. It cannot identify which estimates missed, the accuracy of their average, the realised effect on a particular person, or patient harm. Stable estimates can all be wrong. The controls estimate different quantities by design. Arm means target an aggregate contrast, and allowing separate targets even there makes its bound conservative for a shared aggregate. No comparison here establishes superiority of one method.

## All thresholds

Entries give people with opposite margins / people with five fits each way / people with unavoidable misses / minimum total misses. Each row has 20 forecasts per person. The first two rows of endpoints in the summary share participants. Asterisks denote [stress tests](transport_plan.md) with uncertain allocation provenance.

| Endpoint | Model | 1 point | 2 points | 5 points | 10 points |
|---|---|---|---|---|---|
| Live birth | means | 0 / 0 / 902 / 7599 | 0 / 0 / 889 / 2951 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Live birth | add | 0 / 0 / 902 / 7933 | 0 / 0 / 892 / 3276 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Live birth | interaction | 147 / 16 / 902 / 10867 | 104 / 4 / 902 / 7208 | 28 / 0 / 584 / 1162 | 0 / 0 / 16 / 20 |
| Pregnancy | means | 0 / 0 / 902 / 8280 | 0 / 0 / 888 / 2755 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Pregnancy | add | 0 / 0 / 902 / 8323 | 0 / 0 / 886 / 2723 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Pregnancy | interaction | 217 / 17 / 902 / 10771 | 136 / 4 / 902 / 6974 | 35 / 0 / 531 / 1000 | 0 / 0 / 14 / 18 |
| Colon | means | 0 / 0 / 619 / 6319 | 0 / 0 / 619 / 3156 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Colon | add | 0 / 0 / 619 / 6021 | 0 / 0 / 601 / 2873 | 0 / 0 / 46 / 47 | 0 / 0 / 0 / 0 |
| Colon | interaction | 181 / 42 / 619 / 7400 | 134 / 19 / 619 / 4756 | 43 / 1 / 314 / 883 | 10 / 0 / 26 / 32 |
| Veteran | means | 0 / 0 / 137 / 1883 | 0 / 0 / 137 / 1452 | 0 / 0 / 137 / 519 | 0 / 0 / 0 / 0 |
| Veteran | add | 0 / 0 / 137 / 1767 | 0 / 0 / 137 / 1303 | 0 / 0 / 115 / 463 | 0 / 0 / 47 / 59 |
| Veteran | interaction | 2 / 0 / 137 / 1832 | 0 / 0 / 137 / 1387 | 0 / 0 / 123 / 566 | 0 / 0 / 61 / 96 |
| Mayo | means | 250 / 5 / 312 / 3723 | 111 / 0 / 312 / 2423 | 0 / 0 / 69 / 74 | 0 / 0 / 0 / 0 |
| Mayo | add | 180 / 2 / 309 / 2907 | 68 / 0 / 254 / 1434 | 0 / 0 / 72 / 188 | 0 / 0 / 0 / 0 |
| Mayo | interaction | 151 / 22 / 312 / 3179 | 77 / 8 / 275 / 1782 | 26 / 0 / 97 / 388 | 5 / 0 / 27 / 41 |
| GBSG* | means | 0 / 0 / 686 / 6605 | 0 / 0 / 682 / 2782 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| GBSG* | add | 0 / 0 / 665 / 5755 | 0 / 0 / 573 / 2561 | 0 / 0 / 74 / 80 | 0 / 0 / 0 / 0 |
| GBSG* | interaction | 172 / 54 / 673 / 6954 | 143 / 20 / 631 / 3929 | 75 / 1 / 246 / 679 | 9 / 0 / 25 / 41 |
| UDCA1* | means | 0 / 0 / 170 / 2115 | 0 / 0 / 170 / 1469 | 0 / 0 / 157 / 347 | 0 / 0 / 0 / 0 |
| UDCA1* | add | 0 / 0 / 170 / 2148 | 0 / 0 / 170 / 1500 | 0 / 0 / 154 / 367 | 0 / 0 / 7 / 7 |
| UDCA1* | interaction | 0 / 0 / 170 / 2147 | 0 / 0 / 170 / 1501 | 0 / 0 / 155 / 395 | 0 / 0 / 14 / 22 |

[A public IVF results summary](public_claim.md) preserves the counts while omitting the prespecified noninferiority threshold.
