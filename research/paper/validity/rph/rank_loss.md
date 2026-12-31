# How much of better prediction changes a choice?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frank_loss.md). Please use public evidence only.

For patients under 35, a single increasing straight line fitted to last year's clinic rates reduced prediction error without changing any within-state choice. Adding three more features to a ridge regression changed the ordering. Its picks had slightly lower subsequent reported success in both years. The result reverses in other age bands.

The target throughout this comparison is the proportion of new patients with a live birth after one intended retrieval using their own eggs (CDC Q025). All figures are percentage points. The earlier [two-target analysis](clinic_learning.md) motivated this [fixed-target check](rank_loss_plan.md).

| Outcome release | Method | Clinic RMSE | Pair difference RMSE | Mean shortfall from the higher observed rate |
|---|---|---:|---:|---:|
| 2022 | Previous rate | 9.54 | 14.52 | 2.547 |
| 2022 | Recalibrated previous rate | 8.38 | 12.59 | 2.547 |
| 2022 | Four-feature ridge | 8.51 | 13.06 | 2.746 |
| 2023 | Previous rate | 9.07 | 13.32 | 2.489 |
| 2023 | Recalibrated previous rate | 8.52 | 12.06 | 2.489 |
| 2023 | Four-feature ridge | 8.50 | 11.98 | 2.579 |

The last two columns use exactly the same 2,550 and 2,987 same-state pairs. Pair RMSE scores the error of the predicted difference. Shortfall is zero for selecting the higher observed rate, the absolute observed difference for selecting the lower one, and half for an unresolved tie. This exploratory comparison eliminates unequal weighting of clinics between the two loss functions as a complete explanation. Moving a forecast closer to the observed difference can still put it on the wrong side of zero.

## Where the result stops

Ridge minus previous-rate selection averaged −0.199 points in 2022 (state bootstrap limits −0.516 to +0.073) and −0.089 in 2023 (−0.222 to −0.003). The 185 and 237 pairs with strictly opposite rankings averaged −2.80 and −1.13 points. The two releases share clinics and the original 2023 result was already known. Neither the signs nor the intervals establish a general disadvantage.

* Ages 35–37 gave +0.481 and +0.186 points. Ages 38–40 and over 40 also had positive point estimates in both releases.
* In the planned under-35 diagnosis transport test only two filters supplied at least 100 pairs. Ovulatory dysfunction gave +0.280 points across 254 pairs (−0.170 to +0.869). Male factor gave +0.126 across 673 pairs (−0.199 to +0.486). Neither reproduces the negative point estimate. The remaining filters had 0–76 pairs. The aggregate table includes all eight.
* The unfiltered models are applied to filtered populations without refitting. Filters can overlap. Coverage is limited to positive, complete public decimal rates. The [CDC cautions](https://www.cdc.gov/art/success-rates/) that clinical characteristics influence success rates. Differences in observed clinic rates cannot estimate the effect of referring a person elsewhere.

## Reproduction and scope

Use [2020](https://data.cdc.gov/d/3x54-3thk) to [2021](https://data.cdc.gov/d/ey8b-ejrf) for training. Predict [2022](https://data.cdc.gov/d/6b72-bttu) and [2023](https://data.cdc.gov/d/cchw-gdwa) separately from each preceding release. Exclude the test state and held-out clinic IDs from training. The 2022 evaluation shares a release with training across different states. Score every eligible within-state comparison. Resample state blocks as in the original analysis, conditional on scores. The pair error comparison was added after seeing the planned analysis.

[Lean](RankLoss.lean) checks a positive-slope ordering identity over natural numbers and an integer counterexample. [Analysis](rank_loss.py) checks every actual floating-point ordering and tie, fits each calibration on its training fold and floors its slope at 0.001. [Pair errors](pair_error.py) use the same held-out scores. [Tests](test_rank_loss.py) include negative fitted slopes, constant features, ties and empty comparisons. [Diagnosis collector](rank_loss_fetch.py) supplements the [unfiltered extracts](new_patient_fetch.py).

[Which clinics were already larger, and which grew faster?](clinic_growth.md)
