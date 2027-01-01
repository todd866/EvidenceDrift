# Two experiments, the same ANOVA, and a second pattern across 48 measurements

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPANCREAS.md). Please use public evidence only.

A [27 December 2026 investigation by Strange Models](https://strangemodels.com/five-cancer-papers/) flagged repeated values in [a September Nature paper on pancreatic cancer](https://doi.org/10.1038/s41586-026-11051-z). A separate lead pointing to Figure 2b and Extended Data 3h surfaced in [indexed posts attributed to American Debunk](https://www.teapaw.org/AmericanDebunk). We could not verify that post's original timestamp. Both comparisons can be checked directly in the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC13736498.1/41586_2026_11051_MOESM5_ESM.xlsx). We did not use screenshots as data.

## The 24 values reach the statistical analysis

EDFig5 B31–I33 and EDFig6 C40–J42 contain the same 24 distinct numbers in the same order. The first block describes inhibitor and vehicle conditions. The second labels genetic conditions. For example, the CXCR2 inhibitor triplet in D31–33 is identical to the Cxcr2 knockout triplet in E40–42. Reusing a control would not account for that match.

Recomputing the one-way ANOVA from either block gives **F(7,16) = 412.572973** and R² = 0.99449. Statistics rows 391 and 458 both give 412.6 and 0.9945. The rows name different multiple-comparison procedures. The same omnibus result is expected for identical inputs. It cannot count as independent confirmation from two perturbations.

## A second comparison extends beyond exact duplicates

Read down six rows in each column. Subtract the Figure 2b value from the corresponding Extended Data 3h value. Column order below is part of the audit.

| EDFig3 rows 67–72 | Fig2 column and rows | Differences in row order |
|---|---|---|
| B | B26–31 | +0.10 six times |
| C | C26–31 | +0.10, +0.10, +0.14, +0.05, +0.05, +0.08 |
| D, E | D26–31, E26–31 | 12 exact matches |
| F | D6–11 | 0, 0, 0, +0.07, +0.03, +0.07 |
| G, H, I | E6–11, B6–11, C6–11 | 18 exact matches |

**33 of 48 match exactly. All 15 remaining differences are positive multiples of 0.01** to floating-point tolerance. Fig2 identifies rows 6–11 as PaTu8902. EDFig3 labels the corresponding F–I columns sgPhgdh serine concentrations, and the caption identifies HY19636. The values reproduce the reported F statistics for both Fig2 source blocks (27.28 and 20.23) and EDFig3 (67.38). The intervening Fig2 block also reconciles (3.137).

Across the 12 figure sheets, columns A–Z, we scanned consecutive vertical windows of six distinct numeric cells. Five distinct sequence keys among 319 windows recur across sheets when comparing exact values (five pairs). We then rounded to four decimals and compared the last two decimal digits, requiring at least four distinct remainders in each sequence. Among 117 eligible windows, eight keys recur across sheets. **All eight pairs are listed above.** This rule was developed after seeing the lead. It is an exploratory localisation check with no calibrated chance probability.

[Independent checker](pancreas.py) verifies workbook bytes, labels sheets through workbook relationships, reconstructs six ANOVAs and prints every matching sequence location. The evidence establishes a conflict in the published support for the experiments. It cannot determine which values are authentic, whether an export or analysis error occurred, or who was responsible. Original plate-reader exports, plate maps and the version used to prepare the plots would distinguish those possibilities. The rest of the paper was not adjudicated.
