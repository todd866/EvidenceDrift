# What counts as a successful return to work?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FIBBIS.md). Please use public evidence only.

The Danish IBBIS trial compared integrated vocational and mental health care, improved mental health care with standard vocational services, and usual services for people on sick leave with depression or anxiety. The ranking of integrated and usual care changes when a second spell of sickness absence enters the definition of success.

## Reconstructing the reported events

[24-month report, Table 1 and recurring sick leave section](https://link.springer.com/article/10.1007/s10926-023-10094-7). The analysis set includes 609 of 631 randomised participants after eight withdrawals of information and 14 ineligible randomisations.

| Group | Analysis N | Returned | Subsequent absence ≥4 weeks among returners | Returned without that recorded recurrence |
|---|---:|---:|---:|---:|
| Usual | 203 | 149 (73.40%) | 26 | 123 (60.59%) |
| Improved mental health care | 200 | 136 (68.00%) | 32 | 104 (52.00%) |
| Integrated | 206 | 160 (77.67%) | 41 | 119 (57.77%) |

The last column is our exploratory subtraction. Both percentages use the full analysis group. Integrated minus usual care moves from +4.27 percentage points (95% interval −4.06 to +12.54) to −2.82 (−12.23 to +6.66). Against improved mental health care the direction holds, moving from +9.67 to +5.77. Intervals are descriptive unadjusted Newcombe score intervals for crude proportions. No evidence here establishes worse sustained employment with integration.

An earlier return gives more time for a second absence. Returners are selected after randomisation. No recorded recurrence includes people who may have left the workforce. The authors censored 19 people in survival and proportion-in-work analyses. These crude counts cannot reproduce those analyses or ascertain uninterrupted employment. Neither comparison prices the benefits of earlier paid work or the potential value of taking necessary leave.

## Three different clocks

* The [current registry](https://clinicaltrials.gov/study/NCT02872051) lists time from baseline to recurrence exceeding eight weeks, assessed at 24 months. The [uploaded protocol](https://cdn.clinicaltrials.gov/large-docs/51/NCT02872051/Prot_001.pdf) also describes timing from the first day back. The time origins differ.
* The [published protocol](https://doi.org/10.1186/s13063-017-2272-1) names recurrent absence as secondary. The follow-up says the authors chose descriptive reporting before unblinding and labels the recurrence count post hoc. It reports people with spells of at least four weeks. This is a disclosed difference in analysis. We have not dated each registry revision.
* Holding observation and event definitions otherwise fixed, 0–41 integrated and 0–26 usual-care returners could have had spells longer than eight weeks. Across 1,134 possible count pairs the crude contrast for return without such recurrence spans −15.63 to +17.08 points. These are logical bounds, with no probabilities assigned. Even the sign is unavailable. The registered time-to-event analysis would additionally require dates and censoring.

[Lean](Ibbis.lean) checks the ordering, bounds and a continuous sensitivity calculation. If a common fraction of the four-week events qualified at the longer threshold, the expected contrast switches sign at 1786/2967 (60.2%). [Python](ibbis.py) checks the current registry, transcribed totals, intervals and possible counts.

## What would an evidence summary miss?

The [12-month paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8785062/) found no difference in the primary time-to-return outcome. At 24 months the authors found no significant symptom or self-rated functioning differences. The follow-up abstract describes faster return and more weeks worked for integrated versus improved mental health care. The two p-values (.044 and .024) miss the paper's own .017 criterion. Its methods disclose a post hoc borderline category. An automated summary extracting the direction from the abstract could lose both the threshold and the comparator.

No individual symptom-to-employment linkage is supplied by these group contrasts. A decisive analysis would retain dated work, absence and competing exits, compare total time employed over a fixed horizon and track symptoms alongside those histories. The registry, protocol and report each preserve only part of that question.

Pending independent review.

[Which visit supplied the Cochrane sick leave estimate?](ABSENCE.md)
