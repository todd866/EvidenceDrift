# Does learning more about prognosis improve treatment choice?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frule_value.md). Please use public evidence only.

In [COMPETE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12193059/), splitting patients into separate cells hurt both prediction and the estimated yield of treatment selection. A model sharing information across groups largely removed the penalty. The primary split provides no example of improved prediction accompanied by worse selection.

We [fixed the evaluation plan](rule_plan.md) at commit 51d9f4a before running this comparison. The same public workbook had already informed an [earlier analysis](resolution.md). The split is internal. There was no external preregistration or independent replication.

## Results on 451 held-out participants

Both overall rules picked natural-cycle assignment. Lower Brier loss is better. Changes in estimated yield are percentage points relative to the training arm with the higher observed rate. Parentheses give paired nominal 95% intervals conditional on this fit.

| Outcome and rule | Change in Brier loss | Change in estimated yield | Programmed choice share |
|---|---:|---:|---:|
| Live birth, separate cells | +0.0473 (+0.0268 to +0.0679) | −4.86 (−9.34 to −0.39) | 26.5% |
| Live birth, additive | +0.0010 (−0.0050 to +0.0070) | 0 (same choices) | 0% |
| Live birth, interactions | +0.0023 (−0.0044 to +0.0090) | −0.20 (−1.98 to +1.58) | 3.5% |
| Clinical pregnancy, separate cells | +0.0427 (+0.0224 to +0.0631) | −4.04 (−8.85 to +0.78) | 29.8% |
| Clinical pregnancy, additive | +0.0007 (−0.0038 to +0.0051) | 0 (same choices) | 0% |
| Clinical pregnancy, interactions | +0.0023 (−0.0028 to +0.0074) | +0.27 (−2.03 to +2.58) | 6.4% |

Allowing for the 12 planned contrasts, the live-birth yield interval for separate cells widens to **−11.40 to +1.67 points**. No yield difference excludes zero after adjustment. Both separate-cell prediction penalties persist. Substituting training arm means for the additive outcome model in the value estimator gives −4.97 and +0.07 points for live-birth cells and interactions. The small interaction estimate changes sign.

The unplanned direct comparison between interactions and cells gives +4.67 points for live birth (nominal interval +0.18 to +9.15). This exploratory contrast falls outside the planned family.

## What was estimated

The [replay](rule_value.py) fits each outcome separately. Age, BMI, infertility duration, infertility type and previous freeze-all status are the five predictors. Each regression uses one intercept and an assignment indicator. The interaction model adds five products with assignment. The additive logistic model can learn prognosis, but its common treatment coefficient makes the direction uniform. The cell rule chooses programmed treatment outright for 100 participants and splits 39 ties equally for live birth. The interaction rule chooses it for 16.

Let d be the proposed change in probability of programmed assignment, m₀ and m₁ the two fitted outcome probabilities and e the held-out programmed allocation fraction. Average the following score over held-out participants with assignment A and outcome Y.

    d × [m₁ − m₀ + A(Y − m₁)/e − (1 − A)(Y − m₀)/(1 − e)]

This compares rules on the same people using random assignment. It does not impute observed success for the unchosen treatment. Training and evaluation retain assignment regardless of crossover. For each paired score we sum the two within-arm sample variances weighted by arm size, divide by squared test size and take the square root. Normal intervals assume independent observations within arms. They exclude training variability and may be unreliable for sparse disagreements. [Lean](RuleValue.lean) checks the residual cancellation identity and a synthetic ranking counterexample. It does not verify the fitted models or intervals.

## Reuse across 100 more splits

| Outcome | Cell mean yield change | Additive | Interactions | Splits with better interaction prediction and lower yield |
|---|---:|---:|---:|---:|
| Live birth | −5.24 pp | 0.00 pp | −0.89 pp | 6 / 100 |
| Clinical pregnancy | −5.54 pp | −0.14 pp | −1.70 pp | 1 / 100 |

Interaction Brier loss improved in 18 and 2 splits respectively. All splits reuse the same 902 people. These counts describe instability. Selecting one of the six live-birth examples would exaggerate the evidence for a prediction–decision conflict.

The finding concerns these rules, outcomes and this randomised population. It does not show that individualisation is generally harmful, that the uniform rule is optimal, or what a clinician should recommend. See the [PATH guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC7750907/) for the distinction between outcome risk and variation in treatment effects.

[Independent trial datasets](transport.md) extend the comparison to fixed-horizon outcomes with incomplete follow-up.
