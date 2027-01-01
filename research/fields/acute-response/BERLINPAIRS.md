# Can 105 correct pair tables tell us how many people had difficulty in several areas?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBERLINPAIRS.md). Please use public evidence only.

In 668 breast cancer records from Berlin, **212 people (31.7%)** scored below 75 in at least three of five areas of functioning. We constructed alternative binary tables giving **155 (23.2%)** and **274 (41.0%)** while preserving every one of the 105 two-scale tables computed from those same records.

This time we know the actual overlaps. The [earlier pancreatic cancer construction](RASJOINT.md) had only published single-scale counts to match. In [13 breast cancer records](REALPAIRS.md), extra measurements had resolved the ambiguity. Here they leave substantial room. These studies differ in instrument, timing, case mix and sample size. They cannot isolate the effect of sample size.

## What was measured?

[Data PROM Baseline, version 4](https://doi.org/10.17632/wrhr5862cb.4) covers assessments before initial treatment at the Charité breast centre in Berlin. The [data paper](https://doi.org/10.1016/j.dib.2022.108347) describes recruitment. Of 1,727 records, 778 had recruitment diagnosis code 1 (breast cancer). We included the 668 with all 15 QLQ-C30 scale values in range. The remaining 110 could differ systematically.

Our question concerns physical, role, emotional, cognitive and social functioning. We count a person once if at least three of these five scores fall strictly below the chosen cutoff. For global health we use the same cutoff. For the other nine scales, where high scores indicate more problems, we flag scores strictly above 100 minus the cutoff. The cutoffs are sensitivity probes. They do not establish clinical severity, change over time or treatment effect.

| Function score below | Observed count | Alternative counts preserving all 105 pairs and extra context |
|---|---:|---:|
| 100 | 392 | 321 and 475 |
| 75 | 212 | 155 and 274 |
| 50 | 62 | 42 and 86 |

The alternatives are constructed separately for each cutoff. We preserved the entire joint distribution of the ten other binary indicators. Within each distinct pattern of those ten we kept the count for each functioning indicator. Across all patterns we also fixed every functioning pair. These are stronger constraints than all 105 pairs alone. The displayed endpoints are feasible examples for the pairs-only question, not asserted outer limits. They preserve binary summaries, not the original continuous score distributions or clinical histories.

## Which extra information helps?

At the 75 cutoff we also restricted the question to the five functioning indicators. We computed the smallest and largest possible number meeting the three-of-five rule under successively richer information.

| Tables held fixed | Five domains alone | Also hold lower orders within each ten-indicator pattern |
|---|---:|---:|
| All pairs | 136–309 | 155–274 |
| All triples | 188–245 | 212–212 |
| All quadruples | 212–218 | 212–212 |

The middle row on the right fixes all functioning pairs within each pattern as well as the overall functioning triples. Ordinary three-way tables alone do not carry that much detail. If this particular burden question matters, a histogram of how many of the five domains were affected answers it directly with six counts.

[Aggregate checker](berlinpairs.py) verifies the workbook hash, fits integer cell counts with SciPy/HiGHS and checks the resulting tables against the actual marginal and joint frequencies using integer arithmetic. Optimality relies on the solver. The contrasting feasible counts can be checked independently of optimality. No individual records or synthetic rows are printed.
