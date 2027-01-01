# How many different breast cancer signals do 199 replicated gene sets represent?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGENEGEOMETRY.md). Please use public evidence only.

We drew 5,000 random sets of 76 genes. **199 separated patients by distant relapse-free survival in the same direction in two cohorts.** Subtracting the average expression across the gene pool left almost the same number of successes (201), but only **85** sets appeared on both lists. The number of results looked stable while the identity of the genes changed.

The published 76-gene classification also passed a demanding check in a separate untreated cohort. None of the 5,000 random scores separated five-year time to distant metastasis as strongly. These findings can coexist. A score can be prognostic even when many gene lists track related patient differences.

## Two treated cohorts

We used the [Hatzis et al.](https://jamanetwork.com/journals/jama/fullarticle/899864) discovery and validation series. The outcome includes distant metastasis or death. We split each cohort in half at each gene-set score and used two-sided log-rank tests over all follow-up.

| Analysis | Discovery, 310 people | Validation, 198 people | Below 0.05 in both, same direction |
|---|---:|---:|---:|
| Original random scores | 842 | 607 | 199 |
| Original scores, tests stratified by proliferation quintile | 463 | 505 | 83 |
| Scores centred within each patient, unstratified | 871 | 618 | 201 |

These are nominal thresholds across correlated tests. Replication here means agreement of direction and threshold across cohorts with a new median in each. No absolute cut point was transferred. The strongest discovery split had a log-rank z of 5.01 and just 0.10 in validation.

We retained the 842 discovery hits and permuted the validation time and event indicator together across patients, keeping all gene correlations intact. Among 199 shuffles, the median same-direction count was 16, the 95th percentile 54.2 and the maximum 142. None reached 199. This check assumes exchangeable follow-up pairs under the null. Shared clinical or technical structure, treatment, censoring and subtype could all contribute to the observed association.

## Redundancy in the patient groups

The 199 sets covered 8,670 distinct symbols. We represented each split as a vector of patient memberships. For their correlation matrix R, the participation ratio is trace(R)² / trace(R²). Identical or reversed splits count as one direction. Orthogonal splits each add a direction.

| Cohort | Dimension of the 199 selected splits | Median for 199 unselected sets | Range across 199 random draws |
|---|---:|---:|---:|
| Discovery | 15.90 | 38.41 | 33.87–42.84 |
| Validation | 19.80 | 40.08 | 34.99–44.51 |
| TRANSBIG | 9.14 | 9.15 | 8.44–10.04 |

The comparator draws sample from all 5,000 sets without regard to outcomes and can include selected sets. Both treated cohorts helped select the 199. In TRANSBIG, we transferred only the gene lists and made median splits without using its outcomes for this comparison. The extra concentration of the selected sets did **not** carry over. The table measures redundancy in classifications, not the intrinsic dimensionality of cancer.

Among 12,129 pairs sharing no genes, root mean square correlations of the selected splits were 0.237 and 0.211 in the treated cohorts. Independent balanced labels would yield about 0.057 and 0.071. Physical gene overlap alone cannot explain this.

Subtracting each patient's mean standardised expression across all 12,497 eligible genes increased the dimension across all 5,000 discovery splits from 46.7 to 106.9 and validation splits from 49.3 to 98.1. The shared level may include biology as well as measurement effects. We have no basis here to declare either preprocessing choice correct.

## A positive control in TRANSBIG

[Desmedt et al.](https://pubmed.ncbi.nlm.nih.gov/17545524/) reported time dependence of the 76-gene classifier. We kept its published 143 Poor and 55 Good assignments for 198 patients. Each random score instead assigned its highest 143 to the higher group. Entries count random sets equalling or exceeding the absolute log-rank statistic of the published classification.

| Outcome and horizon | Published split p | Random sets as strong / 5,000 | Proliferation-stratified p for published split | Random sets as strong after stratification |
|---|---:|---:|---:|---:|
| Distant metastasis, five years | 0.000455 | 0 | 0.0178 | 72 |
| Distant metastasis, full follow-up | 0.0491 | 192 | 0.271 | 1,827 |
| Death, five years | 0.00727 | 23 | 0.0892 | 268 |
| Death, full follow-up | 0.0531 | 257 | 0.222 | 1,564 |

Five years means censoring at 1,826 days. The five-gene proliferation proxy alone split at the same size gave p = 0.000500 for early metastasis. Similar p-values do not establish equal accuracy. The published classifier has a different construction from a simple average. Matching list size and group counts does not match training effort. The benchmark fractions are descriptive. Time-dependent effects can weaken a full-follow-up log-rank comparison. No treatment benefit is estimated.

## Methods and sources

Following the question raised by [Venet, Dumont and Detours](https://doi.org/10.1371/journal.pcbi.1002240), we tested our own scoring procedure. We averaged probes within each single-symbol gene and standardised genes across patients separately by cohort. Of 12,502 common variable genes, we reserved MKI67, AURKA, BIRC5, CCNB1 and MYBL2 for a simple mean proliferation proxy. This is not a commercial assay. We sampled 76 distinct remaining genes per set, allowing reuse between sets, and averaged their standardised values. Stratification sums observed-minus-expected event counts and variances within proxy quintiles. It neither removes all proliferation nor establishes a causal pathway.

The [aggregate analysis](genegeometry.py) pins the following compressed GEO files by hash. Its input directory contains [gse7390.gz](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE7nnn/GSE7390/matrix/GSE7390_series_matrix.txt.gz), [gse55.gz](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE25nnn/GSE25055/matrix/GSE25055_series_matrix.txt.gz), [gse65.gz](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE25nnn/GSE25065/matrix/GSE25065_series_matrix.txt.gz) and [gpl96.gz](https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL96/annot/GPL96.annot.gz). It checks selected unstratified calculations against SciPy. All comparisons are exploratory. See also the [paired endpoint audit](PAIREDCLOCK.md).
