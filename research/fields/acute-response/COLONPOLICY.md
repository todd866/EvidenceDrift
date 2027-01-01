# Did better prediction choose better treatment in the colon trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOLONPOLICY.md). Please use public evidence only.

Adding clinical features lowered prediction error but raised estimated mortality under a model’s treatment choices in **30 of 40** five-fold partitions. Increasing shrinkage changed that count to **3 of 40**. The same people appear in every partition. Patient resampling gave differences in both directions. This trial illustrates a divergence between evaluation criteria without establishing that richer models generally worsen care.

## Two scores for the same held-out patients

We used the [historical randomised comparison](https://www.nejm.org/doi/full/10.1056/NEJM199002083220602) as represented in [survival/colon](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html). This is our exploratory analysis of 304 combination and 315 observation participants. We used death by day 1,095, initially counting the one participant censored earlier as alive. The decision rule chooses the arm with lower predicted mortality, breaking ties toward combination. It ignores toxicity, costs and other outcomes. None of the rules were used to treat patients.

The Brier score averages squared error for the assigned arm. The policy score estimates the mortality difference in percentage points versus choosing combination for everyone. Smaller values are better for both. These are means over 40 shared random partitions with ridge penalty 10.

| Logistic model | Brier | Choose observation | Adjusted policy score | Unadjusted policy score |
|---|---:|---:|---:|---:|
| Three features, all three interactions with treatment | 0.19483 | 22.5% | +1.42 | +1.23 |
| Expanded features, same three interactions | 0.19037 | 20.8% | +2.05 | +1.46 |
| Expanded features, no treatment interactions | 0.18981 | 0% | 0 | 0 |
| Expanded features, all treatment interactions | 0.19681 | 29.4% | +2.63 | +2.17 |
| Extra features shuffled, all treatment interactions | 0.20370 | 27.6% | +1.70 | +1.45 |

The first two rows isolate extra prognostic information while holding the interaction list fixed. Adding main effects can change fitted interaction coefficients because the model estimates them jointly. The third row is a useful counterexample to a blanket claim about complexity. It predicted better than either and chose combination throughout. With all interactions, 386 of 619 people received different model choices across at least two partitions.

## How robust is the apparent reversal?

| Penalty | Partitions with better prediction and worse adjusted score, second row versus first | Difference in mean adjusted scores, points |
|---|---:|---:|
| 1 | 28/40 | +0.63 |
| 10 | 30/40 | +0.63 |
| 100 | 3/40 | −0.02 |

Counting the early censoring as a death gave 30/40 at penalty 10. For a separate sensitivity we fixed four new partitions and repeated the fits on 399 bootstrap samples of people. All copies of a person stayed in one fold per partition. The middle 95% of refitted differences ran from −0.0124 to +0.0093 for Brier and from −1.37 to +2.57 points for adjusted policy mortality. These are descriptive resampling ranges. Threshold decisions can be unstable and the repeated splits are dependent. No independent cohort was tested.

## What the checker assumes

The [checker](colonpolicy.py) uses a [pinned CSV](https://vincentarelbundock.github.io/Rdatasets/csv/survival/colon.csv). The first three features are age at least 65, sex and node4. Expansion adds obstruction, adherence, registration interval, perforation, extent, differentiation, numerical node count and age in years. Missing categories have indicators. The [known node coding inconsistency](COLONCUBE.md) remains. In the control we permute the extra columns together within training and held-out sets separately.

The fitting objective is summed logistic loss plus half the penalty times the squared coefficient norm, excluding intercept and treatment coded ±1. Features are standardised using the training fold. Assuming equal randomisation probabilities conditional on these two arms, each held-out arm score is its predicted risk plus twice the observed residual when assigned that arm. Both arms use the same training-only main-effects model for this adjustment. We subtract the combination score from the chosen score and average. The unadjusted calculation sets those adjustment predictions to zero. Neither calculation observes both potential outcomes for one person.
