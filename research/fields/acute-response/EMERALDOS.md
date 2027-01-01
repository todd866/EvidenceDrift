# How did an interim breast cancer result become significant in a review?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEMERALDOS.md). Please use public evidence only.

A [2022 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9560885/) describes a significant overall survival improvement with elacestrant in the ESR1-mutant subgroup of EMERALD. The [trial paper, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9553388/) explicitly says the interim survival comparisons were not statistically significant. **The review reproduces the subgroup numbers correctly. It loses the decision rule.**

| Overall survival in the ESR1-mutant population | Hazard ratio | 95% interval | Two-sided P |
|---|---:|---:|---:|
| Interim, [registry outcome 3](https://clinicaltrials.gov/study/NCT03778931?tab=results) | 0.592 | 0.361–0.958 | 0.0325 |
| Final, [EMA Table 38](https://www.ema.europa.eu/en/documents/assessment-report/orserdu-epar-public-assessment-report_en.pdf#page=121) | 0.903 | 0.629–1.298 | 0.58 |

The [analysis plan](https://cdn.clinicaltrials.gov/large-docs/31/NCT03778931/SAP_003.pdf) allocates two-sided alpha 0.0001 to the interim survival test (PDF pp. 36–37). A P value of 0.0325 clears 0.05 but misses that boundary. The review calls the analysis interim and anticipates later results. Its wording can describe nominal significance, but omits the distinction that matters to a confirmatory claim. The final analysis had a 2 September 2022 cutoff and the same arm sizes of 115 and 113. The estimates share participants and cannot be pooled as independent trials. The final interval still permits benefit and harm.

## What the automated screen got wrong

Our [registry screen](OSPRECISION.md) flagged the interval because the square of the hazard ratio exceeds the product of its limits even after allowing for rounding. That would be surprising for a log-Wald interval. The registry analysis description and plan section 4.7.2.1 specify **profile likelihood**, which permits asymmetry. We clear the symmetry flag. The P value is from a separate stratified log-rank test.

The review also prints a malformed trial identifier (NCT0377893b1). Its references 40 and 85 resolve to the same publication, PMID 35584336. Neither duplication of the reference nor the spelling error establishes double counting. The trial, subgroup, endpoint, time of analysis, interval method and testing boundary each carry information that a citation or a hazard ratio alone cannot preserve.

## Did it reach practice?

The [EMA assessment](https://www.ema.europa.eu/en/documents/assessment-report/orserdu-epar-public-assessment-report_en.pdf) distinguishes the interim boundary from the final result. [NICE appraisal papers](https://www.nice.org.uk/guidance/ta1036/documents/committee-papers) also recognise the interim result as nonsignificant. [NICE TA1036](https://www.nice.org.uk/guidance/ta1036/chapter/1-Recommendations) recommends an option for a narrower population after at least 12 months of prior endocrine therapy with a CDK4/6 inhibitor, subject to the other listed conditions. Its rationale cites indirect evidence on time to progression and cost effectiveness. We found no evidence that the review's wording determined this recommendation. A survival claim and a progression claim need separate audits.

[Source check](emeraldos.py) matches the interim numbers, registry method, trial conclusion, review wording and reference identities. The two XML files are hash-pinned. Registry observations are from the 29 December 2026 API snapshot, rechecked on 2 January 2027. The analysis plan (SHA-256 2b76b735ec29d5061dd607c02e470094537598620be208f2198825a99aa94d85), EMA table and NICE decision were checked separately. The code does not infer influence or reanalyse participant outcomes.
