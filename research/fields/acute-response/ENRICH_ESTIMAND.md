# Does the reported 0.88 measure benefit among people who would engage?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FENRICH_ESTIMAND.md). Please use public evidence only.

The [published protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7478470/) specifies a complier average causal effect (CACE) on readmission and the two-meeting definition including a community meeting. It mentions a separate analysis plan. I did not obtain the signed plan or the analysis code. The concern is the meaning of the estimate. There is no basis here to claim the threshold was selected after seeing the results.

The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776565/) gives an adjusted intention-to-treat RR of 0.97 (0.82–1.14) and discusses 0.88 (0.76–0.99) as a possible benefit among those engaging. The authors retain the overall inconclusive conclusion. [Supplementary Table 4, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776565.1/mmc1.pdf#page=4) labels 0.88 the natural indirect effect, gives a natural direct RR of 1.10 and a marginal total RR of 0.96. It describes logistic receipt and Poisson outcome models (560 and 556 cases), using [paramed](https://econpapers.repec.org/software/bocbocode/S457581.htm). These are distinct from the primary analysis. Multiplying rounded estimates need not reproduce the rounded total exactly.

## What comparison is missing?

Write Z for offer, D(z) for meeting the threshold under assignment z, and Y(z,d) for readmission. For the decomposition with the direct contrast at control receipt, the population indirect RR is

    E[Y(1,D(1))] / E[Y(1,D(0))].

The assignment RR in the [complier stratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC3154088/) C = {D(1)=1, D(0)=0} is

    E[Y(1,1) | C] / E[Y(0,0) | C].

They change different things for different people. Even when the offer affects nobody except through receipt, including unchanged never-takers in a population risk ratio can pull it towards one. With equal groups of 100, 40 versus 50 events among compliers and 50 versus 50 among never-takers yield 0.80 and 0.90 respectively.

## Constructed example with the reported rounding

[Python](enrich_estimand.py) scales the observed contact fraction 163/265 by 100. This example assumes one-sided access for clarity. The actual trial reports two control crossovers and missing contact data. No patient records or fitted intervals are reconstructed.

| Events out of 26,500 | Would engage (16,300) | Never engage (10,200) | Total |
|---|---:|---:|---:|
| Offer, natural uptake |7,172|5,610|12,782|
| Offer, receipt set to zero |8,965|5,610|14,575|
| Control, world A |8,150|5,100|13,250|
| Control, world B |6,520|6,730|13,250|

Control reveals only the total because nobody receives the programme there. The two worlds agree on the observable assignment, receipt and outcome distribution and even on the hypothetical second row. Both yield indirect RR 0.87698, direct RR 1.10 and total RR 0.96468. The offer RR among would-be engagers is 0.88 in A and 1.10 in B. Receipt versus no receipt holding the offer fixed in that stratum gives 0.80 in both.

[Lean](EnrichEstimand.lean) checks the sign reversal and the role of an extra assumption. These worlds permit effects of assignment below the threshold. Requiring no such effect among never-takers fixes their control event count and removes this particular ambiguity. The example does not assume all mediation identification conditions or establish that either world generated ENRICH.

## Why this matters for the intervention

Someone who receives one valuable meeting before discharge still falls below the [engagement threshold](ENRICH_CONTACTS.md). A rapid readmission might also prevent a later community meeting. Randomisation of the offer does not randomise the relationship. To adjudicate the interpretation, recover the signed plan, coding of crossovers and missing receipt, command options, timing of first readmission relative to qualifying contact, and any derivation linking the indirect RR to the complier contrast. Keep 0.88 attached to the mediation analysis until that link is justified.
