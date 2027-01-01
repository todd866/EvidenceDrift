# What happened to the negative tests in a colorectal cancer meta-analysis?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGIROWS.md). Please use public evidence only.

[Bahramirad et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#F5) report pooled colorectal cancer sensitivity of 69% and specificity of 57%. We matched 28 of 30 forest entries to the appendix. **All 28 match when the last two diagnostic counts are read in the opposite order from the header.** That interpretation reconciles 14 rows with their stated sample sizes, contradicts ten and leaves four unresolved.

Changing only those ten rows to the order consistent with their sample sizes raised fitted sensitivity by 7.0 percentage points and specificity by 8.3 points. This is a sensitivity analysis of published aggregates. It cannot recover the authors' input file or establish clinical accuracy for any single assay.

## A result that reverses the apparent direction of a test

[Yang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7360325/) report plasma from 50 colorectal cancer cases and 100 healthy controls. [Appendix A4, row 23](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#AT4) prints 40, 25, 75, 10 in columns labelled true positives, false positives, true negatives and false negatives.

| Reading | Cases | Controls | Sensitivity | Specificity |
|---|---:|---:|---:|---:|
| Printed header | 50 | 100 | 40/50 = 80% | 75/100 = 75% |
| Interchange last two | 115 | 35 | 40/115 = 35% | 10/35 = 29% |

Figure 5a shows 0.35 and 0.29. The text names Yang as the least sensitive study. The two readings preserve the same total of 150. A check on total sample size alone cannot see the difference. The primary paper independently confirms the denominators. We have not verified every threshold count from raw data.

The reverse situation occurs in A4 row 1. [Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817158/) report sensitivity 0.8333 and specificity 0.7647. Reading the last two counts in reverse gives 85/102 and 78/102, consistent with both the source and forest. Applying either convention uniformly breaks some rows.

## Where the sample changes as well

[Xie et al., Figure 6E](https://pmc.ncbi.nlm.nih.gov/articles/PMC7314951/#F6) report early-stage detection with AUC 0.854, sensitivity 91.7% and specificity 69.0%. A4 row 20 lists 202, 69, 152, 19 and 221 cases plus 221 controls. The printed order gives 91.4% and 68.8%. The reverse order gives 57.1% and 21.6%, matching the forest. Even the printed order needs scrutiny. The 221 case specimens span sequencing, training, validation and another analysis. The early-stage result is a subset of a validation cohort with 58 cases and 58 controls.

Similarly, [Pan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6838203/) report an initial 0.92 and an all-stage validation AUC of 0.88. A4 row 28 combines 0.92 with the broad recruitment counts of 135 cases and 45 healthy controls. The validation comparison used 110 and 35. Restoring column order cannot identify a study phase.

## A check that needs no pooling model

At a common threshold, every false negative ranks below every false positive. With sensitivity s and specificity c, a conventional empirical ROC area therefore satisfies s × c ≤ AUC ≤ 1 − (1 − s)(1 − c). This assumes the same scores, sample, direction and deterministic threshold. The [Lean proof](GiRows.lean) checks the pair-count argument conditional on that ordering and two concrete exclusions.

Even allowing half a last digit of rounding in the forest and appendix, A4 rows 13, 15, 16, 17, 19, 20, 21, 22 and 23 exceed the upper bound. For Yang the most generous upper bound is 0.5453 against 0.823. For Xie it is 0.6706 against 0.854. Using the exact count ratios implied by the reversed reading adds row 18. After changing the ten uniquely reconcilable rows, the four remaining exact-count conflicts are precisely the four with neither count order feasible.

## How much changes?

| Matched data | Forest order, sensitivity / specificity | Order reconciled where possible |
|---|---:|---:|
| 28 matched rows | 68.9% / 56.9% | 75.9% / 65.2% |
| 24 with one feasible order | 70.5% / 64.9% | 78.2% / 72.8% |

The [checker](girows.py) pins the open XML and transcribes both columns of Figure 5a in display order. IDs index the appendix from one. We aligned by study label and estimates, using the first of three Ye rows with identical counts for the single Ye point. The second Tian entry (0.95/0.78) and Li J 2020 (0.37/0.59) remain unmapped. Matching by value is partly circular. The 28 matches document numerical compatibility, not independent verification of the mapping. Two equal rounded pooled estimates do not prove the original inputs.

We fit a bivariate binomial random-effects model with correlated normal logits, integrating the likelihood by Gauss–Jacobi quadrature. The two 28-row fits agree within 0.00001 at orders 24 and 48. Dropping one matched row at a time, sensitivity increases by 5.6–7.5 points and specificity by 6.6–8.9. These are perturbation ranges, not confidence intervals. Rows are treated as independent for this calculation even though markers can share participants. We did not refit the published summary ROC area or reproduce the original Stata workflow.

## All five appendices

| Site | Rows | Printed order only | Reverse only | Either | Neither |
|---|---:|---:|---:|---:|---:|
| Stomach | 65 | 59 | 0 | 0 | 6 |
| Liver | 47 | 36 | 4 | 0 | 7 |
| Oesophagus | 11 | 8 | 0 | 1 | 2 |
| Colorectal | 30 | 12 | 14 | 0 | 4 |
| Pancreas | 5 | 3 | 0 | 0 | 2 |

This table tests case and control denominators only. Five rows also have a printed sample total different from cases plus controls. Overall 114 of 158 rows satisfy both the printed column equations and the printed total. Only the colorectal forest was reconciled here. These are marker rows, not 158 independent trials.

The useful next disclosure would be the analysis-ready two-by-two counts linked to the source figure, assay, sample matrix, threshold, recruitment phase and shared cohort identifier. Until then the reported ranking of cancer sites needs rechecking. This audit does not establish that a clinical guideline changed or that a blood test is ready for use.
