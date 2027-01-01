# Which samples produced the gastric cancer ROC curve?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPLASMAAXIS.md). Please use public evidence only.

[Yuan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8806414/#f0001) describe a blood test. Their reported area under the ROC curve (AUC) of **0.9032 cannot come from a single ordinary empirical ROC with 48 cases and 33 controls**, rounded to four decimal places. The plotted steps also disagree with those sample sizes. A [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12536590/#t0010) repeats the number as evidence for a potential non-invasive diagnostic marker.

This is a separate issue from the [matching colony photographs](PROSMATCH.md). The important distinction is what was measured in blood and what was measured in tissue. The original study describes 120 paired tumour and adjacent tissue specimens, plus plasma from 48 gastric cancer patients and 33 healthy controls. Figure 1c labels the plasma groups 48 and 33. The caption and Results assign the ROC in 1d to plasma.

## A check using only the printed number

Give a case one point for outranking a control and half a point for a tie. Across 48 × 33 comparisons, twice the score must be an integer. To round to 0.9032, that integer must lie between 0.90315 × 3168 and 0.90325 × 3168, or **2861.1792 and 2861.496**. Neither endpoint convention helps. The neighbouring grid values are 0.9030934 and 0.9034091.

[Lean 4.37.1](PlasmaAxis.lean) checks the integer exclusion and gives a compatible example for 120 × 120. In that example 108 cases beat every control, one beats 46 and eleven beat none. It also shows why the review table's three-decimal 0.903 alone would pass. The review prose retains 0.9032.

## An independent check on the drawing

The [checker](plasmaaxis.py) reads the original raster embedded on [PDF page 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8806414/pdf/#page=4). Axis ticks span 900 pixels horizontally and 600 vertically. An empirical ROC with 33 controls moves horizontally in multiples of 27.27 pixels. With 48 cases it rises in multiples of 12.5 pixels. Ties may generate diagonal lines. We inspect flat levels and upright segments, not points inside diagonals.

| Positions within two pixels of a possible grid line | Reported plasma sizes | Tissue-sized grid |
|---|---:|---:|
| 16 sampled horizontal levels | 3/16 at 48 cases | 16/16 at 120 cases |
| 13 automatically located vertical strokes | 1/13 at 33 controls | 13/13 at 120 controls |

At a red-minus-green threshold of 100, the median vertical-stroke displacement was 10.05 pixels for 33 controls and 0.50 for 120. The detector takes runs of columns with at least ten red pixels, drops runs narrower than four columns and splits double-width runs. At thresholds 75 and 125 the same 1/13 versus 13/13 comparison holds. Horizontal levels use fixed visually selected columns. Across the three thresholds 2–4 of 16 fit the 48-case grid and all fit 120.

We tried every denominator from 1 to 180. At two pixels, 120 and 130 both fit all automatic horizontal-axis positions at threshold 100. At threshold 125, 120 and 180 fit. Multiple case counts also fit. A rough area from the red line is about 0.902, close to the printed magnitude. The question is which samples and analysis it represents.

**This does not identify the tissue samples as the source.** The choices of stroke detector, tolerance and alternative grids are exploratory. Smoothing, weighting, averaging curves, different counts or a different estimator could change the arithmetic or the geometry. A small transcription error might explain the last digit alone. The source does not give enough detail to resolve both checks.

## What the review carries forward

The review's Table 2 places plasma, the AUC and associations with tumour size, nodes and stage in one row. The original [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8806414/#t0001) gives those associations for 120 cases split 60/60 by tissue expression. They cannot be treated as demonstrated in the 48 plasma cases. The review cites the study directly. We found no independent validation in that row or evidence here of a changed clinical recommendation.

A tissue comparison addresses separation of tumour from adjacent tissue in people already diagnosed. A plasma comparison addresses separation of patients from healthy controls. Neither alone measures performance in symptomatic patients being considered for endoscopy. The decisive public clarification would be the specimen type, number of independent participants in each class, estimator and aggregate true- and false-positive counts at each threshold. No individual records are needed for this check.
