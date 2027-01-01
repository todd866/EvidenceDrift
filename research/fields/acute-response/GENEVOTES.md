# Do replicated gene signatures agree about the same patient?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGENEVOTES.md). Please use public evidence only.

Two of our randomly generated breast cancer signatures, picked without replacement from the 199 that [passed the same prognostic test in two treated cohorts](GENEGEOMETRY.md), disagreed on **36.2% of Mainz classifications** on average. In Rotterdam they disagreed on **35.5%**. The majority vote had little association with subsequent events in Mainz. In Rotterdam its designated high-risk group had fewer events relative to follow-up than its low-risk group.

These are stress tests of an imposed analysis. The 199 signatures are our random sets. They are separate from the published Veridex classifier.

## Hold the gene sets and direction fixed

We froze the sets that reached two-sided log-rank p below 0.05 in the same direction in GSE25055 and GSE25065. Each contains 76 genes. We used the original discovery sign to define the higher-risk side. For each new cohort we averaged log2(1 + intensity) across probes per gene, standardised each gene across patients and averaged the 76 values. Each set labelled half the cohort higher risk, using the within-cohort median. This transfers a ranking rule. It does not transfer an absolute risk threshold or support scoring one patient in isolation.

| Across 199 classifications per person | [Mainz](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE11121) | [Rotterdam](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE2034) |
|---|---:|---:|
| People | 200 | 286 |
| At least a quarter of votes on each side | 96 | 127 |
| At least 40% on each side | 34 | 44 |
| Unanimous | 0 | 0 |
| Majority changes using unlogged intensities | 23 | 30 |

For k high votes, k × (199 − k) pairs disagree. We divided by the 19,701 possible pairs, averaged across people and cross-checked by direct enumeration. Independently random balanced splits would disagree about half the time. Agreement above chance can coexist with considerable disagreement about individuals.

## Do the outcome associations travel?

| Full follow-up | Mainz | Rotterdam |
|---|---:|---:|
| Recorded events | 46 | 107 |
| Same direction, nominal p below 0.05 | 9 | 11 |
| Opposite direction, nominal p below 0.05 | 0 | 47 |
| Majority log-rank z | +0.13 | −2.57 |
| Majority two-sided p | 0.897 | 0.010 |
| Majority p using unlogged intensities | 0.100 | 0.148 |

Only **one** of the nine Mainz hits passed again in the original direction in Rotterdam. Two passed in the opposite direction. Those nine still disagreed on 35.3% of Rotterdam classifications. We used Mainz to select these nine, so their Mainz performance is selected.

We shuffled time and event status together across patients 999 times within each cohort, holding all signature memberships fixed. The upper-tail permutation probabilities for the number passing in the original direction were 0.137 in Mainz and 0.133 in Rotterdam, and 0.163 for the final one of nine. This assumes exchangeability and preserves dependence between the signatures. These tests do not test for excess reversals.

The negative Rotterdam majority statistic persisted within oestrogen receptor strata (z = −2.58). Changing preprocessing weakened it (z = −1.45). Clinical setting, treatment, sample handling, measurement scale and endpoint definitions all vary. We cannot assign the reversal to one cause. The earlier cohorts were treated, while [Mainz](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE11121) and [Rotterdam](https://pubmed.ncbi.nlm.nih.gov/15721472/) studied node-negative patients without systemic adjuvant therapy. This is an exploratory transport test, not evidence that a treatment changes the direction of a gene effect.

## Outcome provenance

We used the deposited t.dmfs and e.dmfs fields, without treating them as overall survival. For Rotterdam we recovered follow-up from [breastCancerVDX 1.52.0](https://bioconductor.org/packages/3.24/data/experiment/src/contrib/breastCancerVDX_1.52.0.tar.gz), restricting to VDX and matching all 286 unique GEO accessions by filename. The GEO summary reports 106 distant metastases. The linked file records 107 events. We could not establish the reason. Censoring each event in turn at its recorded time gave zero or one same-direction hit among the nine and majority z between −2.69 and −2.48. This probes a single status change only. Distinct sample accessions across series cannot exclude all patient overlap.

The [aggregate checker](genevotes.py) uses the original gene-set generator and its four pinned inputs plus [gse11121.gz](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE11nnn/GSE11121/matrix/GSE11121_series_matrix.txt.gz), [gse2034.gz](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE2nnn/GSE2034/matrix/GSE2034_series_matrix.txt.gz) and vdx.rda from the package above. The analysis used rdata 1.1.0 and read only the phenotype table from the converted object. The majority tests were checked against SciPy. The sensitivities share patients and are unadjusted for multiple testing.
