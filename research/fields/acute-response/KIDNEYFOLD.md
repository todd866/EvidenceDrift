# Does the same kidney cancer model win when the evaluation cohorts stop voting?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FKIDNEYFOLD.md). Please use public evidence only.

No. In a [29 December 2026 clear cell renal cell carcinoma study](https://doi.org/10.1371/journal.pone.0351905), the original winner came 14th in a second selection exercise. The authors explain the change and publish the scores, including the failures. That makes this an unusually useful comparison for our [oncology screen](HOLDSCREEN.md).

## What the authors changed

Figure 6B ranked 117 pipelines using the average survival concordance across TCGA validation and E-MTAB-1980. CoxBoost + GBM won 0.735 to 0.730. Both cohorts helped choose the winner, so neither independently tested that choice.

In the additional analysis the authors describe repeating screening, selection, fitting and tuning inside five training splits of 354 TCGA patients with 118 events. They restricted the gene pool to 107 measurable across all three matrices. StepCox forward + Ridge won on mean held-out concordance (0.66865 versus 0.65780 for the runner-up). CoxBoost + GBM scored 0.64449.

The refitted winner scored **0.7143 internally and 0.5576 externally**. The same equal-cohort averaging rule gives 0.6359, about 0.099 below the original reported winner. That difference cannot isolate selection bias. The pipeline changed, and both cohorts had already informed the original work. Concordance measures survival ordering. These scores do not tell us whether acting on a prediction helps patients.

## What we found in the workbook

The [aggregate checker](kidneyfold.py) reads only Model selection and Locked performance in [S5](https://doi.org/10.1371/journal.pone.0351905.s006). The journal and PMC copies matched byte for byte. It reproduces the means and sample standard deviations of all 117 rows and checks the complete ranking up to ties. We did not refit the models.

* **98 complete pipelines give 62 distinct five-score profiles.** Equal scores can conceal different patient rankings. Counting model names exaggerates the variety visible in this table.
* **All 19 incomplete rows share one failure.** Each starts with the RSF filter and lacks fold 5. The authors report too few genes passed. Even the strongest incomplete row would need 0.85146 there to tie, above the observed fold maximum of 0.72536. All 19 could mathematically win if assigned 1. A failed fit has no such score.
* **The revised winner survives all five single-fold deletions.** Its ranks on individual folds are 69, 10, 2, 1 and 1. Moving 12.39 percentage points of weight from fold 4 to fold 2 brings GBM level. This is the smallest total variation distance to any rival tie. Each unit shifted reduces the margin most when moved from the largest advantage to the largest disadvantage.
* Across all 3,125 ordered draws of five folds with replacement, the winner stays first in 1,552 and loses in 1,573. Fifteen pipelines ever reach first place including ties. These are stress tests on fixed scores. The training sets overlap and draws repeat folds. The fraction is no estimate of replication probability.

The five folds are arbitrary partitions. We cannot turn rank 69 into a patient subgroup or explain the external drop from this workbook. The next discriminating evidence would be paired predictions for both locked pipelines in a fresh cohort, with censoring and follow-up recorded. That would show which patient pairs change order and whether those changes cluster where a real treatment decision is made.
