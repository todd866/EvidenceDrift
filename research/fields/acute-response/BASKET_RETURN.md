# Which Welcome Basket participants went back into hospital?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBASKET_RETURN.md). Please use public evidence only.

The [trial registry](https://clinicaltrials.gov/study/NCT02946255?tab=results) has two six-month accounts. The secondary outcome counts people rehospitalised during the study, as reported by case managers and verified electronically for CAMH admissions. The serious adverse event term is inpatient hospitalisations under psychiatric disorders, assessed non-systematically. Its field is people affected. The register describes no reconciliation.

| Arm | Started | Denominator in both | Hospital outcome | Emergency outcome | Inpatient SAE affected |
|---|---:|---:|---:|---:|---:|
| Brief |23|22|13.6% = 3|13.6% = 3|10|
| Full |41|41|12.2% = 5|7.3% = 3|13|
| Usual care |46|44|6.8% = 3|9.1% = 4|11|
| Total |110|107|11|10|34|

The two hospital totals differ by 23. Repeated episodes cannot explain the gap under the stated units. Even treating every emergency attendee as a separate additional inpatient and adding every randomised person outside the denominators gives at most 24. [Lean](BasketReturn.lean) checks the ten-person residual lower bound. Equal denominators need not identify identical individuals. This bound only uses shared randomised arms.

**The unresolved question is which events qualified.** Different index-stay rules, observation dates, providers or reporting channels could generate different sets. The record does not establish which applies. Resolving the discrepancy requires aligned start and end rules, a definition of a new admission, and within-arm counts found by each source alone and both. Do not combine these sections as independent observations or infer harm from the discrepancy.

## How much does it matter?

The crude full-minus-usual difference is +5.38 percentage points in the hospital outcome and +6.71 in the safety table. Both signs survive every binary assignment to the two additional controls, assuming the remaining counts stand. Neither establishes a treatment effect. The discrepancy matters more to the estimated burden than to the sign of this contrast. Emergency attendance alone has the opposite sign.

The [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11363221/) includes the full and usual arms, excludes the brief intervention, reports no adverse-event data across included studies and lists 7.3% versus 9.1% for emergency attendance in the trial characteristics. Those percentages match the emergency row. Its search ran 7 December 2022. Registry results were first posted 19 March 2024. This is an update candidate. We have not verified which hospital numerators entered Analysis 1.1 or rerun that synthesis.

[Python](basket_return.py) reads [aggregate registry JSON](https://clinicaltrials.gov/api/v2/studies/NCT02946255) from standard input, joins arm names across modules, checks denominators and requires unique integer counts within rounding tolerance. Source SHA-256 3543f5b731ae362eb1cdada2e9586e779beca56e2cbbed5dd4b08955847e66de. [Related guideline audit](PEER_PANEL.md).

[Conditional reconstruction of Cochrane Analyses 1.1 and 1.7](BASKET_POOL.md)
