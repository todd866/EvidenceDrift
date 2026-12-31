# What did 89.3% sensitivity measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCORTISOLROC.md). Please use public evidence only.

[Jiang et al.](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1563819/full), clinical sample, Table 4 and the adjacent association and prediction results. This check is independent of the [meta-analysis extraction](CORTISOLSEM.md).

The case definition includes behaviour in the preceding month. The three comparison groups include healthy volunteers. The reported classification exercise cannot by itself establish how well a test given today forecasts a subsequent event in depressed patients.

## Reconstructing the threshold counts

The recruitment description and Tables 2–3 give 33 cases and 98 others. The association paragraph gives 32 and 99. Table 4 labels both percentage columns sensitivity. We use the Results text, which calls the second specificity.

| Hair segment | Sensitivity | Specificity | AUC | Spearman r |
|---|---:|---:|---:|---:|
| 0–1 cm | 89.3% | 52.6% | .728 | −.314 |
| 1–2 cm | 89.3% | 54.4% | .713 | −.312 |

For ordinary unweighted patient counts, a positive denominator up to 33 and nearest rounding to one decimal percent, only 25/28 yields 89.3%. If both segments have the same number of controls, at most 99, only 30/57 and 31/57 fit both specificities. These are arithmetic candidates. We have no evidence that 46 participants were excluded.

## A second constraint from ranks

For m cases, n controls and N = m+n, let A be empirical ROC area giving half credit for ties. Take the same raw marker, same binary outcome and same people for the Spearman calculation. Reversing marker direction changes only the sign of the correlation and replaces A by 1−A.

The difference of mean marker midranks between groups is N(A−½). To see this, cases contribute m(m+1)/2 in within-case ranks and mnA from comparison with controls. The binary outcome's midranks are an affine transformation of the case indicator. Its correlation with marker ranks thus has absolute value √(mn) |A−½| divided by the population SD of marker ranks. Averaging tied ranks only reduces the rank variance from (N²−1)/12. Hence

    |r| ≥ |A−½| √(12mn / (N²−1)).

Allowing ±.0005 on A and r gives the following lower bounds, displayed to four decimals.

| Cases / controls | Minimum absolute r for 0–1 cm | Minimum absolute r for 1–2 cm |
|---|---:|---:|
| 33 / 98 | .3421 | .3196 |
| 32 / 99 | .3386 | .3163 |
| 28 / 57 | .3704 | .3460 |
| Maximum absolute r allowed by print | .3145 | .3125 |

[Lean](Real.lean), namespace CortisolROC, checks uniqueness of the count candidates under common denominators and the six squared endpoint inequalities. The rank argument above supplies the statistical premise. [Integer enumeration](cortisolroc.py) allows control counts to vary by segment. Even the most permissive compatible splits, 28/97 and 28/90 respectively, imply minima .32858 and .31317. It also checks the rank algebra on all 2,184 nonconstant seven-person score vectors with three possible levels and three cases.

The same-sample empirical interpretation fails. Different analysis sets for correlations and curves, observation weights, a smoothed ROC or another scoring variable would require separate treatment. To adjudicate, obtain per-analysis inclusion counts and exclusions, outcome coding, the scores used to rank participants and each threshold's two-by-two table. No individual records are needed to check the denominators.
