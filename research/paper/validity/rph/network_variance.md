# The unit of analysis changed on the way into the review

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fnetwork_variance.md). Please use public evidence only.

A [2025 network meta-analysis](https://doi.org/10.1186/s12891-025-08700-1) lists both comparative fracture cohorts from our [citation audit](screw_counts.md). The review's 20 studies sum to 1,116 patients. Only one study supplies the percutaneous versus traditional comparison for screw accuracy in [Figure 5F](https://link.springer.com/article/10.1186/s12891-025-08700-1/figures/5). Its point and limits closely match treating 736 screw placements as independent. Allowing placements within a person to be correlated moves the reconstructed network interval across the null. A separate result on complications survives removing both cohorts.

## What can be traced to a number?

The figure uses numeric study labels that do not simply index Table 1. The links below are numerical matches conditional on study sizes and treatment orientation. Original extraction sheets would settle attribution. [Code](network_variance.py) pins the publisher's 2008 × 1114 PNG by digest, reads coloured horizontal runs and uses tick spacing of 59.1 and 138.5 pixels per log odds unit in E and F. Set the origin at x = 1030 and 1992 respectively. All three coordinates of each blue bar agree with the proposed input within one pixel.

| Figure row | Source-compatible input | Left, centre, right pixels |
|---|---|---|
| E19 | [Perioperative events](https://pmc.ncbi.nlm.nih.gov/articles/PMC9694850/) 6/21 open vs 2/26 percutaneous | 1020, 1122.5, 1224 |
| E20 | [Surgical complications](https://pmc.ncbi.nlm.nih.gov/articles/PMC9192405/) 3/27 open vs 0/48 percutaneous | 1007, 1185, 1362 |
| F20 | [Malpositions](https://pmc.ncbi.nlm.nih.gov/articles/PMC9192405/#Tab1) 37/486 percutaneous vs 41/250 open | 1806, 1872, 1937 |

For E, searching all integer numerators at those denominators gives a unique pair in each case using Wald intervals and adding 0.5 to every cell if any is zero. The second source reports two infection patients and one bleeding patient in open surgery. Distinctness is unresolved. It separately reports screw-related revisions in both arms. Do not treat that row as a confirmed all-cause patient count.

A fixed inverse-variance calculation on the nine percutaneous comparison bars gives complication odds ratio 2.61 (95% interval 1.41–4.85), open relative to percutaneous. Its pooled pixels agree with the red row to one pixel. Omitting both candidate rows gives 2.19 (1.11–4.31). This sensitivity check preserves the direction and excludes one. The studies are a mixture of designs.

## Screw accuracy

The [original investigators](https://pmc.ncbi.nlm.nih.gov/articles/PMC9192405/) describe rank tests for counts. Their P = .095 is compatible with many patient histograms. The review's screw-weighted effect targets a different quantity. We retain that effect throughout the variance comparison. The odds ratio for malposition, percutaneous relative to open, equals the odds ratio for correct placement with the arms reversed. Both are 0.420.

The direct blue interval uses log variance 1/37 + 1/449 + 1/41 + 1/209 = 0.05843. To reproduce the red network rows, fit a common between-study variance with restricted maximum likelihood to the three independent contrasts in the star network. Each has its own mean. Use log-scale standard errors from the blue limits. This gives τ² ≈ 0.12147. All nine red coordinates agree within two pixels. The percutaneous arm has only one study, hence zero residual degrees of freedom. Its variance drops out of the restricted likelihood. Replacing it leaves the common variance estimate unchanged under this model. This is a reconstruction of the figure, without the authors' analysis files.

| Same screw-weighted effect | Upper 95% odds limit |
|---|---:|
| Red network bar, digitised | 0.965 |
| Clustered network refit, no continuity correction in original rank test | 1.072–1.508 |
| Clustered network refit, with continuity correction | 1.068–1.500 |

The Results text highlights 3D printing for accuracy. The comparison examined here is the percutaneous row. This audit does not overturn the 3D printing result or establish any change in practice.

## Why the missing rows still allow a bound

Assume independent patients and allow arbitrary within-patient correlation. In each arm let n count patients, mᵢ screws per patient, yᵢ misplacements, K total misplacements, N total screws and p = K/N. Use the patient sandwich variance for the log odds with arm-wise finite-sample factor n/(n−1). The contribution is

    n/(n−1) × Σ(yᵢ − mᵢp)² / [K(1−p)]².

The construct strata fix Σmᵢ² at 5100 and 2492 and Σmᵢyᵢ at 394 in both arms. Only Σyᵢ² is missing. The [Lean certificate](NetworkVariance.lean) proves floors of 71 and 113 under the stated positive-count constraints. The resulting variance contributions are at least 0.0354 and 0.0448. For any retained extra variance of at least 0.1179, the normal interval half-width exceeds 0.868, larger than the absolute log estimate. The premise holds for the reconstructed fit and for subtracting the independent variance from the red variance even after shrinking its half-width by one pixel. Lean checks integer inequalities. Data extraction, log arithmetic, model choice and numerical optimisation are outside that proof.

Restricting to the 1,979 [histogram pairs](screw_counts.md) matching the original rank result gives a tighter direct variance range of 0.10685–0.30372. Without between-study variation, only 918 of those direct clustered intervals cross one. This count is not a probability. The uniform crossing depends on the network variance model. [Tests](test_network_variance.py) check the residual expansion, inverse counts, plot channels, rank restrictions and single-study invariance. Other interval conventions, patient weighting, bias and selection require separate analysis.
