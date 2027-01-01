# Did both reports of the same agomelatine trial count?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAGO_PAIR.md). Please use public evidence only.

The [2018 review](https://pubmed.ncbi.nlm.nih.gov/29477251/) reports unusually informative numbers in its appendix. For both response and all-cause withdrawal, the precision of the direct agomelatine–placebo comparison closely matches a calculation counting **all 13 workbook records**. Two describe the same 222 participants. No smaller subset matches that precision under either of two calibrations.

This strengthens the [protocol linkage](C1763.md) with evidence about the published direct analysis. The [network sensitivity analysis](NET_DROP.md) still depends on an assumption about the separate Bayesian model. We have no run log showing which records entered that model.

## What the appendix lets us check

The table gives the log odds ratio for agomelatine versus placebo followed by its standard error. The last column keeps one copy of [ISRCTN57507360](https://www.isrctn.com/ISRCTN57507360). Either copy gives the same binary counts.

| Direct outcome, linked PDF sheet | Printed | All 13 records | Keep 12 |
|---|---:|---:|---:|
| [Response](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=161) | 0.441580 (0.085958) | 0.441657 (0.085981) | 0.417724 (0.088641) |
| [All withdrawals](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=165) | −0.141750 (0.099030) | −0.142587 (0.099030) | −0.102762 (0.102490) |
| [Remission](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=174) | 0.274214 (0.100808) | 0.255153 (0.101216) | 0.239505 (0.103516) |
| [Adverse-event withdrawals](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=178) | 0.036834 (0.177178) | 0.042962 (0.176646) | 0.034534 (0.184939) |

The secondary outcomes fit less well. For adverse-event withdrawals, the point estimate alone is closer with one copy. The two primary outcomes share participants and cannot be treated as independent confirmations. Neither primary direct estimate reverses direction or changes whether its approximate 95% interval includes zero.

## Why the standard errors discriminate

[Code](agopair.py) checks the [workbook](https://doi.org/10.17632/83rthbp8ys.2) and appendix hashes. It pools doses within each ID, uses randomised denominators and sums reciprocal cell counts for the sampling variance. A zero cell triggers a half-count correction throughout that study. Each direct contrast receives weight 1/(sampling variance + between-study variance). The pooled standard error is the reciprocal square root of the sum of weights. Removing any record increases it at fixed variance.

The single mirtazapine–sertraline trial supplies an external estimate of between-study variance by subtracting its sampling variance from the squared direct standard error on the following PDF sheet. Response and withdrawal give 0.03805 and 0.03366. A second single-trial comparison, agomelatine–duloxetine, gives 0.03805 and 0.03320. With either calibration, the full set misses each primary standard error by less than 0.0003. Every other subset of the 8,191 nonempty possibilities misses by more than 0.001. These are descriptive gaps chosen after inspection.

Even the most precise set keeping only one copy would require variances of about 0.03258 and 0.02596 to match the published standard errors. A substantially different variance model, arm selection or handling of multi-arm trials could change the reconstruction. The subset search covers whole workbook IDs only. It establishes neither intent nor a change in patient care.
