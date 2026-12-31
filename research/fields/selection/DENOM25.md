# When does a table error change an inference?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FDENOM25.md). Please use public evidence only.

[Screen](denom25.py) of the [338-paper frame](BIB25.md), PMC version 1 XML. A single header row with a group N and an aligned cell shaped like a count followed by a parenthesised percentage are required. Unmarked numbers in parentheses enter the broad screen. Superscripts and cross-references are excluded because a footnote after 541 otherwise becomes 5411 (PMC12620973). The script reports counts above N separately, then deviations of at least five percentage points from 100 × count/N, then smaller disagreements beyond half the last printed unit. This is an exploratory screen chosen after seeing the EMDR example.

| Screen | Cells | Tables | Papers | Cells above N | Other large discrepancies |
|---|---:|---:|---:|---:|---:|
| Broad | 2654 | 62 | 56 | 1 | 137 |
| Explicit percent sign | 809 | 29 | 26 | 1 | 36 |

Ten papers triggered the broad large/over check. Three triggered the explicit check, including the [EMDR example](EMDR.md). Neither rate estimates the prevalence of bad research. The other 282 papers had no eligible cells. The unmarked screen also catches summaries unrelated to percentages.

## Adjudicating large flags

* [Cortisol study, Table 2](https://doi.org/10.3389/fpsyt.2025.1563819). In each of two groups of 32, seven men are printed as 15.63% and 25 women as 84.37%. Counts exhaust the group and imply 21.875% and 78.125%. The same discrepancy occurs for smoking in controls. No implication for the pooled cortisol effect follows directly.
* [Self-injury study, Table 1](https://doi.org/10.3389/fpsyt.2025.1580235). In 115 controls the occupations sum to 170. The employee entry says 77 (19.13). Substituting 22 would satisfy both the percentage and total. In the 150-person group the analogous candidates for divorced family and rural residence are 19 and 24 in place of 1 and 2. These are possible repairs only.
* [Personality study, Table 1](https://doi.org/10.3389/fpsyt.2025.1596956). The Methods describe 73 incomplete records among 185 patients with MDD and 112 remaining. Trauma, suicide attempt, physical comorbidity, psychiatric comorbidity and hospitalisation instead sum respectively to 3+70, 4+69, 13+60, 60+13 and 3+70. Each gives **73**. If even one item exhausts observed records and is required for completeness, at least 112 patients are incomplete ([Lean](Real.lean), ClinicalSubset.missingLowerBound). Distinct analysis subsets or a reversal of included and excluded counts could explain it. We cannot assign 73 to the regression without its case list.
* The personality study also uses six-month medication response alongside history and clinical assessment in diagnostic adjudication. Sustained antidepressant response supports MDD, while improvement after switching to mood stabilizers can support bipolar disorder. The authors acknowledge possible misclassification. To evaluate a pretreatment diagnostic rule, retain the provisional diagnosis, treatment sequence, response and final adjudication separately. Compare with independent adjudication blinded to medication response. This separates prediction of the local treatment pathway from prediction of a diagnosis transportable across prescribing systems.
* Other denominator explanations include whole-sample shares (PMC12679156, PMC12747837), smaller item-specific totals (PMC11821614, PMC12305813) and conditional or incompletely observed items (PMC12875091). These are leads for reconciliation. The counts alone do not prove mistakes.

## A conclusion that survives reconstructing the relationships

[Prenatal stress study, Table 1](https://doi.org/10.3389/fpsyt.2025.1607470) lists 282 couples. Education counts sum to 272 for women and the first two percentages use 564. The combined prenatal depression median is 4 with quartiles 1 and 2, violating quartile order. The separate binary depression counts nevertheless reconcile.

The ordinary independent Pearson statistic from 56 women and 33 husbands above threshold is 7.0575, matching the published 7.058. For every possible number j of concordant positive couples from 0 to 33, the discordant counts are 56−j and 33−j. Exact two-sided McNemar tests give p between 0.000000238 and 0.01919. The marginal difference of 23/282 (8.16 percentage points) survives at nominal .05 for every pairing. The analogous occupation comparison also survives (p up to .04329). This sensitivity analysis concerns two descriptive contrasts only. It does not assess the paper's actor-partner model or establish causality.

A [primary-source check](CORTISOLSEM.md) changes the pooled healthy-control result in the cortisol review.
