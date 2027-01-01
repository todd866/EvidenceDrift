# Which of the 66 baseline summaries can contain the released scores?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMRGRID.md). Please use public evidence only.

All 66 mean and standard deviation pairs in [Table S13, page 23](https://pmc-oa-opendata.s3.amazonaws.com/PMC9900470.1/maoy072133.ww2.pdf#page=23) are individually attainable. **Five fail when the corresponding baseline scores from the later [MRLN trial workbook](https://doi.org/10.17632/vvnswtgdz8.1) have to be included unchanged.** This assumes the same baseline, arms and scoring rules across releases.

| Domain | Arm | S13 mean (SD) | Minimum values that must be allowed to differ at the table denominator |
|---|---|---:|---:|
| Global health | Sparing | 74.0 (19.1) | At least 39 |
| Global health | Standard | 76.5 (19.0) | At least 46 |
| Cognitive functioning | Sparing | 91.9 (15.6) | 2 |
| Constipation | Standard | 5.2 (12.5) | 1 |
| Diarrhoea | Sparing | 4.8 (13.7) | 1 |

The [global health bounds](MRBASE.md) hold even with scores allowed anywhere from 0 to 100. The three additional discrepancies can each be resolved by very few changes. These counts concern individual fields, not distinct people. They do not identify which source needs correction.

Of 30 QLQ-C30 comparisons, 25 pass. All 36 QLQ-H&N35 comparisons pass, including swallowing. This cross-sectional test cannot resolve the [one-way swallowing trajectories](MRPATH.md). A pass means at least one compatible completion exists for that domain alone.

## Why the extra three fail

The [EORTC scoring manual](https://www.eortc.be/qol/ScoringInstructions/QLQ-C30%20Summary.pdf#page=8) specifies four response levels for the two single-item bowel symptoms. In units of 100/3, each score is 0, 1, 2 or 3. Cognitive functioning has two items and uses units of 100/6. Answering only one cognitive item still gives a value on that grid.

After accounting for rounding and subtracting the known scores, consider the sum S and sum of squares Q required of the remaining people.

* **Constipation** requires S = 19 and Q = 17. Squaring a nonnegative integer cannot make it smaller.
* **Diarrhoea** requires S = 3 and Q = 7. The partitions of three have squared sums 9, 5 or 3.
* **Cognition** requires (S, Q) = (534, 3216) or (535, 3227). Both exceed Q ≤ 6S because each score is at most six units.

[Lean](MrGrid.lean) verifies these impossibilities given the residual pairs. The [trial checker](mrgrid.py) extracts the pairs from the pinned workbook and appendix. It verifies table row labels and workbook columns and runs the [reusable integer search](scoregrid.py). No individual scores are published.

## Scope and checks

We use the complete-item scoring grids for all 33 domains. Every released baseline value lies on its assigned grid. Missing items could permit additional intermediate scores for other multi-item scales. Alternative scoring, imputation, changed baseline definitions or cohort membership could affect this comparison. The original [trial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9900470/) and the [follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC13036590/) require reconciliation before interpreting these as errors in the original analysis.

The search includes both rounding boundaries at ±0.05. It enumerates admissible integer totals, then fills the unobserved scores by their multiplicities. The minimum squared sum comes from distributing the total as evenly as possible and the maximum from filling to capacity first. All 61 passes have sample-SD witnesses. The five failures persist with either sample or population SD and at every smaller denominator down to the released subset size. Exhaustive enumeration checks 13,450 small integer cases.

Inputs are Ma and Mao's BMJ.xlsx version 1 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) and the original maoy072133.ww2.pdf, in that order. The checker uses Poppler pdftotext for the table. Only derived aggregate results and code are released.
