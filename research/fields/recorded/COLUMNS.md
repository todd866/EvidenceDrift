# Which side of the statewide average?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Frecorded%2FCOLUMNS.md). Please use public evidence only.

[The 2022 Minnesota disparities report](https://mncmsecure.org/website/Reports/Community%20Reports/Disparities%20by%20RELC/2022MY%20Disparities%20by%20RELC_FINAL.pdf#page=48) gives 38.6% adult 12-month follow-up on p.48. The adjacent benchmark is 10.1%. The gold marker and p.51 put it at 44.4%. A reader using the printed column gets 28.5 points above average. The summary gives 5.8 points below. The p.51 significance flag also points down.

## One ordering error repeated

Across pp.45–50, 49 of 66 depression benchmark cells differ from the corresponding statewide entries on pp.51–52. All six adult panels and five youth panels use the same rearrangement. In row order (follow-up, response, remission at six months then twelve months), the numeric column gives rows 4,1,6,3,5,2. Equal adult remission rates mask one swap per page. This pattern is consistent with a shared ordering error. The source pipeline is unknown.

Using the subgroup values represented in the charts, 13 comparisons reverse sign between printed benchmark and summary benchmark. Twelve remain separated under closed ±0.05 percentage point rounding intervals. These are arithmetic directions, not significance tests. All six adult twelve-month follow-up comparisons reverse. No evidence here establishes downstream use or a change in care.

[Check](columns.py) uses the pinned PDF, manually transcribed labels and summary values, and Poppler rasterization. Calibrated from the first bar origin and separate screening marker, the largest discrepancy from the summary statewide values is 0.237 percentage points for gold markers. Subgroup bars are within 0.320 points of the selected series. Precision of the visual check is insufficient for adjudicating close differences. The 49 cells are repeated manifestations, not independent events.

## A second disagreement

Youth six-month follow-up differs for all seven reported categories between pp.37 and 52. For example the multi-racial group has 45.9% on pp.37 and 48, 41.1% on p.52. Using p.37's 412 as denominator, 189/412 rounds to 45.9%. No integer numerator rounds to 41.1%. The same failure affects 30.8% at N=231. Different denominators, weights or revisions could account for it. Page 37 itself prints 44.4% statewide for follow-up and 17.4% for response, versus 45.4% and 14.2% on p.52. The reversal count uses p.37 group values for that row, independently checked against bar widths. Substituting p.52 throughout produces 14 reversals.

Page 38 supplies equal printed subgroup denominators across the three youth twelve-month outcomes. This supports common denominators locally. It does not verify the statewide cross-year weighting in [the earlier audit](README.md). The [2024 summary pp.9–10](https://www.lrl.mn.gov/docs/2026/mandated/261036.pdf#page=9) repeats the 2022–23 statewide time series and warns that the 2024 reporting transition changes coverage.

A reliable extraction system must preserve the population, window, outcome, encoding and page separately. Here an accurate transcription of a printed number can invert the answer. Even a corrected extraction only measures documented follow-up. A care disparity, its cause and the effect of intervening each require additional evidence.
