# How much do repeated trials change antidepressant comparisons?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNET_DROP.md). Please use public evidence only.

The clearest effect is on how certain a reader might feel about a small difference. In the [2018 review](https://pubmed.ncbi.nlm.nih.gov/29477251/), the odds of stopping treatment for any reason looked lower on agomelatine than on vilazodone. Removing one repeated agomelatine record moves the upper limit past 1 in two calculations. A third leaves it just below 1. All three still favour agomelatine on the point estimate.

| Agomelatine vs vilazodone, all-cause withdrawal | Before, odds ratio (95% interval) | One record per protocol |
|---|---:|---:|
| [Published table](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=150) and approximate projection | 0.740 (0.550–0.990) | 0.755 (0.560–1.011) |
| Workbook refit, fixed heterogeneity | 0.747 (0.567–0.983) | 0.762 (0.578–1.004) |
| Workbook refit, heterogeneity estimated again | 0.749 (0.575–0.975) | 0.764 (0.586–0.995) |

The first row assumes both records contributed to the published network. [The protocol audit](C1763.md) establishes that CL3-20098-070 and Heun 2013 describe the same participants. Inclusion of both in the original model remains unconfirmed. The evidence for dual inclusion is stronger for C-1763, where two records reproduce the direct estimates. Removing the extra C-1763 entry alone leaves the projected agomelatine–vilazodone result unchanged to four decimals.

## What survives

In the fixed-heterogeneity workbook analysis, deleting both extra records moved every drug's odds ratio against placebo by at most 1.14% for response and 2.00% for withdrawal. Agomelatine against placebo for withdrawal went from 0.839 (0.724–0.973) to 0.856 (0.737–0.995). Across 231 pairs, zero response intervals and two withdrawal intervals changed whether they excluded 1. The other withdrawal pair was agomelatine versus venlafaxine. With heterogeneity re-estimated, one response and two withdrawal classifications changed. Only agomelatine versus venlafaxine changed in both refits, and its projected published interval still excludes 1.

Venlafaxine rose from sixth to fourth by response point estimate in the fixed refit and fifth to fourth with estimated heterogeneity. The [published response table](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=148) already puts it ahead of paroxetine and milnacipran. These rank movements depend on the starting model. No change in clinical guidance has been established. All pairs were screened, so individual threshold crossings are exploratory.

## How the calculations differ

[Code](netdrop.py) checks the [workbook](https://doi.org/10.17632/83rthbp8ys.2) and appendix by SHA-256. It removes the IDs starting on rows 620 and 54 separately and together, retaining Benkert and the protocol entry. Keeping Szegedi instead of Benkert gives the same two fixed-refit withdrawal crossings. Each analysis starts with both pairs present by assumption.

* The independent fit pools doses within drug and ID, uses numeric counts including fractions, skips arms missing counts or denominators and adds 0.5 to all cells of a study with a zero cell. It models log odds contrasts with shared reference-arm variance and a common random effect with half-variance covariance across contrasts. It uses 473 response and 464 withdrawal IDs, compared with 432 and 422 trials reported in the article. The exact licensed-dose filter remains unresolved. Median absolute log odds differences from the 21 published placebo comparisons were 0.013 and 0.011, with maxima 0.095 and 0.072. These discrepancies can exceed the removal effects.
* Fixed fits use between-study standard deviations 0.21 and 0.20 respectively. Restricted maximum likelihood gave 0.190 to 0.190 and 0.181 to 0.180. Intervals in both refits are normal approximations conditional on heterogeneity.
* The projection infers variances from printed log credible interval widths divided by 3.92 and squared. Each covariance is half the sum of two marginal variances minus the contrast variance. It subtracts each removed study's precision and weighted effect contribution, then applies changes in centre and width to each printed interval. Rounding, posterior shape and model differences limit precision. Bounds printed as 1.00 are ambiguous. The code checks that removing nothing changes no classifications and that the same subtraction on the independent fixed model agrees with direct refitting to absolute tolerance 1e-10 for coefficients and covariance. That checks the algebra only. The original Bayesian fit has not been reproduced.
