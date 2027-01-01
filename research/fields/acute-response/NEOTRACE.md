# Does making more tumours disappear predict how much longer patients live?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNEOTRACE.md). Please use public evidence only.

In [NeoALTTO](https://clinicaltrials.gov/study/NCT00553358?tab=results), women with a complete pathological response had a much better prognosis. That observation alone cannot tell us how survival changes if we switch treatments to increase the response rate.

| Question | Population | Registry result |
|---|---|---|
| Did adding lapatinib to trastuzumab increase breast response? | Randomised arms, outcome 1 | 78/152 versus 44/149, a 21.8 percentage point difference |
| Did adding it improve overall survival? | Same arms, outcome 11 | 26 versus 32 deaths, HR 0.788 (95% CI 0.46–1.34) |
| Did patients who cleared disease in breast and nodes live longer? | All arms, 30-week landmark, outcomes 14–15 | 15/137 versus 70/283 deaths, HR 0.366 (0.20–0.63) |

The third row conditions on a response measured after treatment. It excludes 35 of the 455 randomised patients, uses a different response definition and compares patients across arms. The second row remains compatible with benefit and harm. The death counts are descriptive and ignore censoring. We took the hazard ratios from the registry. Group IDs change meaning between outcomes, so we matched by arm name.

## A test across trials

[Conforti et al.](https://www.bmj.com/content/375/bmj-2021-066381) already found weak trial-level surrogacy. We reanalysed the 67 printed comparisons in [supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.ww1.pdf). For each held-out trial group, fit a line predicting log survival hazard ratio from log response risk ratio on all other groups. Compare squared prediction error against predicting the training-set mean log hazard ratio. A score of zero means no improvement. The percentage below is the reduction in pooled squared error, not a percentage of patients helped.

| Fit and evaluation | Disease-free survival family (67 comparisons, 54 groups) | Overall survival (59 comparisons, 48 groups) |
|---|---:|---:|
| Weight by printed sample size | 11.23% | 4.40% |
| Equal weight per comparison | 24.20% | 20.26% |
| Sample weights, substitute node-inclusive NeoALTTO ratios | 11.19% | 4.30% |
| Sample weights, omit GeparDUO | 16.58% | 8.18% |
| Sample weights, invert GeparDUO response ratio only | 17.64% | 10.61% |
| Sample weights, invert both GeparDUO ratios | 11.64% | 7.30% |

Each fold keeps related comparisons together, including shared controls and factorial arms. The [checker](neotrace.py) lists the row groupings. Sample weighting still counts some patients across multiple contrasts. Equal weighting gives small comparisons more influence. Neither weight models the full covariance. The disease-free column follows the review's grouping of different intermediate endpoints. Estimates are rounded and historical. This exercise tests prediction of reported treatment effects, not individual prognosis or optimal care.

Our sample-weighted in-sample R² values are 0.155 and 0.093 versus 0.14 and 0.09 in the review's sample-weighted sensitivity analysis. We have not explained the first difference. The authors' main analysis used event weights. Their reported cross-validated values of 0.07 and 0.02 use a different analysis.

## Two checks on Table S1

**Which tissue had to be clear?** Rows 29–30 label NeoALTTO as breast and lymph nodes. The printed response ratios 0.84 and 1.74 reproduce breast-only counts (38/154 and 78/152, each against 44/149). The [original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705192/) separates the two definitions. For the node-inclusive comparison it excludes 15 patients, reports 20.0% and 27.6% for the single agents and a 19.3 percentage point gain over trastuzumab for the combination. Assuming crude proportions and nearest-tenth rounding, only one integer allocation fits (30/150, 40/145, 68/145). This implies ratios 0.725 and 1.70. The later landmark cohort is a different denominator. Changing the two inputs makes little difference to the broader result.

**Which treatment is in the numerator?** Row 52 lists AT as experimental and AC-T as control. The [GeparDUO report](https://pubmed.ncbi.nlm.nih.gov/15837982/) gives 7.0% versus 14.3% in that order. The printed 2.04 corresponds to the reverse. The [follow-up](https://ascopubs.org/doi/10.1200/jco.2010.28.15_suppl.537) and table did not establish the coding of both survival estimates for us. We therefore show alternative orientations and deletion as sensitivity checks. None is asserted to be the definitive correction.

The endpoint labelling warrants clarification. The review's central warning survives these checks. A treatment can change the fraction of complete responders while leaving substantial variation in residual disease, toxicity and later treatment unmeasured. This analysis cannot apportion the observed prediction errors among those mechanisms and sampling noise.
