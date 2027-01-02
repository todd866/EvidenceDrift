# Almost every cancer–control comparison crossed a study boundary

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCORETIES.md). Please use public evidence only.

We pooled the published cancer scores in [miRBiT](https://doi.org/10.1093/bib/bbag189) [Supplementary Table S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13109054.1/bbag189_supplementary_materials.zip). **AUC was 0.9914 across eight validation series. It was 0.4853 and 0.4834 inside the only two series that contained both classes.** These AUCs are our reconstruction. The Results section already discloses the poor binary calls in those groups.

An AUC asks how often a cancer sample outranks a control, counting ties as half. Of 1,342 × 3,727 possible pairs, only 39,964 of 5,001,634 (0.80%) come from the same series. Four series supply only controls and two supply only cases under the paper's grouping. A score that simply assigns every sample its own series' observed cancer fraction reaches **0.9945**. This deliberately uses the answers to describe the design. It cannot predict a new patient. It shows how little within-study discrimination the pooled statistic requires. It does not establish that the classifier learned study identity.

## Could a better threshold fix it?

| Validation series | Cases called positive | Controls called positive | Pairs with identical score | AUC | Best threshold BA | Best score lookup BA |
|---|---:|---:|---:|---:|---:|---:|
| [Breast](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110317) |918/921|37/37 benign|28,010/34,077|0.4853|50.00%|54.23%|
| [Mixed cancers](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE85589) |192/203|29/29 including 19 healthy and 10 with cholelithiasis|4,712/5,887|0.4834|50.99%|54.43%|

Balanced accuracy (BA) gives sensitivity and specificity equal weight. We tried every high-score cutoff. Then we let each distinct printed cancer score take whichever decision maximises BA on those very observations. For c cases and b controls in a score bucket, add the larger of c/(2 × total cases) and b/(2 × total controls). Even this optimistic ceiling barely exceeds chance. The information lost in reducing a molecular profile to that score cannot be recovered by recalibrating it alone. Whether the full profile holds useful information remains open.

## Same cases, different comparison

In the [test data](BENIGN.md), hold the site-specific cancer samples fixed and change only the comparison group. These are descriptive contrasts chosen after inspection.

| Series | Cases | Reference group and AUC | Alternative group and AUC |
|---|---:|---|---|
| GSE112264 |809 prostate|non-Cancer (41) 0.9991|negative biopsy (241) 0.4993|
| GSE164174 |1,417 gastric|Non-cancer B (425) 1.0000|Non-cancer A (487) 0.5194|
| GSE73002 |1,279 breast|non-cancer (2,683) 0.9696|benign breast disease (54) 0.5102|

ST3 and ST6 give the same ranks as measured by these AUCs. A negative biopsy is a recorded result. Group A is a source label. Neither warrants assuming perfect ascertainment. The cohorts differ in clinical spectrum and potentially collection, processing and recruitment. These comparisons cannot separate those explanations. They also cannot estimate accuracy in a representative screening population. A useful next test would put cancers, symptomatic mimics and healthy controls through the same collection pathway at several new sites, reporting each contrast separately.

## Accounting for the validation rows

ST1 lists 5,077 included samples. S4 has 5,069 unique accessions. Of 79 GSE134108 entries, all 71 on GPL21263 appear and none of the eight on GPL18941 do. The text describes 71 here. Separately, the text reports 1,776 correct out of 1,785 for GSE117064. S4 contains 1,712 negative and nine positive calls among the 1,721 included in ST1. The remaining 64 have no S4 call. We neither credit nor penalise them. The other single-class counts reproduce (145/147, 133/142, 1,596/1,601 and 196/197). The denominators need reconciliation.

[Replay](scoreties.py) uses the four hash-pinned inputs in [the earlier check](benign.py) in the same order, reads GEO matrix headers for the eight validation series and checks the pooled ranks with SciPy. GSE85589 follows the paper's 203/29 grouping including two GIST samples among cases. Counts refer to accessions. [Profile reuse](MIRBIT.md) makes independent-patient inference unsafe. No significance tests or misconduct inference.
