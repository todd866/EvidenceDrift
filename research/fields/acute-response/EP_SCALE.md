# Did the questionnaire and interview show different treatment effects?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEP_SCALE.md). Please use public evidence only.

**The absolute reductions differed by 8.71 percentage points. The data leave room for the same proportional reduction on both measures.** These findings can coexist because a positive questionnaire was over three times as common as a positive interview in usual care.

## One trial, two comparisons

[Dennis and colleagues](https://www.bmj.com/content/338/bmj.a3064) randomised 701 mothers to telephone peer support or usual care. At week 12 the [published outcome counts](https://pmc.ncbi.nlm.nih.gov/articles/PMC2628301/) give the following contrasts.

| Endpoint | Peer support | Usual care | Absolute reduction | Risk ratio, peer / usual |
|---|---:|---:|---:|---:|
| EPDS ≥13 | 40/297 | 78/315 | 11.29 pp | 0.54 |
| Short telephone interview | 14/297 | 23/315 | 2.59 pp | 0.65 |

How much of the gap could arise just from unequal frequencies? Apply the interview's proportional reduction to both usual-care rates. The difference in absolute reductions would already be 6.19 points, leaving 2.52 points of the observed gap. Use the questionnaire's proportional reduction as the benchmark instead and the frequency term becomes 7.96 points. These are arithmetic decompositions, without causal attribution.

## Comparing the effects directly

A significant result on one endpoint and a nonsignificant result on another cannot establish a difference between them. We compared the two effects within participants, assuming the same 297 and 315 women supplied both endpoints. The abstract counts 613 follow-ups, one more than the outcome denominators combined. The cross-tabulations are unavailable. We examined every one of the 15 × 24 possible pairs of overlap counts.

| Contrast | Estimate | Narrowest approximate 95% interval | Widest approximate 95% interval | Two-sided p range |
|---|---:|---:|---:|---:|
| Questionnaire absolute reduction minus interview absolute reduction | 8.71 pp | 3.41 to 14.00 | 1.08 to 16.33 | 0.0013–0.0252 |
| Questionnaire risk ratio divided by interview risk ratio | 0.842 | 0.489 to 1.452 | 0.392 to 1.812 | 0.537–0.661 |

Within an arm let a and b be the two positive counts, x their overlap, n the number assessed and d = a + b − 2x. For each woman subtract her binary interview result from her binary questionnaire result. The variance estimate for the mean of that difference is [d − (a − b)²/n] / [n(n − 1)]. For the log ratio of the two rates, the multinomial delta-method variance is d/(ab). Sum arm variances separately for each contrast. Greater overlap narrows both intervals. All calculations use unrounded counts.

## What would weaken that finding?

* **Shared volunteers.** The approximate Wald intervals assume independent women while preserving pairing within each woman. A [companion report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3733102/) identifies 175 active volunteers. At the widest interval, multiplying the peer arm variance alone by 1.783 would bring the absolute interval to zero. Volunteer assignments are needed to estimate any such dependence.
* **Loss to follow-up.** Against randomised totals of 349 and 352, 52 and 37 paired outcomes respectively are unaccounted for here. If all missing pairs agree internally, the absolute contrast stays positive. At least 29 missing pairs disagreeing in the adverse direction are needed to reverse it. For example, 29 additional questionnaire-only positives in peer support, with all remaining missing pairs concordant, suffice. Across unrestricted completions the contrast spans −17.24 to +33.59 points. This concerns the difference between effects, not the questionnaire result alone.
* **Interpretation.** These are exploratory complete-case calculations using simple arm comparisons. The short interview was unvalidated in this form. A smaller absolute reduction in interview diagnoses does not tell us how many women felt better, whether support changed reporting, or whether one measure is superior. The relative intervals are too wide to establish equivalence.

For service planning the absolute difference matters. A programme projecting how many interview-defined cases it could avert cannot substitute the number of positive questionnaires avoided. For a claim that the intervention acts differently on two outcomes, specify the scale before testing and retain the paired data.

[Python](ep_scale.py) checks all overlap pairs, variance formulas and missing-outcome bounds. [Lean](EpScale.lean) verifies the discordant-count ranges and the 29-pair reversal threshold. Statistical assumptions remain external to those proofs. See also [the earlier calibration check](EP_TRANSFER.md) and [the distinction between prevention and recovery](POST_PEER.md).
