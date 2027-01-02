# How did a diagnostic threshold become an almost perfect cancer test?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVARIAN.md). Please use public evidence only.

A [2025 review, Table 1, ovarian row 32](https://pmc.ncbi.nlm.nih.gov/articles/PMC12781454/#Tab1) reports an area under the ROC curve (AUC) of **0.979** for serum miR-193a-5p. The review highlights the marker in its results. [Ren et al., pages 741–742](https://por.hu/2018/24/4/0739/0739a.pdf#page=3) give **0.979 as the expression cutoff**. Their Table 1 and discussion give **0.708 as the AUC**. Both papers agree on 45 cases, 40 healthy controls, sensitivity about 67% and specificity about 73%.

A cutoff specifies where to split a score. Changing measurement units can move that number. AUC describes how frequently a randomly chosen case outranks a control, giving ties half credit. A strictly increasing rescaling preserves that ranking.

| Input treated as AUC | Approximate 95% interval using the review's method |
|---|---|
| 0.979 | 0.949–1.000 |
| 0.708 | 0.599–0.817 |

The first reproduces the published interval using the Hanley–McNeil approximation capped at 1. This is consistent with using the cutoff in a downstream calculation. The second is a sensitivity calculation using the source AUC. We have neither the analysts' spreadsheet nor the underlying scores. The review pooled four other ovarian markers. This changes a highlighted individual estimate. No pooled effect or clinical recommendation has been shown to change.

## Detecting the error without knowing the cutoff

For a single empirical ROC at one threshold, every false negative ranks below every false positive. That excludes at least FN × FP successful orderings among the case-control pairs. Ren reports 30 of 45 cases detected and 29 of 40 controls correctly excluded. At least 15 × 11 of 1,800 pairs go the wrong way. The AUC cannot exceed **0.9083**. The source's 0.708 passes this bound.

The source also has unresolved problems of its own.

| Ren Table 1 | Printed AUC | Largest compatible AUC |
|---|---:|---:|
| miR-193a-5p | 0.708 | 0.9083 |
| HE4 | 0.877 | 0.7678 |
| CA125 | 0.900 | 0.8411 |
| Combined model | 0.996 | 0.9983 |

This check requires the same people, score, orientation and classification rule throughout. A different score, smoothed ROC or separately averaged analysis would need separate documentation. Passing the bound does not validate an estimate.

## How widespread are the warning signs?

[Screening code](ovargrid.py) reads all 80 marker rows of the review's first table. For each available rate we looked for any integer numerator over the listed denominator within half a percentage point, allowing either rounding direction at ties.

| Section | Rows | Both rates available | At least one incompatible rate | Still incompatible allowing one percentage point |
|---|---:|---:|---:|---:|
| Ovarian cancer | 46 | 33 | 12 | 7 |
| Endometrial cancer | 21 | 12 | 4 | 3 |
| Polycystic ovary syndrome | 13 | 10 | 2 | 0 |

Rows can share patients. Missing assays, subsets, smoothing, cross-validation and rounding between publications can all break a simple count reconstruction. **18 of 55 is a screening yield in one table**, with no claim that 18 studies are wrong.

Two rows fail a stronger check even without using sample sizes. Allowing rounding, AUC must lie between sensitivity × specificity and 1 − (1 − sensitivity) × (1 − specificity). Besides row 32, ovarian row 25 gives AUC 1.000 at sensitivity 0.58 and specificity 0.60. Those rates permit at most 0.836075. The [primary paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9996378/) requires separate investigation of which measurements were combined.

## A second route into the same table

Row 29 highlights RP5-837J1.2. A [2022 meta-analysis abstract](https://pubmed.ncbi.nlm.nih.gov/35033662/) gives the same 0.996 AUC, 97.3% sensitivity and 94.6% specificity as [El-Shal et al., Table 3](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/iub.2153#page=9). The [study abstract](https://pubmed.ncbi.nlm.nih.gov/31520466/) describes 50 cases, 42 benign lesions and 45 healthy controls. Neither percentage is attainable from the full 50 versus 45 comparison. More importantly, changing the denominators cannot make the entire row work.

For a common confusion matrix, multiplying the odds of sensitivity and specificity gives the same value as multiplying the odds of positive and negative predictive value. Both equal (TP × TN)/(FP × FN). Allowing rounding to the printed precision, the first product lies between **613 and 650**, the second between **1,074 and 1,188**. This is a joint constraint. It cannot identify the erroneous field or disprove the AUC by itself.

[Lean 4.36.0 proofs](Ovarian.lean) exclude a common nonempty integer table for each of the three RNA rows and the combined panel, separately. For the panel the contradiction uses specificity, positive predictive value and accuracy. The [exact arithmetic checker](ovarian.py) gives bounds and enumerates tables up to 137 participants. The three conventional comparator rows admit some smaller tables. The RNA values were manually transcribed. Lean checks the inequalities, while source interpretation and the common-table assumption remain open to review.

We reached the 2022 paper through a citation to a [recently retracted cervical cancer paper](https://doi.org/10.1080/15384047.2026.2766699). The cervical experiment supplies none of these ovarian estimates. The citation provided a search path only.
