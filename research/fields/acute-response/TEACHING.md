# One antidepressant trial, four R packages

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTEACHING.md). Please use public evidence only.

A trial can acquire a second identity in a review and keep it long after its authors and protocol number disappear from the data. We traced [protocol C-1763](C1763.md) through four public R datasets. The mirtazapine and venlafaxine arms appear twice in each, with different denominators and response definitions. The underlying participants overlap. None of these four package appearances is independent clinical confirmation.

| Dataset and pinned documentation | How the records appear |
|---|---|
| [fragility, dat.ad](https://github.com/cran/fragility/blob/fccf6b84ce14428ed351cba4f0e297344aadff1c/man/dat.ad.Rd) | Rows 181 and 184 both record 39 and 47 withdrawals. Denominators change from 130 and 128 to 140 and 135. |
| [mtrank, antidepressants](https://github.com/cran/mtrank/blob/7adaae1a5fafa117b4ad60f7baf7eed767edefaf/vignettes/mtrank.Rmd#L50-L70) | Study IDs 272 and 279 among 179 IDs. The tutorial uses study ID to form comparisons, fits the network and applies a treatment preference criterion. |
| [metabook, Hamza2021](https://github.com/cran/metabook/blob/9097885d89c1b0d3d50ede8642670eef651cfe92/man/Hamza2021.Rd) | IDs 291 and 298 have identical doses. The publication year is 2006 versus 2003. The mirtazapine risk-of-bias label is low versus high. The documentation does not explain that difference. |
| [netdose, antidepressants](https://github.com/cran/netdose/blob/49cac79e644a8f04e5eb45d1b547e3b0ac3c6d2d/man/antidepressants.Rd) | Same two IDs. All 457 rows match metabook on ID, lowercase drug, denominator and responders, preserving multiplicity. This is one shared dataset lineage. |

## A second overlap changes a teaching example

The [fragility example](https://github.com/cran/fragility/blob/fccf6b84ce14428ed351cba4f0e297344aadff1c/man/frag.studies.Rd#L64-L104) uses the first 50 rows and later all 347. Both selections contain rows 12 and 14. Each represents [the same agomelatine study](AGO_PAIR.md), with 26 of 151 versus 21 of 71 withdrawals. For these counts, a two-sided Fisher exact test gives p = 0.05169 and a two-sided Wald test on the log odds ratio gives p = 0.03748.

In an independent comparison across 347 rows, Fisher flags 32 and Wald flags 38 at p < 0.05. Six rows disagree, two from this one trial. Retaining one record per linked protocol leaves 345 rows with 32 and 37 respectively and five disagreements, whichever C-1763 entry is retained. The method disagreement survives. The repeated record exaggerates how often it occurs. This check evaluates the initial tests only. It does not reproduce package fragility indices.

## Checking identity after trial names disappear

[Audit script](teaching.py) verifies SHA-256 hashes of the [source workbook](https://doi.org/10.17632/83rthbp8ys.2) and four pinned package files. Selecting two-row workbook IDs with numeric denominators and all-cause withdrawals reproduces all 347 four-number rows in order. Two other pairs of identical tables map to different drug comparisons (rows 145/194 and 154/291). Deleting every identical row would discard distinct evidence. The Wald calculation adds 0.5 throughout tables containing a zero.

For response datasets the script matches both drug names, both denominators and both responder counts within each study. No exact two-arm agomelatine fingerprint was found in those three datasets. Matching cannot detect every transformation. These are four targeted examples. The audit does not estimate prevalence, establish which package versions informed any publication, or demonstrate a changed prescribing recommendation.
