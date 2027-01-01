# Did the same people respond on four depression scales?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPSIPAIR.md). Please use public evidence only.

In the [psilocybin versus escitalopram trial](https://doi.org/10.1056/NEJMoa2032994), the estimated advantage for psilocybin more than doubled across two questionnaires when we held participants, visit and percentage threshold fixed. Most of that difference came from the **escitalopram arm**.

We linked the four public files released with a [Bayesian reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10278160/) by the supplied participant ID. Each file had unique IDs and every shared treatment assignment agreed. The [OSF archive](https://osf.io/vfw7g/) has 59 baseline and final pairs on QIDS and BDI and 57 on HAM-D and MADRS. The same two psilocybin participants lack both clinician scores. We used the common 57 throughout the comparison. The [checker](psipair.py) verifies file hashes and reports aggregates only.

## Six-week response defined as at least a 50% reduction

| Instrument | Psilocybin | Escitalopram | Difference in percentage points |
|---|---:|---:|---:|
| QIDS-SR-16 | 20/28 | 14/29 | +23.2 |
| BDI-1A | 22/28 | 12/29 | +37.2 |
| HAM-D-17 | 21/28 | 7/29 | +50.9 |
| MADRS | 19/28 | 6/29 | +47.2 |

All four scales agreed for 44 of 57 participants. Nineteen in the psilocybin arm and five in the escitalopram arm met all four thresholds. Six and fourteen respectively met none. **Three of 28 and ten of 29 received mixed classifications.**

Switching from QIDS to HAM-D added one responder and lost none in the psilocybin arm. In the escitalopram arm it added one and lost eight. That accounts for the entire 27.7-point shift. Switching from QIDS to MADRS lost one and eight respectively and added nobody.

The mean of the two clinician-rated treatment differences exceeded the mean of the two self-reported differences by 18.8 points. Across integer thresholds from 40% to 60% inclusive, the excess ranged from 9.9 to 20.6 points. This exploratory comparison also changes the questions, scoring rules and scale ranges. It cannot isolate who rated the symptoms.

## One inequality matters

The original Methods include exactly 50% improvement. Table 2's footnote says more than 50%. Using all 59 QIDS records, the inclusive rule reproduces the published 21/30 and 14/29. The strict rule yields 21/30 and 13/29. In the common sample, applying the strict rule across all four scales reduces the HAM-D versus QIDS gap from 27.7 to 17.0 points.

For each of six scale pairs we permuted treatment labels on the within-person difference in binary classifications, keeping group sizes fixed. Under exchangeability of those differences the smallest two-sided p was .0183 (HAM-D versus QIDS), or .110 after Bonferroni adjustment across six pairs. The strict rule gives .197 for the same pair before adjustment. These are exploratory checks conditional on complete observations. Differential missingness and selection of thresholds limit inference.

The trial's primary endpoint was continuous QIDS change, with a reported p of .17. These classifications do not replace that endpoint. They show how much the description of benefit can move for the same people. A [previous analysis](https://doi.org/10.1177/02698811231167848) examined QIDS scoring in this trial. Our [review audit](PSIDESIGN.md) explains why comparing different trials using different scales cannot answer this paired question.
