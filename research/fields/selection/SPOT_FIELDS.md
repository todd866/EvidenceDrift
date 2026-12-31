# Could a researcher reproduce the SPOT comparison with the documented fields?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSPOT_FIELDS.md). Please use public evidence only.

The [trial registration](https://clinicaltrials.gov/study/NCT02326883) and [JAMA article](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848197/) agree on the adverse signal for the online skills offer. The study team's [public data dictionary](https://github.com/MHResearchNetwork/SPOT_Study/blob/a14a3cefb706361ff17136e10a9274fdd3bf400f/analytic%20dataset%20description.xlsx) lacks inputs to both published tests. The distinction matters for auditing claims about the size of the effect.

## What checks out

The [registry results](https://clinicaltrials.gov/study/NCT02326883?tab=results) report hazard ratios of 1.07 for care management and 1.29 for skills training, each against usual care. Both match the paper. The registry lists 95% intervals and log-rank p values of 0.61 and 0.02. The article reports 97.5% intervals and Cox p values of 0.52 and 0.015, then gives the same log-rank p values as the registry. Comparing different tests would manufacture a discrepancy. The serious-event counts also reconcile. The registry's 71, 92 and 69 people sum to the paper's 232 for self-harm leading to hospitalisation or death.

## What the dictionary leaves out

The [2022 closeout checklist](https://dcricollab.dcri.duke.edu/sites/NIHKR/KR/SPOT%20Closeout%20Data%20and%20Resource%20Sharing%20Checklist.pdf) points to the workbook and describes a pending consent-policy issue for archiving. I checked the dictionary, not a released participant file. The checklist does not resolve present access.

|Input|Use in the paper|Listed in the 15-field workbook?|
|---|---|---|
|Assignment, event indicator and time|Unadjusted survival comparison|Yes|
|Sex, age group, race and ethnicity|Cox adjustment|Yes|
|Health system|Cox adjustment and log-rank strata|No. The sharing plan explicitly excludes site over concerns about inappropriate comparisons.|
|Baseline PHQ-9 item 9|Cox adjustment and log-rank strata|No, although the sharing plan lists it.|
|Randomisation year|Cox adjustment|No, although the plan lists enrolment year.|

VISIT_SETTING distinguishes primary and specialty care. It does not identify the health system. PRED_RISK is a 90-day prediction, with no documented mapping back to the missing variables. ENGAGE groups people by participation. It gives no first-contact date and cannot establish whether an event preceded disengagement. I could not independently verify the separate eTable 9 counts. See [uptake audit](SPOT_UPTAKE.md).

## Can the omitted site matter even with perfect balance?

Take eight synthetic people entering together, all with distinct event times and no censoring. Read each string in the same chronological order. T denotes intervention and C control. Hold all visible fields fixed.

|Arm sequence|Unobserved sites|Site-adjusted Cox HR|Stratified log-rank score for T|
|---|---|---:|---:|
|TCCTCTTC|01110100|0.819|−0.5|
|TCCTCTTC|01000111|1.730|+1.0|

Both sites have two people in each arm in both constructions. The unadjusted HR is 1.197 in both. Who remains at risk within each site changes. [Lean](SpotFields.lean) proves that even the sign of the stratified observed-minus-expected score cannot always be recovered from the arm sequence under this balance constraint. [Python](spot_fields.py) checks the workbook hash and calculates the scores and Cox fits. The fitted hazard ratios are numerical results. This example establishes a general limitation, not a sensitivity estimate for SPOT.

A practical check would keep site inside the health systems and run the same analysis with and without the three omitted fields, one at a time and together. Release the paired estimates and uncertainty, with no site rankings or participant records. That would show how much the documented omissions matter here.
