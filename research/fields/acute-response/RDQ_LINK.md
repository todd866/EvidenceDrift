# A recovery questionnaire can agree with a clinician today and tell us little about six months from now

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRDQ_LINK.md). Please use public evidence only.

In a [Rhode Island outpatient study](https://pubmed.ncbi.nlm.nih.gov/22569085/), **77 of 140 people** who met the Hamilton depression remission threshold and answered a direct question about remission said they were not in remission. They also reported worse functioning, coping and quality of life than those who said they were. [A related analysis](https://pubmed.ncbi.nlm.nih.gov/22887476/) found disagreement in the other direction. About a quarter of people scoring 8–12 considered themselves in remission. These reports concern the same research programme. They should not be counted as independent replications.

Does measuring more of what patients care about improve prediction? A [prospective study across 39 Spanish centres](https://doi.org/10.1186/s12888-016-1067-3) followed 613 people who had already reached clinician-rated remission after acute treatment. The 41-item Remission from Depression Questionnaire (RDQ) covers symptoms, functioning, coping, life satisfaction and well-being. The researchers classified scores of 27 or less as remission. That questionnaire and the direct question above are different measurements.

## What would an alert do?

Imagine flagging RDQ scores above 27 to identify people whose clinician-rated Hamilton score exceeds 7 at month six. This is a retrospective calculation using [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5069830/#Tab1). The study did not test an alert. Hamilton status serves as the specified target, with no assumption that it captures everything patients mean by recovery.

| Questionnaire timing | Flagged, above Hamilton cutoff | Missed, above cutoff | Flagged, at or below cutoff | Unflagged, at or below cutoff | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| Baseline | 12 | 42 | 121 | 396 | 49.4% |
| Month six | 44 | 9 | 50 | 462 | 86.6% |

Balanced accuracy averages the fractions correctly classified within each Hamilton group. Even restricting both calculations to the very same people with both questionnaires, the concurrent result exceeds the forecast by **36.29 to 38.51 percentage points** across every linkage consistent with those categorical counts. This range concerns missing linkage in this sample. It is not a population confidence interval. Same-day agreement provides no lead time.

Suppose every missed case costs m and every false alarm costs f, with positive fixed costs and no other consequences. At baseline the alert costs 42m + 121f. To beat flagging nobody, m/f must exceed 121/12 (10.08). To beat flagging everybody, it must be below 396/42 (9.43). **No ratio satisfies both.** At month six the corresponding interval is 1.14 to 51.33, excluding the exact endpoints. The comparison uses the available cases at each time. It evaluates one threshold and one target. It says nothing directly about the benefit of actually intervening.

The authors also found no clear predictive association for continuous baseline RDQ after adjustment, or for several secondary outcomes including relapse. The cohort was selected for low baseline Hamilton scores and only 54 of 575 assessed at six months were above the cutoff. This limits generalisation. The study disclosed Eli Lilly funding and employee participation.

## Can we forecast the patient's later questionnaire status instead?

Table 1 gives both questionnaire visits separately against the same six-month clinician rating. It leaves out the link between visits. Among the 575 with a clinician rating, anywhere from **2 to 62** people could miss the RDQ threshold at both visits. The 38 without a six-month Hamilton rating are outside this calculation.

Even fixing which kinds of observations are missing leaves the following possibilities. In both examples four missing baseline scores pair with later remission and ten missing follow-up scores pair with baseline remission. The other 561 observations are complete pairs. Both examples preserve the published categorical counts within each Hamilton group.

| Constructed example | Later RDQ nonremission among baseline RDQ nonremitters | Among baseline RDQ remitters |
|---|---:|---:|
| Low persistence | 3/133 (2.3%) | 91/428 (21.3%) |
| High persistence | 62/133 (46.6%) | 32/428 (7.5%) |

Even the direction changes. Any algorithm given only those counts and asked for a single integer persistence count must be at least 30 people off in some compatible world. Guessing 32 attains that worst-case bound. These are possible tables, not recovered individual histories. A transition table crossing the two RDQ visits within each Hamilton group would resolve this uncertainty.

## A reporting issue for automated extraction

The results paragraph gives an adjusted odds ratio of 0.89 (0.59–1.33, p = .568) for baseline RDQ remission predicting sustained remission. [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5069830/#Tab3) assigns that exact triplet to healthcare use and reports 0.76 (0.38–1.52, p = .439) for Hamilton remission. Both intervals include one. An automated synthesis could silently substitute a different outcome while preserving the headline. The article's categorical counts drive the calculations above.

[Python](rdq_link.py) checks the [source XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC5069830.1/PMC5069830.1.xml) hash and enumerates paired tables. [Lean 4.36.0](RdqPersistence.lean) proves the attainable range, reversal, worst-case error and alert cost inequalities. The proofs concern arithmetic under the reported margins. See also [two remission scales in an antidepressant trial](ADOPT_JOINT.md).
