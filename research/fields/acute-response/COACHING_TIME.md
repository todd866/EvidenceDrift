# How much of the twelve-month depression result was measured at nine months?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOACHING_TIME.md). Please use public evidence only.

**319 of the 542 participants counted in the twelve-month panel come from a trial whose last scheduled survey was at nine months.** The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10964774/) may have grouped visits into windows. A window can be useful, but it cannot establish that an effect persisted to a specific visit.

## Following the last row of Figure 3

The [previous audit](COACHING.md) found two pairs of matching rows in [Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1794/10964774/d3d6d810b994/nihms-1979020-f0003.jpg). Here we checked the remaining twelve-month row, Young 2020, against the [trial](https://mhealth.jmir.org/2020/3/e16665/). Its scheduled surveys were at baseline, three months and nine months. A lower PHQ-9 score indicates fewer depressive symptoms.

| Source | Coaching | Usual care |
|---|---:|---:|
| Baseline | 5.00 | 5.36 |
| Nine months | 4.81 | 5.69 |
| Baseline minus nine months | +0.19 | −0.33 |
| Review, twelve months | +0.19 | −0.33 |
| Trial change table, nine months, oriented to improvement | +0.34 | −0.33 |

The [control](https://pmc-oa-opendata.s3.amazonaws.com/PMC7076411.1/mhealth_v8i3e16665_app3.docx) and [coaching](https://pmc-oa-opendata.s3.amazonaws.com/PMC7076411.1/mhealth_v8i3e16665_app4.docx) arm means reproduce both review means exactly. The [trial change table](https://pmc-oa-opendata.s3.amazonaws.com/PMC7076411.1/mhealth_v8i3e16665_app6.docx) gives a 0.67-point advantage (95% CI −0.47 to 1.82), against 0.52 by subtraction. Rounding cannot explain the difference. Differences between survey respondents, adjustment and the handling of missing outcomes could. The review's direction here is appropriate.

## What can the summaries tell us about people who left?

The trial reports 132 of 158 coaching and 155 of 161 usual-care participants completing the nine-month surveys. The review shows enrolment counts. The trial describes mixed models assuming data missing at random. Using the full enrolment can be appropriate with such a model. Subtracting separate group means does not recover its estimate.

For a stress test, suppose the baseline means describe everyone enrolled and the nine-month means describe exactly the survey completers. Hold the six missing controls at an average PHQ-9 of 6. Assign the 26 missing coaching participants a mean of 7 and the full-cohort change favours coaching by 0.17 points. Assign them 9 and it favours usual care by 0.16. The crossover is about 8.04 using printed means.

[Lean](CoachingTime.lean) proves both directions even allowing half a last digit of rounding. The hypothetical means are within the scale. We do not know the missing scores or whether every survey completer answered every item. This tests what marginal means alone determine. It does not refute the trial model or estimate twelve-month outcomes.

## A discrepancy in the other direction

In the [COPD trial, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5998171/), HADS depression rises from 2.9 to 3.1 with coaching and 3.1 to 3.5 with usual care at six months. Less deterioration favours coaching, as does the adjusted contrast of −0.2 (95% CI −0.6 to 0.1). Figure 3 plots +0.2 versus +0.4 and d = −0.07, opposite to that interpretation.

Changing only that sign while preserving the review's counts and SDs raises the six-month pool from 0.723 to 0.730. Without the extreme diabetes trial it rises from 0.153 to 0.156. This discrepancy weakens the reported benefit slightly. The [calculation](coaching_time.py) is a direction check, not a replacement for extracting the trial again.

Two AI systems checked the diabetes survey tables and figure transcription. The second reader used OCR and lacked the time headers. The time label was checked visually. The earlier source check covered the COPD table. No human verification recorded.
