# Did students with higher anxiety return at the same rate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOFBOUNDS.md). Please use public evidence only.

The [OurFutures Mental Health trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12702296/) reports 202 of 773 students with elevated baseline anxiety (GAD-7 at least 10). [Supplementary Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12702296.1/mmc1.pdf#page=5) shows anxiety follow-up for 355 of 497 programme students (71.4%) and 201 of 287 controls (70.0%). These are students with at least one follow-up, which can be earlier than the primary three-month visit.

**Those rates leave the direction of the follow-up gap among higher-scoring students undetermined.** Here are two mathematical examples using the same baseline distributions. Neither is a reconstruction of student records.

| Synthetic example | Programme, elevated | Control, elevated | Programme minus control |
|---|---:|---:|---:|
| A | 52/103 | 99/99 | −49.51 percentage points |
| B | 96/103 | 55/99 | +37.65 percentage points |

## What stays fixed

Both examples match all four published baseline GAD-7 means and sample standard deviations to two decimals. We fixed an entire synthetic score histogram for each row, which imposes more constraints than just fixing its mean and spread.

| Group | Published mean (SD) | Assumed number with baseline score |
|---|---:|---:|
| Programme | 5.56 (5.48) | 490 |
| Control | 7.51 (6.52) | 283 |
| Any anxiety follow-up | 6.50 (5.95) | 550 |
| No anxiety follow-up | 5.71 (5.95) | 223 |

The first two rows partition the same 773 scores as the last two. The trial reports 784 baseline participants. We assign the remaining 11 missing scores to programme returners, programme nonreturners, control returners and control nonreturners as 4, 3, 2 and 2 respectively. This allocation and the split of the 202 elevated scores into 103 and 99 are assumptions. Both examples keep them fixed. So are the 151 elevated returners across both arms.

## Why the ambiguity survives

At a given score let p and c count programme and control students and f count returners. Programme returners can number anywhere from max(0, f − c) to min(p, f). The [integer check](ofbounds.py) constructs every attainable total separately below and above the threshold. Across elevated scores the programme can have 52 through 96 returners. Across lower scores it can have 220 through 359. For every elevated count x in that range, 351 − x is feasible below threshold. Adding the four returners missing a baseline score recovers the published 355.

[Lean 4.34.1 with Std](OfBounds.lean) verifies the per-score constraint, addition of integer intervals without gaps, the conditional range and both directions of the comparison. Python checks the histogram inputs, exact rounding inequalities and every allocation total. The range is sharp for this constructed set of margins only. The extremes illustrate logical possibilities, without assigning them probabilities.

We used Table 1 baseline anxiety statistics, the elevated count in Results and the anxiety block of supplementary Table 2. We did not fit the regression models, impose school or demographic distributions, or match later symptom values. This test cannot establish biased attrition, individual improvement or a treatment effect. A single additional table crossing trial arm, baseline threshold and visit-specific response, with missing scores shown separately, would answer the retention question directly. Paired symptom changes require additional observations. See the [school withdrawal and model comparison](OFARMS.md).
