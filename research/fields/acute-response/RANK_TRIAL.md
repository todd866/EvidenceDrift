# How one trial supplies five wins in an antidepressant ranking

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRANK_TRIAL.md). Please use public evidence only.

In the [mtrank tutorial](https://cran.r-project.org/web/packages/mtrank/vignettes/mtrank.pdf#page=3), vortioxetine gets an 87.32% model probability of ranking first for response. Exactly one trial in this example contains vortioxetine. Holding the data fixed and moving the smallest worthwhile odds ratio from 1.20 to 1.25 turns five ties into wins for that drug. Four are indirect. The first-place probability rises from 20.15% to 87.32%.

This is a property of a published teaching example. It says nothing directly about a patient's probability of recovery. The tutorial itself plots sensitivity to the threshold. Here we trace the jump to individual contrasts and their shared source.

## Why a higher bar produces more wins

Under the [default rule](https://github.com/cran/mtrank/blob/7adaae1a5fafa117b4ad60f7baf7eed767edefaf/R/tcc.R#L195-L250), drug A wins if its estimated response odds ratio exceeds the threshold and its lower 95% confidence bound exceeds the reciprocal threshold. Otherwise the pair ties unless B wins by the same rule. A higher threshold raises the first hurdle and lowers the second.

| Vortioxetine versus | Estimated odds ratio | 95% interval |
|---|---:|---:|
| Venlafaxine | 1.395 | 0.829–2.346 |
| Milnacipran | 1.479 | 0.826–2.649 |
| Nefazodone | 1.587 | 0.824–3.057 |
| Duloxetine | 1.453 | 0.822–2.568 |
| Paroxetine | 1.393 | 0.809–2.400 |

All five estimates exceed both thresholds. Every lower bound lies between 0.800 and 0.8333. At 1.20 each comparison ties. At 1.25 all five favour vortioxetine even though every interval includes 1. The lead switches from escitalopram to vortioxetine just above 1.2062, when the venlafaxine comparison changes. Nine other preferences elsewhere become ties over the full range.

Study 516 supplies the sole link, 139 responses among 213 on vortioxetine versus 132 among 230 on venlafaxine. The five fitted log odds ratios have pairwise correlations of 0.754 to 0.956 under the fitted network covariance. The [ranking step](https://github.com/cran/mtrank/blob/7adaae1a5fafa117b4ad60f7baf7eed767edefaf/R/mtrank.R#L103-L152) takes preferences as input. That covariance is absent from the preference table. Reading the five wins as five independent replications would be a mistake.

Using the package's alternative rule that also requires the interval to exclude 1 leaves escitalopram first at both thresholds. Vortioxetine's model probability is 4.75% and 4.96% respectively. Neither rule establishes the best treatment for a particular patient.

## What the repeated record changes

At 1.25, removing ID 272 or 279 from [the repeated C-1763 protocol](TEACHING.md) changes two or three of 153 pair decisions respectively. Both make mirtazapine versus fluoxetine a tie (1.272 falls to 1.248 or 1.240) and favour amitriptyline over fluvoxamine (1.249 rises to 1.253 or 1.254). Removing 279 also turns mirtazapine versus clomipramine into a tie. The lead survives both deletions, with vortioxetine at 87.67% or 87.85%. The larger sensitivity here comes from the decision rule.

## Checks and limits

[Independent Python reconstruction](ranktrial.py) pins the tutorial PDF and [179-ID dataset](https://github.com/cran/mtrank/blob/7adaae1a5fafa117b4ad60f7baf7eed767edefaf/data/antidepressants.rda) by SHA-256. It uses inverse-variance network regression with shared-arm covariance, a half-cell correction in studies with a zero, a common method-of-moments heterogeneity variance and normal intervals. It refits after each deletion. The ranking model fits paired wins and ties with a Davidson likelihood and half a win and loss against a reference item per drug. It normalizes exponentiated abilities across drugs.

All 51 printed bupropion forest values match within half a unit of the last decimal. Across 18 drugs the maximum absolute differences are 0.000089 for log ability and 0.000047 for first-place probability. These checks anchor the baseline. The sensitivity runs are independent reconstructions. We did not run the original R session, evaluate other clinical endpoints or identify a prescribing guideline using this ordering.
