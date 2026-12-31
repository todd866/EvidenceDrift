# Does the audience change who appears to need care?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fanswers%2FDISCLOSURE.md). Please use public evidence only.

Three mechanisms can produce different rates. Different people participate, the same people answer differently, or the questions capture different periods of their lives. More disclosure is not itself a test of accuracy. A diagnosis in the record is also a problematic reference when the assessment determines who is examined.

## A randomized test with incompatible margins

[The 3 × 2 mailed survey trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112969/#T5) enrolled a sampling frame of 324 male Gulf War era veterans who had applied for disability benefits. Assignment varied tracking/privacy and incentive. The $10 and $20 groups returned 85/161 and 111/163 questionnaires. The paper reports p=.007 for participation and p=.08 for the depression screen contrast among respondents. Conditioning on return can break the comparability created by randomization.

[Table 5 in the PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC4112969.1/PMC4112969.1.pdf) prints 5.2% for physical attack overall alongside 1.2% and 0.9% by incentive. Even allowing rounding, no weighted average with nonnegative group weights can produce the overall rate. This alone warrants checking the table before reuse.

For the five-item RAND depression screen, assume fully completed scales are scored and allow partial scales either way. Tables 2, 4 and 5 then give unique marginal reconstructions.

| Partition | Positive / scored | Total |
|---|---|---|
| Overall | 87/195 | 87/195 |
| Privacy | 31/61, 33/69, 23/65 | 87/195 |
| Incentive | 44/84, 43/110 | 87/194 |

The two incentive percentages are consistent with near-identical counts despite more returns. These counts are conditional reconstructions. The inconsistency precludes treating them as verified joint data.

[Enumeration](disclosure.py) relaxes the completion assumption entirely. For each printed tenth of a percent t and every possible denominator d from one to the returned count, retain integer k with |2000k − 2td| ≤ d. Sum candidate (denominator, positives) pairs separately across each partition. A common pair is necessary for the same unweighted valid cases. Even that relaxed check fails for seven of eleven rows.

- Incompatible rows cover combat, emotional abuse or neglect, crime victimization, physical attack, depression, PTSD and problem drinking.
- Four pass that necessary check, covering sexual orientation, sexual abuse, childhood physical abuse and economic hardship. Passing does not certify the underlying data.

The article describes chi-square comparisons and logistic interaction tests. A different valid-case rule across columns, model-based rates, a transcription error or an undocumented analysis could change interpretation. The checks identify none of these as the cause. They do not invalidate the separate participation counts. [Lean](Margins.lean) checks the pooled impossibility and the turnover identity below.

## A paired depression comparison

[US postdeployment study, Table 2](https://www.ajpmonline.org/article/S0749379714004036/pdf#page=6) compared a mandatory assessment with a confidential research survey in 2,474 people within 30 days. The clinical positive count was 196 and the research count 206. Only 102 were positive on both. Of 300 positive anywhere, 94 were clinical-only and 104 research-only. The net gap of ten conceals 198 different classifications. The intersection divided by union is 34%, distinct from the paper's positive agreement statistic. This is non-interchangeability, with no gold standard. Timing, recall periods, selection and wording differences preclude attributing the discrepancy to audience alone.

The paper also reports subsequent medical encounters. The mandatory assessment can initiate further evaluation. An AI validated against subsequent billing codes may partly predict access to evaluation. The design cannot separate that pathway from illness severity.

## A closer comparison of forms

[UK deployment survey, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3532328/#T2) alternated identifiable and anonymous forms. Probable PTSD screens were 5/294 versus 15/311. Common mental disorder screens were 52/288 versus 69/302 (reported p=.150). Allocation was predictable and service mix differed. These outcomes cannot substitute for a PHQ-9 depression endpoint. No study here isolates the effect of making a PHQ-9 answer control access to care.

## Provenance

The script reads [trial.xml](https://pmc-oa-opendata.s3.amazonaws.com/PMC4112969.1/PMC4112969.1.xml) and [uk.xml](https://pmc-oa-opendata.s3.amazonaws.com/PMC3532328.1/PMC3532328.1.xml) by pinned digest. US cells manually transcribed and checked against the two service strata. Trial PDF SHA-256 9a13afa5ee803e366526770016171e2bd2b5eba642733ac5bcbee0acc175bea8. Independent review pending.
