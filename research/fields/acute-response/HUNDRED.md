# What happens when 10 controls get the precision of 100?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHUNDRED.md). Please use public evidence only.

A [2024 breast cancer diagnostic meta-analysis](https://doi.org/10.3389/fonc.2024.1374674) reports 1,377 cases and 716 controls across 16 studies. **All 34 study-level confidence intervals in Figure 2 can be reproduced using 100 as the denominator.** The same reconstruction matches 16 of 17 diagnostic odds ratios and their intervals in Figure 3. One of those rows measures relapse among patients already diagnosed with cancer.

## Reconstruct the two figures independently

[Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10999615.1/fonc-14-1374674-g002.jpg) contains 17 rows because Eichelser appears twice. For each displayed sensitivity and specificity, take the integer percentage as the numerator and 100 as the denominator. Compute two-sided 95% Clopper–Pearson intervals. All 68 endpoints match to the displayed two decimals.

| Study and measure | Table 1 implied count | Exact interval using that count | Figure 2 | Exact interval using 100 |
|---|---:|---:|---:|---:|
| Zhao sensitivity |20/20|0.83–1.00|0.96–1.00|0.96–1.00|
| Zhao specificity |9/10|0.55–1.00|0.82–0.95|0.82–0.95|
| Mar-Aguilar specificity |10/10|0.69–1.00|0.96–1.00|0.96–1.00|
| Shaheen sensitivity |37/37|0.91–1.00|0.96–1.00|0.96–1.00|

For [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10999615.1/fonc-14-1374674-g003.jpg), form the four cells from those same percentages and their complements. Add 0.5 to all four cells if any is zero. Use a log odds ratio and the sum of reciprocal cell counts for its variance.

* Zhao gives **1,732.43** using 100 cases and 100 controls, matching the plot. Using the listed 20 cases and 10 controls with the same correction gives **259.67**. The zero cell makes both estimates unstable.
* Swellam 2019 is the sole exception. The percentage reconstruction gives 576 against 582 printed. One compatible alternative is 96/100 and 97/101. It reproduces both intervals and the odds ratio. It is not unique.
* These simultaneous matches support a denominator problem. Rounded intervals alone cannot identify the analysis inputs. The original extraction sheet and software commands would settle how the numbers entered the analysis.

## A different clinical question entered the pool

The Papadaki row lists 140 cases and 20 controls. Its 56.5% sensitivity and 69.1% specificity match [Papadaki et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8069787/#t003), where the outcome is **subsequent relapse**. Table 1 divides the 140 early breast cancer patients into 46 with relapse and 94 without. That comparison cannot estimate detection of cancer in previously undiagnosed people. The percentage reconstruction gives the plotted 2.95 (1.65–5.27).

## What changes downstream?

Weighting the printed log odds ratios by Figure 3's printed percentages reproduces **49.67**. Dropping the relapse row and renormalising those weights gives **61.59**. This is a sensitivity calculation with fixed relative weights, not a corrected meta-analysis. Removing the mismatched outcome increases the estimate.

A fresh DerSimonian–Laird fit of the reconstructed cells yields 48.08 and I² 92.23%, short of the plot's 49.67 and 92.9%. The abstract separately reports 74 (22–247). A [subsequent bivariate fit](BIVARIATE.md) reproduces all five abstract estimates and their intervals under the common-denominator reconstruction. We have not reproduced the summary ROC. A valid refit requires verified endpoints, thresholds, original cell counts and the dependence between groups sharing controls. No inference about intention follows from these checks.

[Replay](hundred.py) uses the version-one [review XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10999615.1/PMC10999615.1.xml), [primary XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC8069787.1/PMC8069787.1.xml) and Figures 2 and 3 above. The figure values are manual transcriptions. All four files are hash checked. See also [overlap in earlier miR-155 reviews](MIR155.md).
