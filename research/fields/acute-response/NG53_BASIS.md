# Does follow-up continue when the transition team leaves?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNG53_BASIS.md). Please use public evidence only.

[NICE NG53 p. 253](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=253) links recommendation 1.6.1 to DC1–3. Set the [disputed pilot DC3](PILOT_MEANS.md) aside. Two trials remain. One measured short-term service use and charges. The other established more outpatient contact, with a revealing limit on what continuity means.

## DC2 — can a service improve continuity by delivering the contacts it counts?

[Trial Methods and Table 3](https://psychiatryonline.org/doi/pdf/10.1176/ps.2009.60.4.451?download=true#page=4) count the intervention clinicians as members of the mental health team. The programme provided 4.95 contacts on average in the first month and 12.67 altogether. Mental health and substance use outpatient visits averaged 6.67 vs 1.97 over 30 days and 20.80 vs 10.08 over 180 days. Contact counts alone cannot tell us which qualified as visits. Subtracting all contacts would assume a linkage the table does not give.

[NICE p. 87](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=87) prints 3.24 (1.58–2.91) for visits over 180 days. The trial gives an adjusted event rate ratio of **2.14** with those same limits. DC2's description of roughly twice as many visits is supported. NICE also calls the clinician contacts home visits. The trial describes contacts including other forms of support.

### Reconstructing continuity

Each of three successive 60-day periods contributes one point if the participant had at least two qualifying visits. The published scores are 2.23 (SD 0.79) for 64 programme participants and 1.62 (SD 1.19) for 71 controls. Assuming ordinary unweighted integer scores, sample SDs and the printed denominators, [exact enumeration](ng53_basis.py) finds five and ten possible histograms respectively. The total scores and sums of squared scores are uniquely 143 and 359 versus 115 and 285.

| Criterion | Programme minus control across compatible histograms |
|---|---:|
| At least one qualifying period |+12.06 to +30.99 percentage points|
| At least two |+11.93 to +49.78 points|
| All three |−0.37 to +18.55 points|

[Lean](NG53Basis.lean) checks that at least 50/64 versus at most 47/71 qualify in two or more periods. These are constraints on this sample, not population confidence limits.

Even holding both histograms fixed, the last period can favour either arm. Take counts at scores 0,1,2,3 of (4,2,33,25) and (22,2,28,19). Place partial successes early for programme and late for control, then reverse the placement. Final-period counts go from 25 vs 49 to 60 vs 19. These examples preserve the score summaries alone. The last period falls beyond the three-month programme. Provider-linked visits in days 121–180 would distinguish a durable handover from temporary extra contact. The trial reports no overall symptom advantage or clear reduction in costly acute service use.

## DC1 — what did the reported savings buy?

The [trial abstract](https://doi.org/10.1177/107839039900500204) confirms 9 vs 16 people readmitted and 1 vs 18 emergency users. [NICE Appendix C1 pp. 7–9](https://www.nice.org.uk/guidance/ng53/evidence/appendix-c1-economic-evidence-tables-pdf-2606951920#page=8) gives denominators 121 and 122. Exploratory two-sided Fisher tests give p=.205 and p=.000042 respectively. The strongest contrast concerns emergency attendance.

The appendix labels $153,679 and $329,054 as per-person amounts. They reconstruct exactly as **group totals**. The first equals $124,915 inpatient charges plus $450 emergency charges plus 121 × $234 case management. The second equals $320,054 plus $9,000. Dividing by the respective group sizes gives $1,270 versus $2,697, a $1,427 difference per person. The printed $175,375 savings subtracts unequal arm totals. These are historical charges with limited costing, not a transferable estimate of economic value. [NICE p. 110](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=110) itself calls cost-effectiveness unclear, more cautious than DC1 on p. 107.

The recommendation to discuss and tailor support remains defensible. These studies test packages of services. Neither isolates the predischarge conversation or establishes that more visits necessarily mean a successful transfer of care.

[After a nine-month programme ended, did housing and provider stability persist?](CTI_RETURN.md)
