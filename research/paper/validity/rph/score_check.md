# Could the plotted cohort have produced the reported regression?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fscore_check.md). Please use public evidence only.

[The Norwegian registry paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12957029/#Fig2) gives an age and sex histogram in Figure 2 and a fitted equation in Table 1. Those two objects allow a separate check that never uses [the disputed probability plot](visibility.md).

**Result.** Under an ordinary unweighted logistic fit with an intercept, age in years, the printed sex coding and the two displayed cohorts, the predictions cannot balance the observed counts. Even allowing a three-person overread in every closed bar, the expected count of the complementary outcome exceeds 1,361.6. Neither reported group has more than 1,336 people.

## The accounting identity

For a binary outcome y, the derivative of the unpenalised log likelihood with respect to the intercept is the sum of y − p. At a finite maximum this sum is zero. Equivalently, the sum of 1 − p equals the number of people with y = 0. Reversing which group represents y = 0 changes the right side from 1,336 to 815. Neither value is large enough. The Figure 2 caption reverses the left and centre labels in its opening sentence relative to its own group definitions. The bound pools both panels, so this ambiguity cannot resolve it.

This tests whether the reported model could be the fit on the indicated sample. It does not require the model to predict individual outcomes well. It would be inappropriate for an external validation cohort or a differently weighted fit.

## Recovering only the information needed

The [measurement code](score_check.py) takes the 2,056 × 1,016 graphic embedded on PDF page 4. The left and centre panels have different horizontal scales. Their tick spacings give 3.77 and 4.57 pixels per patient. We measured the outer red and blue edges on each age row. The inferred totals are 815 and 1,337, against printed totals of 815 and 1,336. All bars are estimates. Nine combinations of colour threshold and sampling row shifted individual estimates by at most one person. This tests repeatability conditional on the axes. It cannot establish an error distribution.

For each of 76 closed bars (two panels, two sexes and 19 five-year bands), subtract a tolerance from the measured count and truncate at zero. Ignore unknown ages and the entire 95+ group. Use the upper age boundary for everyone else, for example 95 for ages 90–94. Both printed slopes are positive. Increase the coefficients to the most positive values allowed by rounding. This increases p and decreases the lower bound on 1 − p.

For logit score z, exp(−z) ≥ (1 − z/16)^16 over the range used here, by exp(x) ≥ 1 + x with a nonnegative right side. Substitute that lower bound into p = 1/(1 + exp(−z)), then round the resulting upper bound on p upwards to the next thousandth. The [Lean file](ScoreCheck.lean) checks the rational ceiling inequalities, integer sums and deletion bounds. The analytic inequality, likelihood identity, reading of the source and model assumptions are separate from that machine check. Python verifies that the measured bar counts and calculated ceilings match the Lean inputs.

| Allowance per closed bar | Lower bound on sum of 1 − p | Excess over 1,336 |
|---:|---:|---:|
| 0 | 1,512.713 | 176.713 |
| 1 | 1,459.988 | 123.988 |
| 2 | 1,409.042 | 73.042 |
| 3 | 1,361.665 | 25.665 |
| 4 | 1,316.058 | inconclusive |

If an undocumented subset were the only difference, excluding an outcome-positive record removes at most one unit of predicted complement mass. Excluding an outcome-negative record also removes one observed complement, so it cannot close a positive gap. The three-person allowance therefore requires at least 26 omitted outcome-positive records. The one-person allowance requires at least 124. These are necessary counts under those assumptions, not evidence that records were discarded. The bound already leaves the unknown-age bars out.

## Why the reported fit statistic is a weak check

An exploratory grouped refit uses ages 2, 7, …, 97 and the group numbering from the Methods. It estimates the probability of no team, omits unknown ages and uses the digitised totals without adjustment. The predicted total from the printed equation is about 558 for these midpoints. The reconstructed no-team count is 815. The grouped model estimates an intercept of −3.55, male age slope 0.0429, female offset −0.525 and interaction 0.0177. Its McFadden pseudo-R² is 0.202, close to the paper's 0.205. Similar fit statistics coexist with different equations. The grouped refit cannot recover the individual-level model.

Potential explanations include coefficients copied from different fits, an unreported age transformation, different reference coding, weighting or a different analysis population. To resolve the discrepancy, obtain the model formula, coding, exclusions, weights and sums of fitted probabilities by outcome and sex. No patient identifiers are necessary for that first check.
