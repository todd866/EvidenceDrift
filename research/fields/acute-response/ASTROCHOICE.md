# Which astrocytoma model does Figure 3 validate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FASTROCHOICE.md). Please use public evidence only.

The [November 2026 PLOS ONE paper](https://doi.org/10.1371/journal.pone.0359523) describes selecting a ten-gene model from 101 candidates. We could not recover a consistent choice from the model name, the reported selection criterion and the deposited gene lists. This case came from the [230-paper screen](HOLDSCREEN.md).

## The highlighted row does not win on the stated mean

The [Figure 3A caption and image](https://journals.plos.org/plosone/article/figure?id=10.1371/journal.pone.0359523.g003) identify Lasso + CoxBoost as the winner and give 0.72 as its mean concordance. The highlighted row has 0.72 in the REMBRANDT column. Its mean column reads **0.695**.

| Figure 3A | REMBRANDT | CGGA | Displayed mean |
|---|---:|---:|---:|
| StepCox forward + RSF | 0.85 | 0.58 | 0.715 |
| RSF | 0.85 | 0.58 | 0.715 |
| Lasso + RSF | 0.84 | 0.56 | 0.700 |
| Lasso + CoxBoost | 0.72 | 0.67 | 0.695 |

Allowing half a hundredth either way on each cohort score gives an upper bound of 0.700 for the highlighted mean and a lower bound of 0.710 for the first row. Rounding cannot reverse their order. The highlighted model has a smaller gap between cohorts, a plausible reason to prefer it under another criterion.

## The ten genes cannot be recovered from the named row

The Methods point to S1 and S2 for performance metrics. [S1](https://doi.org/10.1371/journal.pone.0359523.s001) contains six cell-type summaries. [S2](https://doi.org/10.1371/journal.pone.0359523.s002) contains 54 ranked pipelines, gene counts and lists, with no cohort performance columns. Its rank field places Lasso+CoxBoost at 12. The file alone does not establish what determined that order.

* Figure 3C plots ten genes. The named S2 row contains eight. Six are shared.
* ELOF1, PLCB1, RAB3C and ZMIZ1 appear only in the figure in this comparison. SCAMP5 and TNR appear only in the spreadsheet row.
* Across 54 rows we found 14 distinct gene sets and zero exact matches to Figure 3C. Different pipelines can legitimately use the same features.

A separate fit or a different reporting stage could account for the lists. The missing link is a mapping from the plotted genes to the fitted coefficients and scores used for the survival curves. The discrepancies do not by themselves determine whether the survival associations reproduce.

## Was CGGA held back?

The model-development Methods describe ranking algorithms using mean concordance across REMBRANDT and CGGA. They also describe CGGA as used only for final evaluation. If CGGA helped choose the pipeline, it cannot independently test that choice, even if all coefficients were fitted in REMBRANDT. A dated selection record and a complete candidate-by-cohort table would distinguish those possibilities.

The [checker](astrochoice.py) pins the journal workbooks and [figure image](https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0359523.g003). The S2 copy from [PMC](https://pmc-oa-opendata.s3.amazonaws.com/PMC13773281.1/pone.0359523.s002.xlsx) matched the journal bytes. Figure labels were read visually and transcribed. The code checks their arithmetic and compares them with every row. GLM separately checked the rounding question using the transcribed values. Independent visual review is welcome.
