# How surprising are 47 reversed breast cancer signatures?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGENETAIL.md). Please use public evidence only.

We found [47 apparent reversals](GENEVOTES.md) among 199 random gene sets in Rotterdam. Under a deliberately unrealistic model of 199 independent tests with a 2.5% chance each of a significant result in the reverse direction, the probability of at least 47 is about 1.36 × 10⁻³¹. **Keeping the actual patient classifications together gave an estimated probability of 0.0142.** Allowing the most striking count across two cohorts, two scales and two directions gave 0.0754.

## What the signatures have in common

We used our own random 76-gene sets selected in two earlier treated cohorts. Each set ranked patients and split the new cohort in half. We measured how many different ways the 199 sets partitioned the same people using the eigenvalues of the correlation matrix of binary assignments. The participation ratio is the squared sum of the eigenvalues divided by the sum of their squares.

| Cohort | Expression scale | Participation ratio | Variance on first axis | Original direction hits | Reverse hits |
|---|---|---:|---:|---:|---:|
| [Mainz](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE11121) | log | 5.07 | 43.8% | 9 | 0 |
| Mainz | raw | 6.21 | 39.4% | 24 | 3 |
| [Rotterdam](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE2034) | log | 4.48 | 46.8% | 11 | 47 |
| Rotterdam | raw | 5.73 | 41.2% | 4 | 14 |

This describes the geometry of the decisions. It cannot tell us how many biological dimensions drive cancer, or substitute for the number of tests in a correction. In Rotterdam, pairs disagreed on 35.5% of individual classifications on the log scale even as nearly half the variance followed one common axis.

## Replaying the search

Each of 4,999 shuffles reassigned complete follow-up and event pairs within a cohort. All scores saw the same shuffle, including the alternative preprocessing. We counted two-sided log-rank p below 0.05 separately in each direction. For the two-cohort maximum we paired independent shuffles from the two cohorts.

| Where could a count of 47 or more appear? | Shuffles reaching 47 | Plus-one probability |
|---|---:|---:|
| Rotterdam log, reverse only | 70 | 0.0142 |
| Rotterdam, either scale and direction | 213 | 0.0428 |
| Either cohort, scale and direction | 376 | 0.0754 |

The Rotterdam log reverse count averaged 4.80 under permutation. Its variance was 20.3 times the independent binomial benchmark. As a separate check, stratifying the test and shuffling only within oestrogen receptor groups still gave 47 reversals, with 89 shuffles reaching that many (0.0180).

These are exploratory comparisons chosen after seeing the counts. The broadest maximum covers eight counts, excluding other analyses such as majority votes and alternative gene-set generation. It cannot correct for every choice in the project. The null requires exchangeable outcome pairs within the stated groups, including censoring. It does not simulate a treatment effect. The [outcome coding discrepancy](GENEVOTES.md#outcome-provenance) remains unresolved. We used the 107-event version throughout.

The [checker](genetail.py) reuses [the original assignments and source hashes](genevotes.py). It checks the observed counts before reporting the permutation tails. This experiment evaluates our constructed signatures, without evaluating a clinical assay.
