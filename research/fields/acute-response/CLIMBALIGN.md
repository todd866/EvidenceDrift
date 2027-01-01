# How much disagreement came from the direction of the scales?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCLIMBALIGN.md). Please use public evidence only.

In Figure 3 of [Gassner et al.](https://doi.org/10.1002/pmrj.12891), the mental health estimate moves from **−0.108 to −0.459** when improvement consistently points left. This comparison keeps the same 27 outcomes and the original reconstructed weights. No outcome was dropped. The conventional row-level I² falls from 75% to zero. That last result describes the plot calculation. Repeated outcomes violate the independence assumption behind its interpretation.

## Direction ledger

Rows count from one within each study in the [forest plot](https://repositorium.meduniwien.ac.at/obvumwoa/download/pdf/8142465#page=11). We reverse higher-is-better outcomes and leave symptom reductions negative. The last column is an equal-weight mean within each study.

| Source | Reversed rows | Reason | Mean g |
|---|---|---|---:|
| [Engbert and Weber](https://pubmed.ncbi.nlm.nih.gov/21192296/) | 1–3 | SF-36 mental health, emotional role and vitality scores increase with better health | +0.195 |
| [Karg et al.](https://doi.org/10.1186/s12888-020-02518-y) | 1, 3, 5 | Coping, body image and self-esteem increase with improvement per the change table footnote | −0.404 |
| [Luttenberger et al.](https://doi.org/10.1186/s12888-015-0585-8) | 1, 3, 7, 8 | FERUS resources plus concentration interpreted as performance | −0.522 |
| [Stelzer et al.](https://doi.org/10.1016/j.heliyon.2018.e00580) | 1, 4, 9, 10 | FERUS coping, hope, self-efficacy and self-verbalization | −0.597 |

The d2-R test includes both performance and error measures. Leaving concentration as printed instead gives −0.450 with the original weights. Engbert studied back pain and the other three studied depression. A common direction does not make their endpoints interchangeable.

## What the statistical choices do

The [row replay](CLIMBROWS.md) gives Q = 103.47 on 26 nominal degrees of freedom. With aligned signs, Q = 23.01 (25.41 with the alternative concentration sign). Refitting the original independent-row model gives −0.456 with a nominal 95% interval from −0.554 to −0.357. Repeated measurement makes that apparent precision suspect.

We then give each trial one summary. For k standardized effects with sampling variances v, the variance of their mean under common within-trial sampling correlation ρ is [(1−ρ) Σv + ρ (Σ√v)²] / k². This is a sensitivity model. We have no measured covariance matrix. Equal outcome weights within studies are an explicit choice, and change the target.

| Assumed ρ after alignment | Pooled g | Modified Knapp–Hartung 95% interval |
|---:|---:|---:|
| 0 | −0.403 | −0.878 to +0.072 |
| 0.25 | −0.392 | −0.868 to +0.085 |
| 0.50 | −0.390 | −0.852 to +0.071 |
| 0.75 | −0.391 | −0.831 to +0.049 |
| 1 | −0.392 | −0.805 to +0.020 |

At ρ = 0.50 the ordinary normal interval for those same four summaries is −0.650 to −0.131. The [small-sample adjustment](https://pmc.ncbi.nlm.nih.gov/articles/PMC4647507/) matters. We use DerSimonian–Laird weights, a residual variance multiplier floored at one and a t critical value with three degrees of freedom. Re-estimating heterogeneity at each correlation means widths need not increase monotonically.

The apparent disagreement between rows is sensitive to scoring conventions. The clinical benefit of a generic mental health intervention remains uncertain. A synthesis should specify which outcomes matter to patients before assigning weights. The [calculation](climbalign.py) pins the [aggregate inputs](climbrows.py) and checks both concentration conventions.
