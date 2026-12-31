# Which visit supplied the sick leave estimate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FABSENCE.md). Please use public evidence only.

[Cochrane's summary](https://www.cochrane.org/evidence/CD006237_what-are-best-ways-help-people-depression-go-back-work) describes about 25 fewer sick days over a year with combined work-directed and clinical intervention. Its nine-study comparison (1,292 participants) contains a row with a negative mean number of days absent. The row is exactly reproducible from hours worked at an earlier visit paired with counts from a later visit.

## Source trail

* [Review methods, printed p. 12](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=16) select the last available observation within the period. They allow subtraction of hours worked from a national full-time reference and division by eight. They convert the pooled standardised difference into illustrative days using median intervention-group SDs for each time horizon. The fortnight and annual figures use separate scales.
* [Review, printed p. 101](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=105) explicitly borrows first follow-up SDs for Lerner 2020 because second follow-up SDs were unavailable. [Analysis 1.1, p. 154](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=158) assigns this row 15.8% weight. The same values also appear in sensitivity analysis 19.1.
* [Lerner et al., Tables 3–4](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2762017) give the following values, intervention then comparator. Table 3 gives observed summaries. Table 4 gives mixed-model estimates, including slightly different early values.

| Input | Intervention | Comparator |
|---|---:|---:|
| Table 3, four-month hours/week (SD) | 42.6 (14.2) | 36.6 (13.0) |
| Four-month group counts | 115 | 96 |
| Table 4, eight-month hours/week | 41.1 | 39.9 |
| Eight-month group counts | 111 | 97 |
| Cochrane mean (SD), N | −0.575 (1.775), 111 | 0.175 (1.625), 97 |

Both early means imply the same reference of 38 hours. (38 − 42.6)/8 = −0.575 and (38 − 36.6)/8 = 0.175. Dividing the two early SDs by eight reproduces both reported SDs. No common reference can reconcile a six-hour contrast with the later 1.2 hours, even allowing rounding. The depression and at-work productivity rows on [p. 155](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=159) match later means and earlier SDs as described. We lack the reviewers' extraction records and any unpublished inputs. The mixed visit inference is strong but its cause is unresolved.

## How much did it matter?

[Python](absence.py) reconstructs the nine arm pairs with [RevMan 5 equations](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/statistical-methods-revman5#page=3) and DerSimonian–Laird random effects. All nine weights, Q = 10.07, pooled effect and interval match at displayed precision. Each sensitivity refits heterogeneity. Negative favours intervention.

| Lerner 2020 input | Study SMD | Pooled SMD (95% CI) |
|---|---:|---:|
| Review | −0.438 | −0.254 (−0.384, −0.124) |
| Four-month hours and counts | −0.437 | −0.254 (−0.384, −0.125) |
| Eight-month hours and counts | −0.088 | −0.200 (−0.320, −0.080) |
| Four-month health-related absence percentage | −0.204 | −0.220 (−0.333, −0.108) |
| Eight-month health-related absence percentage | −0.330 | −0.240 (−0.357, −0.123) |
| Omit study | — | −0.221 (−0.356, −0.085) |

The later hours scenario reduces the pooled magnitude by 21.5%. The count change alone has little effect. Later scenarios carry forward the corresponding early SDs and use the table header counts. Combining fitted endpoint means with earlier raw SDs is an approximation. Absence percentages use the trial's health-related missed-time outcome and change the target. None of these is a definitive corrected estimate. The average direction survives every check here.

## What was measured?

The subtraction constant cancels in a between-arm difference. It cannot convert differences in hours worked into observed sickness absence. A 32-hour week could be the whole contract or eight hours short of it. To infer a group difference in sick leave from hours worked requires additional assumptions about scheduled time, overtime and other absences. Randomisation can balance starting schedules in expectation while the intervention itself may change hours. [Lean](Absence.lean) checks the numerical incompatibility and the failure of individual identification.

The 25-day figure is a translation of a pooled standardised contrast across measurement windows. It is unsafe to enter it as directly observed annual leave saved per person in a hospital budget.

Pending independent source review. No claim of intent or novelty.

[How well does this evidence fit WHO’s return-to-work population?](GUIDELINE.md)
