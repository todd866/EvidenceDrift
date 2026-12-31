# What can a machine recover from a trial results posting?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FPOSTED.md). Please use public evidence only.

Of 1,000 sampled treatment trials, 264 had posted results. **257 had numerical primary group data and 77 had a comparative estimate with two numerical interval limits.** A system that requires the latter field to quantify uncertainty discards many records with usable evidence. Reconstructing a valid comparison from group data can require the design, covariance structure, endpoint definition and analysis plan.

The [plan](POSTED_PLAN.md) was frozen at 3af9d29 before downloading the [outcome modules](https://www.clinicaltrials.gov/policy/results-definitions). Each trial counts once per row. The strict link requires an indexed trial article with the identifier, regardless of which analysis it reports. Rows are separate checks. Some studies have multiple primary tables.

| Available for at least one primary table unless specified | Of 264 posted | With strict link (102) | Without (162) | Estimated % of 29,005 treatment trials (approx. 95% interval) |
|---|---:|---:|---:|---:|
| Primary table | 264 | 102 | 162 | 26.32 (23.63–29.01) |
| Numerical data for two groups in one category | 257 | 101 | 156 | 25.63 (22.96–28.29) |
| Multigroup numerical p-value or estimate | 113 | 51 | 62 | 11.27 (9.34–13.19) |
| Multigroup estimate | 88 | 42 | 46 | 8.80 (7.07–10.53) |
| Estimate and two-sided interval | 77 | 41 | 36 | 7.69 (6.07–9.31) |
| Same for first primary table | 73 | 37 | 36 | 7.27 (5.69–8.85) |
| Same for every primary table | 62 | 35 | 27 | 6.19 (4.73–7.66) |

We weighted the 200 observations per year by each year's share of the treatment frame and used a stratified simple random sampling variance with finite population correction, treating digest order as random. These intervals cover sampling variation alone. An unposted record contributes zero to registry availability. The 36 interval-bearing trials without a strict link show why the registry complements abstract retrieval. Publication elsewhere remains possible. Linkage and posting are selected processes.

[Acquisition](posted_fetch.py) checked the 264 identifiers against the original frame. [Code](posted.py) found no drift in the shared primary fields, completion or first posting dates, or posting flags among those records. We cannot exclude other changes. All **187** eligible intervals contained their estimates with correctly ordered limits. Multiple analyses per study are dependent. A numerical multigroup field could describe a model coefficient or sensitivity analysis. Containment does not establish a valid estimator or a correctly calculated interval. Free text, single-arm summaries and nonstandard encodings can carry additional evidence.

## Three controls selected by the frozen hash rule

* [SENSCIS registry](https://clinicaltrials.gov/study/NCT02597933?tab=results) gives a 40.95 mL/year difference in forced vital capacity decline with limits 2.88–79.01. The [article](https://pubmed.ncbi.nlm.nih.gov/31112379/) agrees after rounding to 41.0 (2.9–79.0). Its missing-data sensitivity analyses put p between 0.06 and 0.10 versus 0.04 in the main analysis. A threshold-based system could reverse its classification with a different imputation model.
* [ORBIT2 registry](https://clinicaltrials.gov/study/NCT02736409?tab=results) reports 36-week relapse among selected induction responders. The [article](https://pubmed.ncbi.nlm.nih.gov/34182150/) percentages imply 10/23 after withdrawal and 6/25 with continued therapy. The difference for continuation is −19.48 points. Registry limits are −45.2 to +8.2. A two-sided Fisher calculation gives 0.2221. The [analysis plan](https://cdn.clinicaltrials.gov/large-docs/09/NCT02736409/SAP_001.pdf) specifies the one-sided alternative favouring continuation, reproducing 0.13058, printed as 0.131. This plan file is dated after primary completion. It explains the calculation without independently proving advance specification.
* [PRIMA registry](https://clinicaltrials.gov/study/NCT02655016?tab=results) and the [primary paper](https://pubmed.ncbi.nlm.nih.gov/31562799/) agree on progression-free survival in the overall population (13.8 versus 8.2 months, HR 0.62). The [final overall survival analysis](https://pubmed.ncbi.nlm.nih.gov/39284381/) gives HR 1.01 (0.84–1.23). Subsequent PARP inhibitor use differed by assignment. Longer time without progression may itself matter. An inference of longer life requires separate evidence.

## One mismatch among the Fisher analyses

The ORBIT2 check prompted an exploratory extension to every primary analysis labelled exactly Fisher Exact. [Recalculation](fisher.py) found 18 entries. Nine matched a two-sided test at reported precision or inequality, four more matched a one-sided tail, and one matched neither. Tail matching does not verify intent. Three repeated-episode analyses and one percentage table without uniquely reconstructible counts were set aside. For the veterans trial we used the analysis comment's explicit pooled counts instead of wave-specific denominators. The psoriasis and other percentage checks assume rounding with at least one decimal place, and the proportion check uses two decimals. Entries sharing a trial are not independent.

The [headache prevention registry](https://clinicaltrials.gov/study/NCT01977898?tab=results) gives 21/27 versus 27/34 and labels p = 0.877 as Fisher Exact. The [protocol, page 4](https://cdn.clinicaltrials.gov/large-docs/98/NCT01977898/Prot_SAP_000.pdf#page=4) also specifies Fisher. The [published counts](https://pubmed.ncbi.nlm.nih.gov/32108686/) agree. The [article methods](https://www.academia.edu/172099925/Prophylactic_Intrathecal_Morphine_and_Prevention_of_Post_Dural_Puncture_Headache) describe chi-square for the primary outcome. Uncorrected Pearson gives 0.876987, Fisher two-sided 1.000 and the smaller one-sided tail 0.560482. This supports a method-label discrepancy. Neither calculation shows a clear difference. The evidence does not establish why the method changed or any intent.

Page hashes · Structured counts · Fisher comparisons · [Checks](test_posted.py)
