# Does knowing that depression scales disagree improve a forecast?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERGAP.md). Please use public evidence only.

Our [one-year follow-up](BOULDERFOLLOW.md) found a large descriptive gap. Of people who improved by at least half on both scales after therapy, 18/33 cleared both thresholds a year later. Among those who cleared just one threshold, 4/18 did. We tested whether telling a model about that disagreement helped it predict an unseen person's outcome.

**The simple disagreement flag made the forecast slightly worse.** A model that knew the assigned therapy, both starting scores and average proportional improvement already predicted mean probabilities of 47.9% and 26.7% for those two groups. Adding a flag for crossing only one 50% threshold increased prediction error in both groups and across the full sample.

## What information did we give the model?

We used the same [psychotherapy trial](https://doi.org/10.1111/bjc.12347) and [pinned scale totals](BOULDERSCALE.md). Each person's proportional improvement was one minus their week-ten score divided by their baseline score, computed separately for interviewer-rated MADRS and self-reported PHQ-9. The reference model used their average. We predicted whether both scales would show at least 50% improvement from baseline one year after therapy.

| Extra information at ten weeks | Brier score | Change from reference | Possible change including missing outcomes |
|---|---:|---:|---:|
| None | .19146 | — | — |
| Exactly one cleared 50% | .19504 | +.00359 | +.00037 to +.00575 |
| Exactly one cleared 75% | .19571 | +.00426 | +.00324 to +.00397 |
| Absolute difference in improvements | .19325 | +.00180 | +.00063 to +.00240 |
| MADRS improvement minus PHQ-9 improvement | .18865 | −.00281 | −.00766 to +.00586 |
| Signed and absolute differences | .19087 | −.00059 | −.00579 to +.00772 |

The Brier score is mean squared error of predicted probabilities, so lower is better. Together, the signed difference and average recover both original improvements. The signed difference gave a small gain on observed outcomes, about 1.5% relative to the reference. The missing outcomes could reverse it.

## Which conclusions travel?

Changing the **target** to a 75% reduction on both scales makes the earlier 50% disagreement flag slightly helpful on observed outcomes (.13085 to .12866). At that target the 75% flag still worsens prediction (.13370). For both targets the signed difference improves the observed score and the absolute difference worsens it across all four tested specifications. This exploratory comparison reuses the same cohort. No external validation or test of treatment selection follows.

The [checker](bouldergap.py) fits logistic regressions with ridge penalty 1 on standardised slopes, leaving the intercept unpenalised. Sensitivities use penalties 0.1 and 10 or add squared average improvement at penalty 1. Each of 119 observed outcomes is predicted with that person excluded from scaling and fitting. We tried these features after looking at this dataset, so holding out individuals does not remove analyst selection.

Of 156 randomised people, 140 had complete ten-week predictors. The remaining 21 of those 140 without later outcomes were scored by models trained on all 119 observed cases. For each missing person we took the smaller and larger change in squared loss over both possible labels and summed across people with predictions fixed. These are bounds for those 140 predictions, not confidence intervals or estimates under refitting. They do not cover the 16 people without predictors. Whether offering extra care on the basis of disagreement would help remains unknown.
