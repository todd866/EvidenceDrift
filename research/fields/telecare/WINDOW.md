# Which stroke patients could this trial describe?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Ftelecare%2FWINDOW.md). Please use public evidence only.

The same trial reaches two kinds of decision through separate publications. Keep study identity, source publication, reviewer entry, economic estimate and clinical recommendation distinct.

## A timing conflict inside a national evidence table

[UK and Ireland stroke evidence tables, 2023, reference 714, pp. 14–15](https://www.strokeguideline.org/app/uploads/2023/02/Q47-48-49-final-evidence-tables.pdf#page=14) contain two entries for the same 61-person trial. Page 14 puts entry at least three months after stroke with HADS-D above 8. Page 15 puts recruitment within three months with a score above 7. The [guideline methodology p. 22](https://www.strokeguideline.org/app/uploads/2023/04/Methodology-overview.pdf#page=22) describes collating reviewers' tables and illustrates multiple appraisals per reference. These are two descriptions of one randomization. No duplicate weighting is established.

The [protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC3433315/) says more than three months and discusses spontaneous symptom resolution early after stroke. The [clinical trial report](https://www.sciencedirect.com/science/article/pii/S0003999316312345) says at least three months and HADS-D above 7. The [economic report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4696099/#Tab1) describes stroke in the last three months but lists mean times since stroke above 40 months in both arms. This timing inconsistency surfaces in the evidence table too. How the reviewers arrived there is unknown.

For example, a patient six months after stroke scoring exactly 8 satisfies the clinical report's two criteria. The first appraisal excludes them by score and the second by timing. A two-month patient scoring 9 passes the second appraisal but fails the trial's timing criterion. Other eligibility criteria still apply. Trial eligibility never by itself establishes who should receive care.

## Can the means reflect just one or two late observations?

Assume the printed months refer to the qualifying stroke at baseline and the means and SDs describe each listed arm. Let n be arm size, k the number beyond three months and d the mean minus three months. The early group has centered sum at most −(n−k)d. The late group must balance that deficit. Applying Cauchy–Schwarz within both groups gives a total squared deviation at least n(n−k)d²/k. The case k=0 contradicts the mean. For k=n the bound is trivial. With either sample or population SD s the sum is at most n s². Hence (n−k)d² ≤ k s².

| Arm | n | Mean (SD) months | Conservative d | Upper SD | Minimum beyond month 3 |
|---|---:|---:|---:|---:|---:|
| Augmented CBT | 31 | 43.9 (51.1) | 40.85 | 51.15 | 13 |
| Computer training | 30 | 40.2 (41.9) | 37.15 | 41.95 | 14 |

[Exact arithmetic](window_check.py) checks both [protocol XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC3433315.1/PMC3433315.1.xml) as strokeplan.xml and [economic XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC4696099.1/PMC4696099.1.xml) as 4696099.xml. [Lean](WindowCheck.lean) verifies the integer consequences of the two variance inequalities, not the derivation above. At least 27 of 61 must be later under these assumptions. The other 34 may also be later. This cannot resolve different stroke dates or a gap between recruitment and baseline.

## What propagated?

- The [NHS Education for Scotland report, Table 21](https://www.nes.scot.nhs.uk/media/xlkhsyqt/cost-effectiveness-of-psychological-interventions-in-ltcs.pdf#page=137) repeats the disputed healthcare ratio of €107,454.70 per QALY and loss of dominance. It describes the overall QALY conclusion as unclear. The [sign check](SOURCES.md) therefore matters for a published sensitivity interpretation. This is a separate downstream use of the trial, with no established dependence on the 92-estimate review.
- Both clinical appraisals report no clear between-arm advantage and flag the absence of an untreated comparison. The [clinical guideline](https://www.strokeguideline.org/chapter/psychological-effects-of-stroke/) offers several options for depression after stroke. We found no evidence that the disputed ratio determined that recommendation or that resolving the discrepancy would reverse it.
- A [secondary caregiver analysis](https://pubmed.ncbi.nlm.nih.gov/30841744/) reports differences in caregiver mental health and worry among 50 caregivers. It concerns another person's outcome within the same trial. Combining it with patient symptom scores as another independent trial would erase both distinctions.

For machine extraction, retain each entry's time anchor, comparator and threshold operator. Link both appraisals to one trial, expose the conflict and use the primary report for applicability with the exact three-month boundary flagged. Neither early exclusion from this study nor the absence of superiority justifies withholding care.
