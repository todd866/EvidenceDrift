# Did the benefit last after the worker left?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCTI_RETURN.md). Please use public evidence only.

A separate [New York trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC3132151/) followed people with psychotic disorders and previous homelessness after leaving transitional residences. It randomised 77 to nine months of Critical Time Intervention plus usual care and 73 to usual care. [NICE NG53 p. 250](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=250) maps DC13 and DC12 plus consensus to housing support recommendation 1.5.8. This is a different trial from the [brief veterans programme](NG53_BASIS.md).

## A patient outcome after withdrawal

The primary outcome was any homelessness in the final 18 weeks of an 18-month follow-up. Among completers, 3/58 versus 11/59 experienced it. The crude odds ratio is 0.238 (two-sided Fisher p=.043), consistent in direction with the baseline-adjusted 0.22 (0.06–0.88). The authors report similar findings with multiple imputation. If all 33 incomplete histories were unresolved, it would take nine additional programme cases against zero additional control cases to reverse the crude direction. [Lean](CTIReturn.lean) gives the exact threshold as control cases increase. This stress test ignores any partial information and does not estimate missing outcomes.

The secondary whole-period odds ratio of 0.28 is printed with limits 0.78–1.02 both in the trial and [NICE p. 91](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=91). The point lies outside the printed interval. We do not substitute a guessed lower limit.

## A night is not an independent person

[NICE DC13, p. 109](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=109) repeats 1,812 versus 2,403 homeless nights and p<.001. The trial used baseline-adjusted Poisson regression. Among 117 completers only 31 people experienced any homelessness across the study. That imposes a lower bound on unadjusted uncertainty if the totals refer to those people.

| Assumed contributors to totals | Max people with positive counts | Control minus programme nights per person | Minimum Welch SE | Maximum absolute t |
|---|---:|---:|---:|---:|
|58 and 59 completers|31|9.49|11.15|0.851|
|77 and 73 randomised, allowing all 33 additional people positive|64|9.39|5.30|1.770|

For fixed positive count and total nights, moving one night from a higher count to a lower one reduces the sum of squares whenever the gap is at least two. Lean proves the step. [Python](cti_return.py) enumerates positive counts by arm and distributes nights as evenly as integers permit. These are upper bounds on the unadjusted Welch statistic, not a test of the fitted regression. A simple unadjusted Poisson variance yields SEs of 1.11 and 0.87 respectively. Baseline predictors could explain variation. The report does not give enough to reconstruct conditional dispersion, exposure for incomplete histories or robust uncertainty. The second scenario is illustrative, not an assumption that incomplete records represent equal follow-up.

## Did continuity explain the difference?

[Companion report Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4278177/) gives case manager or therapist changes of 23% versus 41% at nine months. The Pearson result is reproduced by 14/60 versus 22/54 (p=.046). At eighteen months, covering the period after the programme, 23/50 versus 22/44 yields p=.698. The subsets differ. Comparing p-values cannot establish a change in effect.

The authors acknowledge that the intervention worker could count as the case manager. The text describes higher nine-month medians for relationship length with both psychiatrist and case manager. Table 1 reports **nine months in both arms for each role**. Rank tests can detect a distributional difference with equal medians. The housing result survives as separate evidence. The reports do not establish that retaining a particular provider caused it.

[Did family relationships prevent later admissions?](CTI_MEDIATION.md)
