# Independent check with observed survey records

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fobserved_plan.md). Please use public evidence only.

Plan written after reading [the variable dictionary](https://search.r-project.org/CRAN/refmans/mlmRev/html/Contraception.html), before accessing the records. This is an internal prospective analysis plan. The study is distinct from Malawi. No attempt to reconstruct identity or pool surveys.

Use all complete records from mlmRev Contraception. Outcome is current nonuse, exposure urban residence, strata number of living children (0, 1, 2, 3+). District defines held-out groups. Keep the survey's original coding. Exclude age to preserve the binary by four-level comparison. No causal or policy interpretation.

1. Hide the three-way table. Keep all pairwise margins. Count possible completions by dynamic programming. Compute sharp integer ranges for the urban minus rural nonuse difference in each stratum. Check the observed table against these ranges. Verify directly that a different feasible allocation produces the same additive logistic fit.
2. On the actual observations compare additive stratum intercepts plus one urban coefficient against separate probabilities for each of eight cells. Primary metric is mean held-out negative log likelihood (natural logs), leaving one district out at a time and weighting each observation equally. Secondary metrics are Brier score, district-equal log loss and number of districts favouring each model. Also report in-sample log loss. If any training cell is pure or absent, report the issue and use a half-event and half-nonevent in every training cell for both fits throughout.
3. Report the result regardless of direction. A held-out loss increase for the interaction model would count against the proposition that recovering extra interactions necessarily improves predictions. This test does not establish performance in another country or a causal treatment effect.
