# Does a matched trial ID mean the treatment comparison survived?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREGULATORY.md). Please use public evidence only.

[Turner et al. (2022)](https://doi.org/10.1371/journal.pmed.1003886) reconstructed trials from FDA reviews and compared them with journal publications. We used their Table 2 and [S2](https://doi.org/10.1371/journal.pmed.1003886.s013) and [S7](https://doi.org/10.1371/journal.pmed.1003886.s018) workbooks. We have not independently adjudicated the original regulatory files. The following classifications are theirs.

| FDA classification | Positive journal account | Negative journal account | Unpublished |
|---|---:|---:|---:|
| Positive | 51 | 0 | 1 |
| Negative | 13 | 11 | 28 |

The 104 units here are protocols, including both older and newer cohorts. Multiple protocols can share an article. FDA negative describes an efficacy assessment and does not establish zero treatment effect.

## Two negative trials behind a positive journal result

For desvenlafaxine 309 and 317, S7 gives FDA-based standardised effects of 0.113671 and 0.090514. Inverse-variance weighting gives 0.102 (normal 95% interval −0.079 to 0.283). The journal-based estimate is 0.353 (0.171 to 0.535). [Lean](Regulatory.lean) verifies that no nonnegative weighting of those fixed point estimates can reach the journal result. A refit on pooled data can change the estimates themselves.

The [2008 abstract](https://pubmed.ncbi.nlm.nih.gov/18545056/) explicitly calls the pooling post hoc and attributes inadequate power to high placebo response. Turner et al. also identify a switch from last observation carried forward to a repeated-measures model. S7 gives 472 analysed participants across the two FDA contrasts and 471 for the journal contrast. The estimates involve overlapping patients. No independent-samples test, attribution of the whole change to one method, or inference of intent is justified.

In the newer cohort, the simple mean of 29 broad-dose FDA-based effects is 0.236. Restricting to 24 protocols with publications gives 0.269. Substituting journal estimates gives 0.294, assigning the shared estimate to each protocol only to retain equal protocol weights. The mean within-protocol change excluding 309 and 317 is +0.0035. Narrow dose eligibility retains 12 protocols, all published, with means 0.332 and 0.336. These are descriptive sensitivity calculations, not an independent replication of the authors' weighted meta-analysis.

## Which results reached the 2018 network workbook?

[The crosswalk](regulatory.py) uses registry numbers, protocol codes and a specific study label for 317. Of 30 newer protocols, 26 matched distinct [GRISELDA V2](https://doi.org/10.17632/83rthbp8ys.2) IDs. Publication status agreed for all 26. Desvenlafaxine 223, 304, 308 and 320 remain unmatched by this rule.

* Only 23 matched protocols retain their target drug. Fourteen are FDA-positive, five negative with a negative publication, four negative and unpublished.
* Rows 221–224 retain venlafaxine and placebo for 309 and 317. They cannot transmit the positive desvenlafaxine contrast through those rows. Rows 1133–1134 retain fluoxetine and placebo for vilazodone 244. Turner also excluded 244 from dose-based meta-analyses.

Dose eligibility and different review questions can legitimately remove arms. For evidence retrieval, link protocol, treatment, dose, comparator, outcome, time and analysis before crediting corroboration. A match on publication alone fails even when the publication label is accurate.

Working note. Independent checks pending.

[Which analysis changed the ranking?](METHODS.md)
