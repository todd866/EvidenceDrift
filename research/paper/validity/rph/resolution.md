# When detail creates apparent treatment differences

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fresolution.md). Please use public evidence only.

Can measured characteristics narrow the [pregnancy overlap bounds](overlap.md)? In the population, yes. In the 902-person [COMPETE trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12193059/) an apparent gain from finer groups is smaller than the gain produced by shuffling the same profiles.

## What extra information could buy

In a baseline group let p and q be the probabilities of reaching clinical pregnancy under natural and programmed assignment. At least |p−q| of that group would reach pregnancy with just one strategy. The smallest possible fraction across groups is the weighted average of those absolute differences, allowing maximal overlap within each group. This is a lower bound on whose pregnancy status would change. It addresses neither the miscarriage rate nor the identity of those people.

With true common population weights, splitting groups can only increase that bound or leave it unchanged. [Lean](Resolution.lean) verifies the triangle inequality, the exact increase for opposing signs and a decision identity. See [prior work on covariate sharpening](https://pmc.ncbi.nlm.nih.gov/articles/PMC4086842/). Estimating each difference from a small randomised group introduces noise before taking the absolute value. Opposite errors can no longer cancel.

## Test in a real trial

[Code](resolution.py) reads the [public workbook](https://doi.org/10.1371/journal.pmed.1004630.s010) and verifies 285/448 and 257/454 clinical pregnancies. We chose five binary variables for an exploratory stress test and included all 32 subsets. Cutoffs are analytical choices. They have no proposed clinical status. No post-assignment variables define groups.

The table adds age at randomisation ≥32 years, BMI ≥23, infertility duration ≥3 years, secondary infertility and prior freeze-all policy in that order. Weight each group by its pooled sample share. Give an unsupported cell zero contribution. In the final partition one four-person cell lacks a comparator. Empirical arm proportions can vary across cells, so the sample sequence need not increase monotonically.

| Variables | Cells with both arms | Apparent minimum switching | Expected after shuffling | Held-out signed score |
|---|---:|---:|---:|---:|
| None | 1 | 7.01% | 7.01% | 6.61% |
| Age | 2 | 7.03% | 7.04% | 4.34% |
| + BMI | 4 | 6.97% | 7.61% | 1.70% |
| + Duration | 8 | 7.33% | 9.02% | 1.19% |
| + Infertility type | 16 | 7.93% | 11.48% | −1.72% |
| + Freeze-all | 31 | 10.39% | 14.92% | −5.16% |

For each arm shuffle whole profiles, preserving the correlations among the five variables, cell sizes and the overall pregnancy rate. Conditional on those margins each cell event count has a hypergeometric distribution. Sum the expected absolute rate differences over the independent arm draws within each cell. Linearity gives the exact permutation expectation without assuming that cells are independent. Seed 161 and 2,000 shuffles give a five-variable mean of 14.95% and central 95% range 11.48–18.67%. All 16 subsets using at least three variables fall below their respective expectations.

Shuffling also destroys ordinary prognosis. It is a negative control for fitting noise, not a null distribution for treatment interaction with prognosis retained. The plug-in percentages are not confidence bounds. Subtracting the shuffled mean would not recover an individual treatment effect.

## Does a learned direction travel?

Split each arm into equal halves. In one half assign each group a sign s of +1 for higher observed natural pregnancy, −1 for higher programmed pregnancy, zero for ties or missing comparators. Evaluate on the opposite half, then reverse. The signed score is the natural-arm mean of s times pregnancy minus the programmed-arm mean of s times pregnancy. The population score for a fixed rule cannot exceed the absolute-difference bound. A negative score means poor direction prediction. It is not a negative fraction of people.

Average over 200 two-fold partitions with seed 162. All 31 nonempty subsets score below the no-variable rule. As a check on split noise we also compare the first 20 splits to 200 shuffled profiles on those same splits. The full rule scores −5.26% there versus a shuffled median of +1.43% (central 95% range −4.03% to +8.13%). Repeated partitions reuse the same participants.

For a rule choosing natural at +1, programmed at −1 and randomising equally at zero, the estimated change from always natural is half the signed score minus half the observed arm difference. That is **−6.08 percentage points** for the five-variable rule, versus **−0.20 points** for learning one overall direction. These are internal cross-fitted estimates for clinical pregnancy, without external validation or uncertainty intervals. They do not value adverse outcomes, loss, live birth or patient preferences.

A deliberately strong synthetic control assigns exactly half of each arm an event with opposite age rankings. Despite zero aggregate difference, the five-variable score reaches +90.87%. This confirms the procedure can detect a large reversal. It provides no calibration for subtle effects.

The practical lesson for LeanScience is to record the population inequality, the empirical estimate, its matched noise control and the performance of the resulting rule separately. A valid refinement theorem alone does not license a claim that additional detail improved decisions.

[Live birth and treatment choice](rule_value.md) compares the subgroup rule to additive and interaction models.
