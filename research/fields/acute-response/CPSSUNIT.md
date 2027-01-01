# What does 0.24 mean for children’s PTSD symptoms?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCPSSUNIT.md). Please use public evidence only.

**It is 0.24 Child PTSD Symptom Scale points.** Standardizing each trial first gives about **0.032 standard deviations**. Both point estimates put the intervention group slightly higher on a scale where higher scores mean worse symptoms. Neither estimate establishes benefit or harm.

The [2023 Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/) describes a slight reduction in its abstract. Its findings table interprets 0.24 as standard deviations and invokes a standardized magnitude benchmark. The [original screen](SMDUNITS.md) detected conflicting labels. The forest plot resolves the calculation.

## Independent checks on the units

[Analysis 6.11](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/pdf/CD014722.pdf#page=484) compares indicated prevention with control at 0–1 months. Its footnote assigns both trials to the same symptom scale. Subtracting control from intervention gives the printed rows.

| Study | Intervention mean (SD), n | Control mean (SD), n | Raw difference |
|---|---:|---:|---:|
| [Fine 2021](https://pubmed.ncbi.nlm.nih.gov/34392115/) | 6.12 (5.91), 23 | 6.70 (8.25), 26 | −0.58 |
| [Tol 2012](https://pubmed.ncbi.nlm.nih.gov/22654944/) | 11.77 (8.76), 199 | 11.39 (7.97), 200 | +0.38 |

An [earlier Cochrane review, Analysis 1.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8094402/pdf/CD012417.pdf#page=64), uses the same six Tol inputs. Its standardized estimate is +0.05 [−0.15, +0.24], reproduced by Hedges’ g. This checks the conversion on a shared trial. The two reviews have different study sets.

| Two-trial calculation | Estimate (95% CI) | Tol weight | Two-sided p |
|---|---:|---:|---:|
| Raw points, reproducing Figure 6.11 | +0.24 [−1.28, +1.76] | 85.5% | .756 |
| Hedges’ g, same arm inputs | +0.032 [−0.15, +0.22] | 89.1% | .737 |

The [checker](cpssunit.py) pins both PDFs, checks the printed inputs and computes inverse-variance estimates. The estimated between-study variance is zero in both calculations. A rule that treats 0.2 SD as a small effect would classify the abstract number differently from the reconstructed standardized result. That convention cannot establish clinical importance.

## Does the precision account for clustering?

Both primary reports describe cluster randomization. The review describes a design-effect adjustment and a fallback intracluster correlation of 0.05. The plot can be reproduced using the displayed SDs and nominal counts alone, with no extra variance inflation. This does not tell us whether an adjustment was embedded upstream in the inputs.

For illustration, use the review's 12 schools per condition for Tol and inflate only its raw variance by 1 + (399/24 − 1) × 0.05. Tol's weight falls to 76.8% and the pooled difference becomes +0.16 [−1.76, +2.08]. This assumes equal school sizes, leaves Fine unchanged and is not a cluster-corrected estimate. Trial-specific adjusted variances are needed. The unit discrepancy stands independently of this sensitivity check.
