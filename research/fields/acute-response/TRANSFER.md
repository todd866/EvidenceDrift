# Can the earlier trials pick the winner in a later trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTRANSFER.md). Please use public evidence only.

We tested a simple decision rule on the [open GRISELDA workbook](https://doi.org/10.17632/83rthbp8ys.2) underlying the [522-study review](https://pubmed.ncbi.nlm.nih.gov/29477251/). This is a retrospective test of direct comparisons. It does not evaluate that review's network model, a trained AI, or individual treatment effects.

## Two decisions with very different results

[The rule](transfer.py) picks the higher mean response rate from earlier publication years for that exact pair of drugs. The target is the sign of the observed difference in a later trial. Both endpoints must be numeric. We exclude undated studies, comparisons within a drug and same-year training. Dose labels collapse to drug names. We average dose contrasts within trial and pair, then weight earlier trials equally. No outcome is borrowed from another drug pair. The publication year is a proxy for availability. This retrospective dataset may contain information extracted later.

| Later comparison | Correct signs | Pairs | Study IDs | Response gain over equal random choice, percentage points |
|---|---:|---:|---:|---:|
| Two active drugs | 64/124 | 44 | 121 | +0.67 (−0.63 to +1.94) |
| Drug and placebo | 201/212 | 19 | 177 | +7.09 (+6.12 to +8.21) |
| Two active drugs, integer counts with both imputation flags zero in each arm | 33/54 | 26 | 53 | +1.34 (−0.11 to +2.54) |
| Same restriction, drug and placebo | 94/102 | 16 | 79 | +6.00 (+4.78 to +7.16) |

Gain is half the chosen minus unchosen observed rate, averaged across later trial-pair predictions. Parentheses are descriptive 2.5th and 97.5th percentiles from 20,000 resamples of whole drug pairs, keeping prediction histories intact. Pairs can share drugs and trials. These ranges omit uncertainty about extraction, selection and future settings. Predicting drug versus placebo is an easier check because always choosing the drug may already perform well. No direct causal comparison of the two trial populations follows.

With the integer and flag restriction plus matching scale-family definitions and recorded week within each comparison, the active result is 26/40 (+1.51 points, +0.09 to +2.67). With only the integer and flag restriction and strictly two-arm trials it is 14/26. Subsetting changes both training and test sets. This cannot isolate an effect of imputation.

Response-based and remission-based picks strictly disagree in 17/124 active predictions. On later remission the response rule gained 0.99 points over a coin and the remission rule 0.68. Their difference (+0.31, pair resampling −0.49 to +1.20) gives no clear case that optimising response harms remission.

## What changes inside the same experiment?

[The screen](cross.py) examines every cross-drug arm pair before averaging doses or filtering years. It compares events per randomised participant. Observed reversals are strict sign changes. A tie counts in the denominator only.

| Comparison | Both endpoints available | Opposite signs | At least five percentage points each way |
|---|---:|---:|---:|
| Active | 275/314 | 58 | 2 |
| Drug vs placebo | 391/451 | 40 | 2 |
| Active, integer counts and zero flags | 150 | 38 | 1 |
| Drug vs placebo, integer counts and zero flags | 183 | 22 | 1 |

The five-point margin is illustrative. Among the 150 active comparisons, 106 also matched the definition and timing screen and 22 reversed. None of those 22 cleared the margin. Zero flags do not exclude original trial imputation.

[Lean](Choice.lean) proves the incompatibility of strict opposing optima given true common-denominator scores. Sample rankings alone cannot establish those premises. For integer, zero-flag counts we require evidence for both directions using the larger one-sided Fisher p-value, doubled for choosing either orientation, capped at one. No comparison passed even before adjusting across trials (minimum active .653, placebo .445). This conservative intersection test needs no independence between endpoints. Lack of power remains possible.

A different question is whether the two risk differences differ. Without linked outcomes, the variance of their difference depends on unknown overlap. Under independent arm samples, the estimated within-arm variance of the difference of means is (R+M−2B−(R−M)²/N)/(N(N−1)), with B the joint count. At the greatest feasible overlap 8/38 active reversals exceed 1.96 estimated standard errors, at the least overlap zero do. These are exploratory bounds allowing arbitrary overlap, without assuming the outcomes nest or correcting for selection.

Working note. Independent review pending.

[What happens when the entire earlier treatment network informs the choice?](NETWORK.md)
