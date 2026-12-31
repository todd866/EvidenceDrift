# Same model, different evidence about interaction

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fpaired_logit.md). Please use public evidence only.

The [Malawi survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC9727708/) supplies [pairwise margins](paired.md) for 749 women. We fitted our own additive logistic regression for current contraceptive nonuse, with a separate intercept for each pregnancy expectation category and one common coefficient for past difficulty conceiving. The paper's adjusted model includes additional covariates. We have no individual records.

Two hypothetical completions illustrate what the reduced model discards. Triples count women reporting both past difficulty and nonuse in the unlikely, likely and certain categories. We chose examples after examining the entire set to illustrate a difference.

| In-sample quantity | (9, 6, 24) | (9, 9, 21) |
|---|---:|---:|
| Common fitted odds ratio | 1.59936 | 1.59936 |
| Mean negative log likelihood | 0.518550 | 0.518550 |
| Correct at threshold 0.5 | 581/749 | 581/749 |
| AUC to two decimals | 0.58 | 0.58 |
| Largest absolute cell discrepancy | 13.79 pp | 36.87 pp |
| Exact conditional interaction test | p = 0.4483 | p = 0.0071 |

In the 13-person group reporting both past difficulty and a likely pregnancy, the model predicts 32.36% nonuse. The compatible observations are 6/13 and 9/13 in these examples. Small cells are noisy. The discrepancies measure sample fit, not out-of-sample errors. Nonuse is a descriptive endpoint, not a judgement about what anyone should do. Predicting use for everyone gets 580/749 correct.

## Why refitting cannot help

Write n for cell size, y for nonusers and η for a cell logit. The individual Bernoulli log likelihood summed over cells is

    Σ y η − Σ n log(1 + exp η).

Sizes are fixed. With stratum intercepts α and common history coefficient β, the first term becomes

    21 α₁ + 30 α₂ + 118 α₃ + 39 β.

Thus every coefficient vector has the same objective across all 252 completions. The three totals and 39 are sufficient for this fit. [Lean](PairedLogit.lean) verifies the linear identity for integer scores. The same distributive calculation above applies to real logits. The [numerical audit](paired_logit.py) separately checks the score equations and refits each table. Grouped binomial likelihoods include additional combinatorial constants that vary across tables.

For an independent Bernoulli model under the common odds ratio hypothesis, condition on the six sizes and those four sufficient counts. Each table's mass is proportional to the product of the six binomial coefficients choosing y from n. All nuisance parameters cancel. We sum conditional masses less than or equal to the observed table mass, including ties, using integer comparisons. This tests the common association across strata, not zero association. The conditional distribution is a reference under the model, not a posterior over reconstructions. Neither example is a test result for the original dataset. Survey dependence could also alter the reference distribution.

## Which summaries would recover the missing information?

For these margins, six fixed distinct fitted scores and the same in-sample evaluation set, we computed tie-adjusted AUC as an exact fraction. Resolution ledger groups compatible tables by reported metrics.

| Available beyond margins | Distinguishable groups | Largest group | Groups straddling p = 0.05 |
|---|---:|---:|---:|
| AUC, two decimals | 11 | 37 | 4 |
| Same plus exact correct count | 78 | 4 | 10 |
| AUC, three decimals | 93 | 5 | 27 |
| Same plus exact correct count | 252 | 1 | 0 |
| AUC, four decimals | 252 | 1 | 0 |

The numbers of groups change with precision. This is a finite enumeration result for one design, not a general precision rule. Reporting metrics can reveal omitted aggregate cell counts. If the interaction matters, collect and assess the joint table directly under appropriate disclosure controls. [Metric code](paired_metrics.py) · [Tests](test_paired_logit.py).

[Check against observed records](observed.md) tests the projection on a separate survey with district holdouts.
