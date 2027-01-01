# How a non-significant depression contrast became the largest effect in a review

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPHQ_SOURCE.md). Please use public evidence only.

The three-month comparison in [trial Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5515371/#T2) has p = .165. [Review Figure 2](https://doi.org/10.1017/S0033291713001785) gives the same row a standardized difference of −1.96 (95% CI −2.44 to −1.49). Removing it reduces the pooled magnitude by 11.7%. The pooled interval still excludes zero.

## Where the numbers change meaning

Table 2 labels its columns M and SD. Its footnote says the estimates come from a repeated-measures mixed model adjusted for anxiety. The PHQ-9 means are 8.23 and 10.08, with .94 and .93 in the SD columns. Group headings give 50 and 51. Figure 2 uses all six numbers. They also appear in the [Metapsy 24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2) Dwight-Johnson 2011 PHQ-9 row. These are separate observations of reuse. The review predates this database release.

* Treat .94 and .93 as individual SDs and the difference has a standard error of .186. That produces Hedges’ g = −1.964 and an approximate two-sided p of 1.47 × 10⁻¹⁶.
* Treat them as standard errors of independent estimates and the difference has a standard error of 1.322. The resulting p is .16492. Across all eight contrasts on both scales this calculation comes within .03 of every reported p. The individual-SD calculation does so for none.

Both diagnostics use 99 degrees of freedom for comparability. Model covariance, missing observations and fitted degrees of freedom could change them. The pattern strongly suggests uncertainty around fitted means. The table alone cannot establish exactly what the software printed or recover patient SDs. In particular, multiplying by the square root of randomized N would assume more than we know. The trial also reports a six-month PHQ-9 difference with p = .003. This audit concerns the three-month input.

## How much does it matter?

[Reconstruction](phq_source.py) uses the plotted means, dispersions and counts for all 16 rows (2,076 vs 2,086), Hedges’ correction, variance 1/n₁ + 1/n₂ + g²/[2(N−3.94)] and DerSimonian–Laird random effects. The variance convention was selected by matching the published heterogeneity. The script checks the source XML hash and matches the disputed row to the forest plot transcription.

| Input | Pooled g | 95% interval | Q | τ² |
|---|---:|---:|---:|---:|
| Figure 2 | −.7154 | −.9370 to −.4938 | 146.58 | .1631 |
| Omit that row and re-estimate weights | −.6315 | −.8357 to −.4273 | 111.59 | .1240 |

The original rounds to the published −.72 [−.94, −.49]. Omission measures sensitivity. It supplies no corrected effect for this trial. The [integer screen](PHQ_HALF.md) picked up a useful warning because 8.23 cannot be a rounded mean of 50 integer scores. Adjusted means can readily do that. The consequential step was treating the accompanying dispersions as interchangeable with raw participant variation. This selected example cannot estimate an error rate.
