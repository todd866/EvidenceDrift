# Six recurrent heart attacks versus none. Why does the review show protection?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRECURRENT_MI.md). Please use public evidence only.

[Wan et al., BMC Psychiatry (2025)](https://doi.org/10.1186/s12888-025-06843-y) report fewer recurrent heart attacks and revascularisations with antidepressants. The abstract grades cardiac evidence as low certainty. Both headline numbers come from sensitivity analyses **after excluding Fehr**, as the main text explains. Before exclusion both intervals included 1. The question here is whether the remaining rows support the interpretation.

## The trial behind 59.60% of the weight

[Figure 5C](https://pmc.ncbi.nlm.nih.gov/articles/PMC12020291/#Fig5) gives van Melle et al. a recurrent infarction hazard ratio of **0.79 (0.69–0.96)**. Reference 26 is [MIND-IT, Table 5](https://doi.org/10.1192/bjp.bp.106.028647). At 18 months it reports **6/196 intervention versus 0/118 usual care**. The observed risk difference is +3.06 percentage points. Six events are too few to infer that treatment caused harm. The direction and precision of the review entry need an explanation.

The same trial supplies 49.29% of [Figure 6C](https://pmc.ncbi.nlm.nih.gov/articles/PMC12020291/#Fig6), labelled repeat PCI, with HR 0.82 (0.68–0.98). Table 5 counts 11 versus 8 revascularisations, combining angioplasty and bypass surgery. That endpoint does not isolate repeat PCI.

**Precision check.** For a conventional unweighted first-event Cox fit with binary assignment, no ties and model-based Wald intervals, each event contributes at most 1/4 information about the treatment coefficient. Even allowing rounding, both rows imply a log standard error below 0.10. The wider case gives log(0.985/0.675)/3.92 = 0.0964. This needs at least 400 events, exceeding even the 331 randomized. [Lean](RecurrentMI.lean) verifies the conditional counting argument and the crude direction. The information bound is an explicit premise. Other estimators require their own derivation.

## A second problem in the same pool

* [Berkman et al.](https://jamanetwork.com/journals/jama/fullarticle/196763) randomized ENRICHD participants to a psychosocial care strategy or usual care. Medication was available within care. The 0.90 estimate concerns assignment to that strategy. The 0.94 estimate in Figure 6 is for revascularisation procedures.
* [Taylor et al.](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/208766) analysed SSRI use within ENRICHD. The 0.53 estimate is an adjusted exposure association. Wan Table 1 labels the study an RCT. The drug exposure was not randomized. Together the two rows carry 35.07% of Figure 5C. They reuse participants for different questions, so treating them as independent needs justification.
* [Glassman et al.](https://jamanetwork.com/journals/jama/fullarticle/195184) report a **risk ratio** of 0.70 (0.23–2.16) for 5 versus 7 infarctions. The review labels it HR. [Kim et al.](DEPACS.md) report a hazard ratio over much longer follow-up. Matching numerical scales do not make the time horizons or measures interchangeable.

## Which choices change the result?

The [reconstruction](recurrent_mi.py) uses inverse variance weights on log ratios with SE = log(upper/lower)/3.92. It reproduces both panel C estimates and all printed weights. The rows below deliberately retain the review's method and labels to locate sensitivity. They are **not** corrected treatment effects.

| Rows retained from panel C | Ratio | 95% interval |
|---|---:|---:|
| Recurrent MI, all five | 0.787 | 0.693–0.894 |
| Without Kim | 0.800 | 0.702–0.911 |
| Without Taylor | 0.808 | 0.708–0.921 |
| Without MIND-IT | 0.783 | 0.641–0.957 |
| Without MIND-IT and Taylor | 0.840 | 0.675–1.044 |
| Without MIND-IT and Berkman | 0.551 | 0.378–0.803 |
| Repeat PCI, all three | 0.858 | 0.755–0.975 |
| Without MIND-IT | 0.896 | 0.749–1.073 |

Keeping the randomized ENRICHD strategy comparison gives a different answer about statistical significance from keeping its observational drug comparison. Neither is a randomized drug contrast. Allowing every displayed input to vary by half a last decimal place, conservative lower bounds on the upper confidence limits are 1.026 for MI without MIND-IT and Taylor and 1.057 for PCI without MIND-IT. Rounding alone cannot restore significance in those analyses.

The decisive missing material is the extraction record for reference 26, including the event definition, analysis population, model and variance. A traceable alternative analysis could change this assessment. We found no basis in the cited table for using either precise estimate. These are later review findings and cannot have caused the wording in the [2023 guideline](DEPACS.md). They do not adjudicate antidepressants' effects on depressive symptoms.
