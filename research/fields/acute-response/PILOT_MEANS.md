# What doubled in the discharge trial used by NICE?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPILOT_MEANS.md). Please use public evidence only.

[NICE NG53, p. 89](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=89) describes significantly higher rehospitalisation alongside percentages of 56% and 23.5%. [Evidence statement DC3, p. 107](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=107) describes a doubling and attributes about half the admissions to physical problems. [The source, Table 5, printed p. 323](https://eprints.ncrm.ac.uk/id/eprint/3809/2/Hanrahan_2014_A_Pilot_RCT.pdf#page=5) has three different comparisons.

| What is counted over about 90 days | Nurse intervention | Control | Ratio |
|---|---:|---:|---:|
| People with any admission |10/18|4/17|2.36|
| People with psychiatric readmission |9/18|4/17|2.13|
| Mean admissions per person, as printed |0.90|0.25|3.60|

## The significance claim

The paper's footnote c assigns p = .025 to the comparison of means. NICE places significance language beside the proportions without identifying a separate test. For the binary any-admission table, two-sided Fisher p = .0858 and uncorrected Pearson p = .0532. Psychiatric-only Fisher p = .1642. These tests do not reproduce significance at .05 for proportions. Neither tests the paper's mean claim. The source does not establish which calculation NICE relied on.

Across all 12 possible pairs of additional event counts among two missing intervention and three missing control participants, the crude risk ratio remains above one (1.43–3.00). Two pairs yield Fisher p below .05. That count has no probability interpretation. The direction is more robust than the significance language.

## Whose physical illness?

Four of ten readmitted programme participants had a medical admission, and nine had a psychiatric one. [Lean](PilotMeans.lean) shows that three or four people must be in both groups. At most one was admitted for medical reasons without a psychiatric admission. No ordering or reason for a particular return follows.

The share of **episodes** is different. Under a common denominator, the printed medical and total means imply a ratio of 0.20/0.90, about 22%. With 20 per arm their rounded values require four of eighteen episodes. The other printed means imply thirteen psychiatric and one substance-related episode. This is a conditional reading. The [range inconsistencies](BASKET_ED.md) preclude treating these as verified episode counts.

[Python](pilot_means.py) also enumerates integer totals and sums of squares allowing the stated numbers of users and rounded sample SDs. No raw count distribution matches the programme's 0.90 (1.11) with either 18 or 20 people and ten users, even ignoring the range. Adjustments, imputation or other denominators would require separate documentation. Plugging the summaries into illustrative equal-variance t tests gives p = .037 at 18/17 and .024 at 20/20. Similarity to a printed p-value cannot establish which records were used.

## Did this change advice?

[NG53, p. 253](https://www.nice.org.uk/guidance/ng53/evidence/full-guideline-pdf-2606951917#page=253) maps DC1, DC2 and DC3 to recommendation 1.6.1, discussing support before discharge and tailoring it to physical and mental needs. NICE explicitly calls this pilot inconclusive and considers better detection of physical illness a possible benefit. The trial does not separate successful detection from avoidable deterioration. The source warrants a change in how the evidence is summarised. I found no basis to reverse that recommendation.

For a future audit, link each person to dated episodes, reason for referral, pre-existing symptoms, whether a new condition was detected, and what happened after treatment. Keep the availability of follow-up separate from a person having no recorded event.

[What remains from DC1 and DC2 after setting the pilot aside?](NG53_BASIS.md)
