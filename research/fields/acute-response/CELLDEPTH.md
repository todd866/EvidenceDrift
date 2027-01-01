# Can imaging more cells make an arbitrary group difference look more convincing?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCELLDEPTH.md). Please use public evidence only.

At 10 cells per sample, a test treating cells as independent called **30.2%** of arbitrary comparisons significant. At 1,000 cells, it called **89.2%** significant. The sample count and assignments stayed fixed. Shuffling intact cell profiles between samples brought the latter rate down to **5.4%**.

This is our stress test on [Keren et al.'s triple-negative breast cancer data](https://doi.org/10.1016/j.cell.2018.08.039). We imposed the test and artificial groups. We make no claim that the authors used this comparison. It tests a possible explanation for the [earlier field-level finding in a different study](FIELDJACK.md).

## What is lost when the specimen label disappears?

For each comparison both analyses produce the same difference of means. Every sample contributes exactly the same number of cells. One two-sided Welch test uses individual cells to estimate uncertainty. The other uses one mean per sample. The table gives the percentage below p = 0.05.

| Cells per sample | Cells as units | Samples as units | Shuffled, cells as units | Shuffled, samples as units |
|---:|---:|---:|---:|---:|
| 10 | 30.17 | 3.56 | 4.92 | 4.85 |
| 30 | 50.35 | 3.53 | 5.09 | 4.89 |
| 100 | 68.67 | 3.36 | 4.62 | 4.94 |
| 300 | 81.04 | 3.48 | 4.82 | 5.00 |
| 1,000 | 89.15 | 3.41 | 5.41 | 5.03 |

We shuffled complete five-marker vectors across sample slots. That preserves every measured value and the joint distribution of the markers in the selected cells. It breaks their grouping by specimen. The result implicates sample structure but cannot distinguish tumour biology, cell composition, staining, batch or other sample-specific effects.

## An imaging budget

Suppose a measurement is a common mean plus an independent sample effect of variance B and independent cell noise of variance W. With n samples and m cells each, the variance of the grand mean is B/n + W/(nm). At a fixed total cell count, the scaled variance is **mB + W**. Putting twice as many cells into half as many specimens doubles the first term. The second stays fixed.

[CellDepth.lean](CellDepth.lean) checks the arithmetic implication for nonnegative integer-scaled variances, including strict improvement with more samples when B is positive and equality when it is zero. Checked with Lean 4.37.1 and Std. It assumes the variance formula and does not establish that the model fits these samples. The empirical test uses no fitted variance components. This budget argument concerns a population mean. More depth may be essential for rare cells or for mapping spatial structure.

## Source and checks

The [aggregate checker](celldepth.py) reads the [Angelo Lab archive](https://www.angelolab.com/_files/archives/302cbc_72cbeda2c99342c0a1b3940d6bac144f.zip?dn=TNBC_shareCellData.zip) and pins cellData.csv by SHA-256. It uses all 201,656 rows as the sampling pool, including unidentified objects. The five markers shared with the previous panels are CD4, CD8, CD20, CD3 and Ki67. At 1,000 cells their cell-level rates range from 76.36% to 95.06%.

The paper describes 41 patients. The cell file has 43 sample labels and the classification file has 41, with 40 in common. We do not infer 43 distinct patients. Restricting to the intersection gives **88.56%** by cell, **2.82%** by sample and **5.13%** by shuffled cell at 1,000 cells per sample.

For each pool we drew 500 balanced or near-balanced assignments and reused them across 20 nested subsamples without replacement and all depths. We averaged equally across assignments, draws and markers. These are dependent Monte Carlo comparisons on a fixed archive. They estimate neither the error rate of a published cancer claim nor the prevalence of this problem. The script checks the vectorised tests against SciPy at each depth and checks that shuffling preserves marker totals. The runs used NumPy 2.6.0 and pandas 3.1.2.
