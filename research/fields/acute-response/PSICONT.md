# Which scales show the bigger treatment gap? It depends on how much improvement counts

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPSICONT.md). Please use public evidence only.

At 50% improvement, clinician ratings show a **larger** psilocybin advantage than self-reports by 18.84 percentage points. At 75%, they show a **smaller** advantage by 16.19 points. All four scales favour psilocybin descriptively at both thresholds. The reversal concerns the relative size of that advantage.

This extends our [paired response audit](PSIPAIR.md) of the [six-week trial](https://doi.org/10.1056/NEJMoa2032994). We linked the [four public files](https://osf.io/vfw7g/) released with a [Bayesian reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10278160/). The same 28 psilocybin and 29 escitalopram participants had all four scores. Two other psilocybin participants lacked clinician scores.

## Where the reversal comes from

Each cell gives responder counts in the psilocybin and escitalopram groups, in that order. A response means a reduction of at least the stated fraction of that person's baseline score.

| Scale | 50% | 75% |
|---|---:|---:|
| QIDS-SR | 20 and 14 | 12 and 3 |
| BDI | 22 and 12 | 15 and 3 |
| HAM-D | 21 and 7 | 8 and 2 |
| MADRS | 19 and 6 | 8 and 2 |

At 50%, the escitalopram group accounts for most of the separation between instruments. At 75%, only two or three people in that arm qualify on any given scale. The larger separation is now in the psilocybin arm.

For each scale we subtract the escitalopram response rate from the psilocybin rate. We then subtract the mean of the two self-report differences from the mean of the two clinician differences. Across all cutoffs from zero to 100%, this contrast is positive over 61.13% of the interval, negative over 38.63% and zero over 0.24%. We used exact fractions between successive observed improvements. The earlier 40–60% sweep missed the reversal.

The uniformly weighted average contrast is +6.98 points. Each person contributes the length of the interval over which they qualify, so this average counts worsening as zero improvement. Retaining negative values instead gives +10.29 points for mean percentage improvement. Neither weighting has special clinical authority.

## Compare scores without choosing a response threshold

For each of 812 cross-arm pairs, we counted how often the psilocybin participant had the more favourable value, splitting ties equally. This permits comparison across different score units. The last column uses paired placement values to account for reusing the same people across pairs and instruments.

| Comparison | QIDS | BDI | HAM-D | MADRS | Clinician minus self-report, points (approximate 95% interval) |
|---|---:|---:|---:|---:|---:|
| Lower baseline symptoms | 64.4% | 50.8% | 43.9% | 47.2% | −12.1 (−25.4 to 1.3) |
| Lower final symptoms | 72.0% | 72.3% | 77.2% | 72.2% | +2.6 (−3.8 to 8.9) |
| Larger raw reduction | 58.6% | 72.9% | 76.2% | 73.9% | +9.3 (1.4 to 17.2) |
| Larger proportional reduction | 68.2% | 73.8% | 77.8% | 75.3% | +5.6 (−1.5 to 12.7) |

The QIDS imbalance predates treatment. The psilocybin group started 2.02 QIDS points lower on average and ended 3.53 lower. Subtracting baseline leaves a 1.51-point change advantage. Fitting a common baseline slope of 0.51 within arms gives a 2.50-point adjusted advantage in these 57 people. That calculation illustrates the role of baseline adjustment. The original primary analysis used a different sample.

[Reproduction code](psicont.py) verifies the source hashes, linkage and threshold integral. These comparisons are exploratory, with pointwise normal intervals and no multiplicity adjustment. The 812 pairs use 57 people. A cross-arm ranking cannot tell us which treatment would have worked better for one individual. The measures also differ in content and scoring, so the result cannot be attributed to the rater alone.
