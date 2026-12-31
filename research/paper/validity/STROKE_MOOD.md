# Does a mood benefit carry through to functional recovery?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FSTROKE_MOOD.md). Please use public evidence only.

[Three trials pooled by Mead and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC11298115/) randomised 5,907 people 2–15 days after stroke to fluoxetine 20 mg daily or placebo for six months. We selected this comparison for its simultaneous mood, disability and injury outcomes after seeing the conclusions. The clinical question was routine use for stroke recovery. Only 76 participants had current depression at baseline in Table 1. Generalising to treatment of established depression in primary care would change the question.

## What moved together?

| Six-month measure | Fluoxetine | Placebo | Contrast |
|---|---:|---:|---|
| Newly recorded depression | 297/2,956 | 396/2,951 | −3.37 points (−5.01 to −1.73) |
| Fall with injury | 185/2,956 | 133/2,951 | +1.75 (+0.60 to +2.90) |
| New fracture | 93/2,956 | 41/2,951 | +1.76 (+1.00 to +2.51) |
| Stroke Impact Scale emotion, median | 77.78 | 75.00 | rank test p = 0.0002 |
| Daily activities, median | 80 | 80 | rank test p = 0.7577 |
| Participation, median | 68.75 | 68.75 | rank test p = 0.4301 |

The first three contrasts are recalculated crude percentage-point differences with approximate 95% intervals. The last three come from Table 2 with different available denominators (2,648–2,698 per arm). These scales are reports of experience. Injury events and the trial's separate disability endpoint provide a different perspective, though ascertainment can still involve self-report. The primary adjusted ordinal modified Rankin comparison in 5,833 people gave common OR 0.96 (0.87–1.05), with values below one favouring placebo. That estimate gives little support for a large functional gain. Identical medians do not establish equivalence. The secondary comparisons share participants and were examined together without multiplicity correction.

The mood result itself depends on the instrument. The [AFFINITY substudy](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329781/) found a PHQ-9 score of at least nine during follow-up in 121/598 versus 126/596, while 26/601 versus 42/602 reported a clinician diagnosis. Agreement was low (reported κ = 0.19). A diagnosis depends on contact and recognition. A threshold can include physical symptoms of stroke. Different baseline eligibility, assessment times, missingness and event definitions also matter. AFFINITY is part of the pooled analysis and supplies no independent replication. The stronger pooled evidence for mood improvement and the null functional result can both be genuine.

## Which decisions can the table support?

For an illustrative patient who assigns loss 1 to a depression event and weight w to a fracture, the observed incremental mean loss per 100 is −3.37 + 1.76w. The ordering changes near w = 1.92 using unrounded rates. This additive model requires no overlap data. It omits all other outcomes and supplies neither a justified weight nor a population threshold with sampling uncertainty.

Now count people experiencing **any** of the specified outcomes once each. With the published margins alone, the smallest possible union is the largest event count and the largest is their sum capped at the arm size. Nested and disjoint events attain the extremes here.

| Events included | Fluoxetine count | Placebo count | Possible difference per 1,000 |
|---|---:|---:|---:|
| Depression or fracture | 297–390 | 396–437 | −47.6 to −2.3 |
| Depression, fracture or injurious fall | 297–575 | 396–570 | −92.7 to +60.3 |

The first ordering survives every possible overlap. The second can reverse even with substantial physical overlap held fixed. A [later analysis of these trials](https://pubmed.ncbi.nlm.nih.gov/39829374/) links 115 of 128 assessed fractures to falls. Being linked to a fall need not imply coding under the trial's injury endpoint. Purely for sensitivity, put 80 fractures inside the fluoxetine fall group and 35 inside placebo's. That leaves 198 and 139 people with either injury. If each arm has 20 people with both depression and an injury, the union is 475/2,956 versus 515/2,951. Let the placebo overlap be 70 instead. The union becomes 475/2,956 versus 465/2,951. Both constructions fit the margins. Neither reconstructs the actual records.

These are bounds on published counts, conditional on person-level event indicators and the printed denominators. They exclude sampling error, undetected events and mortality as a competing outcome. The unconstrained extrema ignore external overlap information. Recovery and severity are absent from this invented composite. No conclusion about overall net benefit follows. A clinical AI needs both the patient's valuation and, for a non-additive decision, the joint outcome distribution. Simply increasing model capacity cannot determine the missing overlaps.

## Checking all of Table 3

We recalculated each of 18 rows as the difference of printed arm proportions plus or minus 1.96 independent-binomial standard errors. All 36 arm percentages reproduced to two decimal places. Of 54 difference and interval entries, 52 matched within 0.005 percentage points.

* Any bleeding event gives 55/2,956 minus 48/2,951, or 0.23 points. The table prints 0.29. Both printed interval endpoints match the crude computation.
* The fracture lower endpoint is 1.00 by this method. Both the original table and the later fracture analysis print 0.10. The upper endpoint and point estimate agree. The papers share data. Repeated text supplies no independent confirmation.

The methods mention adjusted models and tests for proportions without uniquely specifying this interval calculation. These are discrepancies against a reconstruction. Transcription or different estimation methods remain possible. Neither changes the direction of the conclusions. We did not reproduce the participant-level adjusted model or validate adverse-event ascertainment.

[Archived version locator](https://pmc-oa-opendata.s3.amazonaws.com/PMC11298115.1/PMC11298115.1.xml) · [Hash-checked extraction](stroke_mood.py) · All calculations · [Exhaustive small-set tests](test_stroke_mood.py) · [Lean overlap proof](StrokeMood.lean) · Lean 4.36.0 log
