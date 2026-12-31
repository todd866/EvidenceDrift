# Internal evaluation plan for COMPETE

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frule_plan.md). Please use public evidence only.

Freeze before computing this comparison. We already know the aggregate results and earlier clinical pregnancy experiment. This is exploratory reuse of data, without a fresh external lockbox.

* Primary endpoint live birth, secondary clinical pregnancy. Assignment groups as randomised regardless of switching. Same five baseline variables as the earlier audit, using numeric age, BMI and duration for regressions.
* Single random half split within assignment in workbook order with NumPy default_rng seed 1620. First half trains. No tuning or split selection. For descriptive stability only, repeat on seeds 1621–1720.
* Compare the training arm means, earlier five-bit cell means, additive logistic and logistic with treatment interactions. Use training standardisation, natural arm coded 0, programmed 1. Penalise squared coefficients with curvature 4 for main effects and 16 for interactions on the summed logistic loss. Leave intercept and assignment free. Empty cells fall back to arm means. Choose the larger probability, randomise ties equally.
* Paired difference in held-out Brier loss versus arm means. Primary contrast in policy value versus selecting the better training arm for everyone, augmented inverse probability weighting with the same additive outcome nuisance for every rule and observed stratified allocation fractions. Report paired normal intervals using the two independent test arms conditional on training. Include a second estimate with training arm means as nuisance. Compare recommendations with the reference. No clinician intervention or utility beyond the specified outcome is inferred.
* Report every model and both endpoints. Marginal intervals are descriptive. Also give a simultaneous Bonferroni sensitivity across 12 contrasts (two outcomes, three alternative rules, two scores). No selection of a winner from repeated splits.
