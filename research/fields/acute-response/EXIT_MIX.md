# How often does better retention coexist with more side-effect withdrawals?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEXIT_MIX.md). Please use public evidence only.

In **88 of 125** placebo-controlled study IDs with lower overall withdrawal rates on antidepressants and complete withdrawal counts, a larger fraction of the active arm left because of side effects. The opposite combination occurred in five of the 247 complete IDs. The denominator for the first result selects on better retention. Across all complete IDs the first pattern occurred in **88/247 (35.6%)**.

[Cipriani and colleagues](https://pubmed.ncbi.nlm.nih.gov/29477251/) used discontinuation for any reason as primary acceptability and also analysed adverse-event withdrawals separately. The paper already distinguishes the endpoints. Our question is what gets lost if someone carries only its primary measure forward as a claim about tolerability.

## Holding the study fixed

[GRISELDA V2](https://doi.org/10.17632/83rthbp8ys.2) contains 522 study IDs. Of 304 with placebo, 265 had numeric randomised denominators and total withdrawals in every arm. Of these, 247 also had side-effect counts throughout. We combined active arms by summing counts and denominators within each ID, counting placebo once. A multi-drug study therefore compares its particular active mixture with placebo. Results below weight IDs equally.

| Required margin in each direction | Complete IDs with fewer total withdrawals on active treatment by more than this margin | Of those, more side-effect withdrawals by more than this margin |
|---|---:|---:|
| 0 percentage points | 125 | 88 |
| 2 points | 99 | 50 |
| 5 points | 68 | 24 |

In the 144 complete two-arm studies, the corresponding fractions were 55/81, 36/70 and 21/55. The margins are descriptive sensitivity checks chosen for this audit. They carry no clinical or statistical significance threshold.

Across 247 complete IDs the average active minus placebo difference was **−1.92 percentage points overall, +5.20 for side effects and −7.12 for remaining withdrawals**. In each of the 24 cases in the last row, the remaining withdrawal rate must have fallen by more than ten points under a shared roster and mutually exclusive exit classification. The residual includes every other reason. We cannot assign it all to symptom relief.

## Two drugs singled out in the review

The review found fewer all-cause discontinuations than placebo for fluoxetine and agomelatine. Restricting each comparison to its own drug arms and placebo with complete counts gives these direct estimates. Studies may contribute to both rows.

| Drug | IDs | Mean total difference | Mean side-effect difference | Opposing directions as above |
|---|---:|---:|---:|---:|
| Fluoxetine | 32 | −3.17 pp | +4.16 pp | 10 |
| Agomelatine | 13 | −2.72 pp | +0.43 pp | 4 |

The agomelatine side-effect difference is small. These are raw study averages, with sampling noise, different doses and follow-up windows. They do not reproduce the network odds ratios or establish individual treatment effects.

## Missing reasons

Of 132 IDs with better retention, seven lacked complete reasons. Let each missing side-effect count range from zero to that arm's total withdrawals. The first pattern then occurs in **88–95 of 132** (66.7–72.0%). The other 11 incomplete-reason IDs cannot qualify because their total withdrawal rates already rule it out. Allowing all 39 IDs missing totals or denominators to go either way gives a conservative outer bound of **88–134 of 304**. This assumes numeric entries are correct and says nothing about studies absent from the workbook.

[Python](exitmix.py) checks the workbook hash, prints each included ID and computes bounds using exact fractions. Pass the extracted V2 workbook when the publisher blocks automated download. [Lean](ExitMix.lean) checks the offset identity's implication and the arithmetic of the conservative bound. The [earlier data audit](GRISELDA.md) describes a conflicting count in a separate active-comparator study.

For evidence summaries, report how many stayed and why others left alongside each other. Neither reveals how the people who stayed judged the trade-off.
