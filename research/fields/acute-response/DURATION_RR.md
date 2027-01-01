# What persists after psychotherapy for depression?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDURATION_RR.md). Please use public evidence only.

In a [191-trial review](https://doi.org/10.1002/wps.70065), every one of the 2,084 rows in a dropout sensitivity table gives the same limits for the confidence interval and the prediction interval. These quantities answer different questions. The first describes uncertainty about the average effect. The second usually allows for variation in the true effect across settings. The distinction matters to anyone applying the average in a new clinic.

## What the supplement shows

Two independent PDF readers agreed on every displayed estimate and interval endpoint across four tables of the [version 2 supplement](https://doi.org/10.5281/zenodo.17762196). Each block contains weekly model predictions from 0 through 520. These rows share fitted models. They are neither independent tests nor observed visits.

| Table and PDF pages | Identical pairs of limits | Displayed prediction intervals strictly favoring therapy |
|---|---:|---:|
| G, symptom score, 35–42 | 0/521 | 0 |
| H, symptom score under four dropout scenarios, 43–73 | 0/2,084 | 0 |
| L, response risk ratio, 76–83 | 0/521 | 0 |
| M, response risk ratio under four dropout scenarios, 84–114 | 2,084/2,084 | 801 |

At week 52, L estimates a response ratio of 1.376 with confidence limits 1.28–1.48 and prediction limits 0.77–2.47. In M, assigning zero benefit among dropouts gives 1.04 with **both** intervals at 1.01–1.07. A system reading the labels literally could become more confident about benefit in a new setting under a more pessimistic scenario. Even at week zero, the four M confidence intervals exclude one, while L estimates 1.016 [0.77, 1.35]. Check the time origin and baseline constraints before interpreting that contrast.

Could rounding explain it? Suppose both intervals are symmetric on the log scale with multiplier 1.96 and prediction adds a nonnegative variance. Then the extra standard deviation equals the square root of the difference of squared full log widths divided by 3.92. Allowing each limit ±0.005, the week-52 extra SD lies between 0.2926 and 0.2975 in L and between zero and 0.0121 in the last M block. Rounding alone cannot conceal L-sized variation there under those assumptions. Separate fits could estimate little or zero heterogeneity. A different prediction convention or an export error could also explain the pattern. The fitted variance components, interval code and unrounded output would distinguish these explanations. We cannot infer a copying error or reject the pooled effect from this check.

The paper reports significance through week 133 in the most conservative scenario. Its displayed lower confidence limit exceeds one through week 101, rounds to 1.00 from weeks 102–156 and falls below one thereafter. Week 133 is compatible with that rounding. The table cannot independently confirm the exact cutoff.

## How much of the curve was observed?

The Results count 534 follow-up measurements across 209 comparisons. Only 52 occur beyond one year, 15 beyond two and four in years seven through ten. The Discussion describes 52 and 15 as studies. The measurement counts are upper bounds on distinct contributing trials unless the mapping is one-to-one. Supplement D gives study characteristics without the full study-by-week effect matrix. We could not count within-trial reversals from these grids.

At five years the symptom difference still favors therapy, 0.397 [0.17, 0.62], while the response ratio is 1.143 [0.96, 1.36]. These estimates use different outcomes and models. Crossing a significance threshold in one does not establish disagreement between them.

## Two long follow-ups in Supplement C

The [ten-year older adult study](https://pubmed.ncbi.nlm.nih.gov/38723682/) found higher remission of depressive diagnoses after CBT than after group discussion, 88% versus 54%. The follow-up included 54 people, 59% of the eligible original sample. This is evidence of a favorable long-term comparison with an active control, subject to selection into follow-up.

The [caregiver prevention trial](https://pubmed.ncbi.nlm.nih.gov/25331992/) reported major depression in 10.1% versus 25.0% over year one. The [eight-year report](https://pubmed.ncbi.nlm.nih.gov/31017076/) asked about episodes **since** the year-one follow-up. It found 30.3% versus 26.2%, a nonsignificant difference. Current symptom severity still favored the intervention (d = 0.39). The later diagnosis window excludes the earlier one. The apparent change in direction does not establish harm.

Even granting exact reported percentages and common hypothetical cohorts, we need to know who experienced episodes in both windows. Adding the two percentages and subtracting their unknown overlap gives an eight-year ever-episode risk of 30.3–40.4% under treatment and 26.2–51.2% under control. The possible difference runs from **−20.9 to +14.2 percentage points**. These are logical bounds under simplifying assumptions, independent of sampling error. Actual missingness, changing diagnostic criteria and rounding require further work. [Lean](DurationOverlap.lean) proves every tenth of a point in this range is attainable in that model.

A clinical summary should keep current symptoms, occurrence of an episode during an interval and sustained freedom from episodes separate. The same trial can support one claim while leaving the others unresolved.

[Reproduction check](duration_rr.py) pins the PDF by SHA-256, reads only the identified public Zenodo supplement, compares PyMuPDF and pypdf and checks the two caregiver abstracts against Europe PMC. The main article counts and ten-year abstract were checked manually. No individual records or fitted trial models were available in this audit.
