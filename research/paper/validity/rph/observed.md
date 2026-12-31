# What comes back when we restore the missing cells?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fobserved.md). Please use public evidence only.

We set down the [comparison plan](observed_plan.md) in commit 297030a before opening the [public Bangladesh Fertility Survey extract](https://search.r-project.org/CRAN/refmans/mlmRev/html/Contraception.html). This independent check uses 1,934 women in 60 districts. The Malawi study directs access enquiries to its investigators. The Bangladesh data have different predictors and cannot establish the missing Malawi counts.

## Hide the joint distribution, then check the actual records

Retain each pairwise cross-tabulation of residence, living children and current contraceptive use. The 272 urban nonusers can be allocated among the four child-count strata in **1,125,776** ways while respecting every retained total. These are distinct count tables, not individual permutations. The [dynamic program](observed.py) counts them and the [tests](test_observed.py) check the answer by inclusion–exclusion.

| Living children | Urban nonuse | Rural nonuse | Observed difference, pp | Range given pairs alone, pp |
|---|---:|---:|---:|---:|
| 0 | 103/170 | 294/360 | −21.08 | −78.24 to +36.94 |
| 1 | 48/114 | 144/242 | −17.40 | −79.34 to +67.77 |
| 2 | 33/82 | 125/223 | −15.81 | −70.85 to +65.92 |
| 3+ | 88/196 | 340/547 | −17.26 | −78.24 to +57.59 |

All four observed contrasts have the same sign. Each range separately contains both signs. Endpoints need not be jointly attainable. Replacing the observed urban nonuser counts by (37, 0, 39, 196) preserves every pairwise margin and the [additive logistic fit](paired_logit.md), despite reversing the final contrast. That extreme allocation is a mathematical witness. The actual table shows fairly similar differences across groups.

## What predicts in another district?

The additive model fits one intercept per child-count group and a common urban coefficient. The richer model fits eight independent cell probabilities. Every training cell had both outcomes. All predictions below use natural-log loss for current nonuse. Lower is better.

| Evaluation | Additive | Separate cells |
|---|---:|---:|
| Original sample | 0.637816 | 0.637172 |
| Held-out districts, each woman equal | 0.644038 | 0.645145 |
| Held-out districts, each district equal | 0.634462 | 0.634349 |
| Held-out Brier score, each woman equal | 0.226690 | 0.227247 |

The prespecified person-weighted result slightly favours the simpler model despite its worse training fit. The richer model wins in 32 districts and loses in 28. A district-equal average gives more influence per respondent to smaller sampled districts. Neither weighting incorporates survey design weights.

**Exploratory stability check.** After seeing the results we [omitted each district](observed_weight.py) and reran all 59 remaining holdouts each time. The additive model won all 60 person-weighted comparisons, by 0.000600 to 0.001396 nats per respondent. The district-equal advantage for separate cells persisted in 42 of 60. These overlapping checks are not independent trials. No claim of statistical significance or practical superiority follows.

Restoring joint records resolved the descriptive ambiguity. Fitting every interaction did not improve the primary prediction metric here. The goal of preserving evidence and the choice of model for prediction are separate decisions. Current use is a behaviour, not a measure of unmet need or a target for intervention.

Output · [Data mirror](https://vincentarelbundock.github.io/Rdatasets/csv/mlmRev/Contraception.csv). Only aggregate checks are committed.
