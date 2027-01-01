# Does a step from 8 to 9 count the same as a step from 3 to 4?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTBRANK.md). Please use public evidence only.

In our reconstruction of [TBCRC049](https://doi.org/10.1038/s43018-026-01120-7), four of ten people improved on three questionnaire totals together at least once. **Count the step from 8 to 9 twice, keeping every other step unchanged, and six qualify.** Every question still has the same weight. Every individual answer retains its rank.

We used 53 follow-ups with [matching dates and cycle labels](TBDATES.md), comparing each with cycle 1. Higher scores mean better throughout. We retained the five quality-of-life ratings and subtracted each of the 22 symptom and six interference ratings from ten. Thus 8 to 9 corresponds to 2 to 1 on the original symptom scale. We require a strict increase in each of the three sums on one visit. This is our exploratory test. The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035468/#Fig6) reports separate best changes.

## Exact bounds for a common scale

Choose one increasing scoring scale for all 33 questions, people and visits. Every adjacent gap can range continuously from 1 to R. Only the ratios matter. The table gives sharp extremes over these scales. The listed steps take size R, all others size 1. Numbers name the upper end of each step.

| R | Minimum people | Steps at minimum | Maximum people | Steps at maximum |
|---|---:|---|---:|---|
| 1 | 4 | Equal | 4 | Equal |
| 2 | 4 | Equal | 6 | 9 |
| 4 | 3 | 1, 6, 7, 8 | 7 | 5, 9 |

For each domain and threshold j, let d be the change in the number of answers at or above j. Multiply each d by the corresponding gap and sum to recover the change in score. Each term lies between min(d, R × d) and max(d, R × d). If all three lower sums are positive on a visit, that person always qualifies. If no visit has all three upper sums positive, that person cannot qualify. The displayed common scales attain both bounds. Including all 71 cycle-matched follow-ups yields the same extremes.

This differs from [changing the importance of questions](TBITEMS.md). At R = 2 changing item weights can reduce the count to three, while changing the spacing alone cannot push it below four.

## How surprising were the trade-offs?

The previous audit found 160 within-person pairs ordered by totals, including comparisons between follow-ups. One visit was at least as good on every domain and better on at least one. Only four also met that test on every individual answer. We asked how much of this follows from the distribution of ratings alone.

Hold each visit's entire distribution of answers fixed within each domain. Imagine removing the question names and matching the answers again. The table counts pairs where the better visit by totals avoids any item loss exceeding the tolerance in original points.

| Allowed loss | Actual question matching | Expected under random matching | Best possible matching |
|---|---:|---:|---:|
| 0 | 4 | 0.58 | 62 |
| 1 | 35 | 3.75 | 136 |
| 2 | 70 | 24.23 | 157 |

**98 of 160 comparisons force a trade-off even without question names.** Another 58 reveal one when actual questions are aligned. Conversely the four comparisons with no decline exceed the random expectation. Finding widespread trade-offs by itself is weak evidence of unusual behaviour.

For the maximum, sort answers within each visit and domain. If a sorted score falls short, there are too few sufficiently high scores for the slots requiring them. Sorting attains the maximum simultaneously across pairs. For the expectation, process the most demanding slot first. Count eligible answers minus those already assigned and divide by the number remaining. Multiply these fractions across slots and domains, then sum across pairs. Pairs can share visits. Linearity of expectation needs no independence between pairs.

The random benchmark destroys item identity and temporal continuity. It is a mathematical comparison, not a clinical model or significance test. The scales were chosen after inspecting these records. Neither the apparent gains nor the trade-offs establish treatment effects or patient preferences.

[Aggregate checker](tbrank.py) · [Lean 4.37.1 proof of the integer gap expansion](TbRank.lean) · [Public workbook archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip). The proof covers the score identity. The checker verifies the counts, bounding inequalities and attaining scales on the workbook.
