# Can the depression scales that disagree survive a source check?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRATER_CHECK.md). Please use public evidence only.

Our [first pass](RATERS.md) found 17 study labels with at least one treatment comparison that cleared a nominal threshold on every available scale of one type and none of the other. Checking the inputs changes that to **16 of 91** after one recalculation, or **15 of 90** if we also exclude a report with inconsistent spreads. This concerns our diagnostic rule. We have not refitted the [review's](https://doi.org/10.1017/S2045796025000095) multilevel model.

## Three incompatible rows used in two reviews

[The 2012 trial](https://doi.org/10.1016/j.jad.2012.05.018) in [Table 2](https://www.academia.edu/34665415/A_Chinese_Chan_based_mind_body_intervention_for_patients_with_depression) reports pre and post means, standard deviations and paired t statistics. For the same people, the standard deviation of changes must be at least the absolute difference between the two standard deviations. The paired test also fixes it as the absolute mean change times √n divided by |t|. Allowing half a last decimal in every direction favourable to agreement, all three BDI-II rows fail.

| Arm | n | Pre → post mean | Pre → post SD | Absolute t | Required change SD at least | Allowed at most |
|---|---:|---|---|---:|---:|---:|
| Waiting list | 16 | 28.13 → 23.50 | 14.25 → 4.45 | 2.62 | 9.79 | 7.10 |
| CBT | 17 | 25.82 → 14.94 | 14.09 → 0.60 | 3.92 | 13.48 | 11.47 |
| Mind–body | 17 | 28.29 → 17.94 | 14.84 → 2.70 | 4.54 | 12.13 | 9.42 |

The [2013 review, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3671670/pdf/#page=7) uses 2.70 and 0.60 to compare the two active treatments. They reproduce its **g = 1.50** favouring CBT. If the means, baseline SDs, n and paired tests are correct, the two post SDs must exceed 5.415 and 2.616. Even allowing a 3.01-point post difference, **g must be below 0.692** with the same small-sample correction. Under SE = √(2/17 + g²/68) the maximum z is 1.958 rounded up. The figure reports a study interval of 0.73 to 2.27. The review's two-study pooled interval already included zero.

The [2025 workbook](https://osf.io/download/r8n2h/) uses all three SDs, this time comparing each active treatment with waiting list. Both self-report contrasts clear our threshold. Adding ten to each post SD as a sensitivity check gives z = 1.85 and 1.14. A [later report](https://doi.org/10.3758/s13415-020-00819-z) has 12.70 for the mind–body arm with the same means, baseline SD and t ([table](https://ira.lib.polyu.edu.hk/bitstream/10397/97283/1/Han_Mind-Body_Lifestyle_Intervention.pdf#page=37)). Other arm summaries differ. Neither the correct values nor cohort independence can be settled from this match. We used exclusion for the headline sensitivity analysis.

## A second discrepancy in the workbook

Of 283 rows, 268 support a direct endpoint calculation. Using the pooled sample SD, control minus intervention means and correction 1 − 3/(4N − 9), **267 match** to within 0.000000001. Their standard errors also match √(1/n₁ + 1/n₂ + d²/(2N)), where d is uncorrected.

For the exception, [Table 2 of the online CBT trial](https://www.jmir.org/2021/3/e24380/) confirms QIDS means 8.95 and 12.89 with SDs 4.925 and 6.03. The workbook's n of 22 and 23 imply g = 0.70149 and SE = 0.30757. Instead both stored values exactly match the adjacent Beck row (0.44293 and 0.30198). Recalculation makes the patient scales disagree with each other. This removes one robust split but leaves 20 possible splits. Excluding the 2012 report leaves 19 possible splits.

## Did abstracts favour the positive scale?

We screened results language for the original 17 labels using 13 workbook abstracts and four external records linked below. A result had to identify a scale or a rating source. Naming an instrument in Methods did not count. This is a single-reader screen, including different time points and contrasts. The labels below follow alphabetical workbook order, numbered from one within the 17 selected studies.

* Both sources appeared in results for 1 ([self-acceptance](https://www.sciencedirect.com/science/article/abs/pii/S0005789422000375)), 4, 5, 7, 13, 14 ([work stress](https://pubmed.ncbi.nlm.nih.gov/32256410/)) and 16.
* Only clinician results were explicit for 9 ([supplementary CBT](https://doi.org/10.4088/JCP.15m10511)), which identified that measure as primary. Only patient depression scales were explicit for 11 ([online CBT](https://www.jmir.org/2021/3/e24380/)). Its planned Beck outcome and QIDS passed the trial's rate-of-change tests, while the Hamilton result had p = .09. The original workbook endpoint rule gave the opposite pattern.
* For 2, 3, 6, 8, 10, 12, 15 and 17 ([reminiscence](https://doi.org/10.1080/13607860050008691)), we could not assign a specific rating source from the result claim.

These abstracts do not establish preferential reporting. Even a precisely reproduced endpoint statistic can misclassify the result an abstract discusses. Checking selection requires matching the prospective outcome, time and model to the report.

[Python](rater_check.py) takes the pinned workbook as its argument. [Lean](PairedSpread.lean) checks the rounded inequalities in integer units, conditional on the paired-test interpretation. The arithmetic does not determine where an error originated or establish intent.
