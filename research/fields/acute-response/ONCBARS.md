# How many observations fit all four ovarian cancer plots?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FONCBARS.md). Please use public evidence only.

[Strange Models on 27 December 2026](https://strangemodels.com/five-cancer-papers/) drew attention to three different counts in [Matsuura et al., Oncogene](https://doi.org/10.1038/onc.2016.336). We checked all four Figure 5e comparisons from the means and error bars alone. **Nine responsive and seven resistant observations fit the reported statistics closely. Neither larger published split fits all four under the sensitivity checks below.**

## What the sources say

* The [Methods, p. 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC5447866.1/PMC5447866.1.pdf#page=8) describe specimens from 20 women and unpaired two-sided Student tests.
* The [Figure 5d legend, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC5447866.1/PMC5447866.1.pdf#page=6) gives 11 responsive and 9 resistant. Figure 5e describes quantification of 5d. Nine circles and seven squares are visible per plot. Points could overlap.
* [Supplementary Figure S5B, p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC5447866.1/onc2016336x2.pdf#page=5) reports 10 and 9.

## A check independent of dot heights

We read the horizontal mean lines and half the separation of the two error-bar caps in the original embedded 3340 × 4558 image. Distance in pixels suffices because the common vertical scale cancels in the t statistic. We used the figure-specific SD convention and a pooled variance. Below are two-sided p-values using the same plotted summaries throughout.

| Protein | Printed | 9 + 7 | 10 + 9 | 11 + 9 |
|---|---:|---:|---:|---:|
| UBR5 | 0.0190 | 0.01845 | 0.01029 | 0.00814 |
| Dyrk2 | 0.0007 | 0.00071 | 0.00023 | 0.00014 |
| Cdh1 | 0.0138 | 0.01384 | 0.00686 | 0.00554 |
| MOAP-1 | 0.1731 | 0.17311 | 0.13483 | 0.12528 |

The [checker](oncbars.py) tries every common split from 9–11 responsive and 7–9 resistant. If each line centre can move one pixel, the mean difference can move two and each SD can move one. We vary these independently, allowing more freedom than an exactly symmetric plot. We also allow half a final printed decimal unit in each p-value.

Only 9 + 7 survives all four checks at one pixel. At two pixels 9 + 8 and 10 + 7 also survive. At three pixels still more splits fit, but neither 10 + 9 nor 11 + 9 survives at any of three darkness thresholds (100, 140, 180 out of 255). At threshold 140, UBR5 alone needs at least 4.03 pixels of tolerance for 10 + 9 and 5.35 for 11 + 9, rounded to two decimals. The Methods give a general SEM convention. Interpreting the caps as SEM fits no tested split across all four plots even at three pixels.

This tests whether overlapping marks alone explain the figure under the stated model. It cannot recover the values of any additional observations. In particular, the 11 + 9 column is **not** a reanalysis of 20 specimens. Adding real observations would generally change the means and SDs. We cannot establish a full-cohort p-value, intentional selection, or who made an analysis decision.

## What travelled

A [2017 commentary](https://doi.org/10.21037/tcr.2017.02.01) repeated the UBR5 and DYRK2 association and distinguished the weaker MOAP-1 result. It provides no independent patient series for this comparison. On 2 January 2027 the Europe PMC record linked that commentary and we found no linked correction there or in the Crossref metadata checked. A specimen-to-analysis count reconciliation by protein, with exclusions and the exact test inputs, would resolve more than further pixel measurements.
