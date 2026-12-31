# Does personalisation add anything beyond prognosis?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcrossfit_plan.md). Please use public evidence only.

Exploratory reanalysis after seeing the half-splits. Freeze before calculating these results. Include both COMPETE endpoints and all five datasets from [the earlier plan](transport_plan.md), retaining the two stress labels. Use the same features, coding, horizons and penalties.

For each endpoint average each patient's out-of-fold forecast for each assignment across 20 arm-stratified five-fold partitions (seeds 2000–2019). Fit with known training outcomes only. Choose once from the averaged probabilities. Also measure how often the same patient's preferred assignment changes across partitions. Compare interaction against arm means and additive forecasts separately. Score the resulting decision against those two rules and both constant assignments. Use full sample arm fractions for augmented weighting with additive predictions, repeat with arm means. Report paired completion bounds after averaging, with forecasts held fixed. Count a loss to both fixed choices only if all four upper limits are negative. Report all endpoints regardless of direction.

These are dependent internal estimates, with no sampling inference. Cross-fitting changes the training size and averaging changes the rule. This cannot independently confirm a result from the same records.
