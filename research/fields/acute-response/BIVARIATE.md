# Can percentages alone reproduce the breast cancer review’s headline results?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBIVARIATE.md). Please use public evidence only.

Yes. Take the 17 pairs of percentages in Figure 2 of [Wang et al. (2024)](https://doi.org/10.3389/fonc.2024.1374674). Give each row 100 cases and 100 controls, irrespective of the study size. A bivariate model then reproduces **all five abstract estimates and all ten confidence limits** at published precision. The review reports 1,377 cases and 716 controls. Our reconstruction gives the model 1,700 of each.

| Measure | Reconstructed estimate and 95% interval | Abstract |
|---|---|---|
| Sensitivity | 0.92634 (0.83420–0.96917) | 0.93 (0.83–0.97) |
| Specificity | 0.85475 (0.74103–0.92367) | 0.85 (0.74–0.92) |
| Positive likelihood ratio | 6.37751 (3.41457–11.91149) | 6.4 (3.4–11.9) |
| Negative likelihood ratio | 0.08618 (0.03638–0.20414) | 0.09 (0.04–0.20) |
| Diagnostic odds ratio | 74.005 (22.166–247.077) | 74 (22–247) |

These numbers share two fitted means and their covariance. They are dependent checks. The [previous audit](HUNDRED.md) also matched all 34 individual intervals. Together these matches make a plotting-only explanation difficult to sustain. They cannot uniquely identify the authors’ inputs. Changing one Swellam 2019 denominator to 101 and its numerator to 97 on either side still yields the same rounded odds ratio and limits.

## What information did the percentages discard?

Nine correct classifications in ten controls and ninety in a hundred give the same specificity. They carry different information about precision. To isolate this effect, hold the plotted percentages fixed in 13 rows. Omit Papadaki (relapse), Huang (discovery and validation) and both Eichelser rows (shared controls) to avoid imposing a denominator allocation on those comparisons.

| Same 13 rows | Sensitivity | Specificity | Diagnostic odds ratio |
|---|---:|---:|---:|
| 100 per group | 0.9593 | 0.8950 | 200.67 |
| Weight each rate by its Table 1 group size | 0.9443 | 0.8647 | 108.47 |
| Round the implied successes to whole counts | 0.9435 | 0.8650 | 107.04 |

The middle row uses fractional successes in a weighted log likelihood. It changes the denominator alone. The last row checks rounding. Neither recovers observed counts. Some percentages cannot arise from the listed group sizes. The approximately 46% decrease measures model sensitivity within this subset. It does not establish bias of that magnitude in the full review.

The clinical target matters independently. Dropping only the [relapse comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC8069787/#t003) from the 17-row reconstruction **raises** the odds ratio from 74.01 to 92.83. A study can weaken the headline result and still answer the wrong question.

## Why does Figure 3 say 49.67?

A weighted average of study log odds ratios exponentiates to 49.67 using the printed weights. The bivariate fit exponentiates the sum of two fitted mean logits. These procedures need not agree. The earlier independent attempt to reconstruct the Figure 3 weights still falls short. The summary ROC remains unchecked.

[Calculation](bivariate.py) uses the [Figure 2 transcription and source checks](hundred.py) in printed order. It treats rows as independent for reconstruction, with conditionally independent binomial observations and correlated normal random effects on both logits. Adaptive Gaussian quadrature at 7, 15 and 25 nodes per axis agrees within 0.1%. Intervals use inverse observed information, Wald limits on logits and log ratios, and delta-method gradients. Tested with NumPy 2.6.0 and SciPy 1.18.1.

The decisive records would be the study-level two-by-two tables actually supplied to each analysis, linked to the original threshold, disease definition and cohort. Until then the published precision is in question and the true diagnostic performance remains unresolved.
