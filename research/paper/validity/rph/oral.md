# Can four trials tell us why one differs?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Foral.md). Please use public evidence only.

The [2025 oral versus vaginal progesterone review](https://doi.org/10.3390/jcm14093238) reports that grouping by oral dose explained the variation in clinical pregnancy results. All four forest plots reproduce. The explanation depends on what else we assume about a single study.

## The dose split

Only [Zarei](https://pubmed.ncbi.nlm.nih.gov/27761732/) used 20 mg daily in the oral-only arm. The trial also tested two drug combinations, neither of which held the other treatments fixed while varying oral dose. All three other trials in Figure 4 used 30 or 40 mg. Here is what remains after setting aside each trial in turn.

| Trial removed | Remaining clinical pregnancy OR (95% CI) | Remaining I² |
|---|---:|---:|
| None | 0.94 (0.62–1.42) | 49.2% |
| Macedo | 0.94 (0.60–1.50) | 66.1% |
| Ozer | 0.84 (0.51–1.36) | 60.9% |
| Zarei | 1.24 (0.77–2.00) | 0% |
| Rashidi | 0.78 (0.48–1.28) | 51.2% |

The split isolates the unusual trial. [Lean](SingletonDose.lean) proves that shifting an additive low-dose coefficient by any integer amount and offsetting that trial's residual preserves every predicted contrast on a common integer scale. This holds even if all other trial residuals stay fixed. A model that restricts these residuals can estimate a dose association. The data alone cannot distinguish the two explanations. A randomised dose comparison under the same protocol would address this gap. Zero estimated I² with three trials does not establish homogeneity.

## Reconstructing all four figures

[Plan](oral_plan.md) and [checker](oral.py). For each study we enumerated positive integer cells at Table 1 denominators and also allowed 52 oral participants for Pabuccu. Keep every table reproducing the point and both limits to two decimals under an uncorrected log odds Wald interval. Substituting 1.96 for the normal quantile changes no candidate set. Common inverse-variance pooling over every compatible combination recovers all printed centres, limits and weights. Source values were transcribed from the publisher PNGs below. A low-resolution reading of Ozer in Figure 3 gave 1.36 and failed reconstruction. The full-resolution figure reads 1.35.

| Outcome | Compatible combinations | OR (95% CI) | Effect p | Heterogeneity p |
|---|---:|---:|---:|---:|
| [Ongoing pregnancy](https://mdpi-res.com/jcm/jcm-14-03238/article_deploy/html/images/jcm-14-03238-g002.png) | 4 | 0.90 (0.59–1.35) | .607 | .349 |
| [Miscarriage](https://mdpi-res.com/jcm/jcm-14-03238/article_deploy/html/images/jcm-14-03238-g003.png) | 8 | 1.41 (0.63–3.13) | .405 | .990 |
| [Clinical pregnancy](https://mdpi-res.com/jcm/jcm-14-03238/article_deploy/html/images/jcm-14-03238-g004.png) | 8 | 0.94 (0.62–1.42) | .770 | .116 |
| [Live birth](https://mdpi-res.com/jcm/jcm-14-03238/article_deploy/html/images/jcm-14-03238-g005.png) | 2 | 1.08 (0.67–1.75) | .757 | .996 |

The text's .11 and .99 for clinical pregnancy and live birth resemble truncated heterogeneity p-values. The plots label them with I². Neither matches the two-sided test of the pooled effect. Neither interpretation produces a significant treatment result.

## What the margins hide

* [Ozer](https://pubmed.ncbi.nlm.nih.gov/33271319/) illustrates why a numerical match cannot uniquely recover events. With 67 per arm, 21 versus 19 ongoing pregnancies and 48 versus 46 give identical odds ratios and variances. The abstract's percentages select 48 and 46. Requiring clinical pregnancy to include ongoing pregnancy then selects 52 and 49, consistent with four and three early losses.
* [An earlier review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10293378/) gives Zarei clinical counts of 9 and 20, ongoing counts of 9 and 18 and early losses of 5 and 4. It flags denominator problems and unclear clinical confirmation. If every early loss was a clinical pregnancy ending before 12 weeks, and each woman contributes one mutually exclusive outcome, these require at least 14 and 22 clinical pregnancies. The deficits are five and two. A broader loss definition including preclinical losses could reconcile the counts. We cannot infer which patients overlap. Under the earlier review's event counts, Figure 3 is consistent with losses per 100 women in each arm. Removing this row changes the pooled miscarriage OR to 1.49 (0.55–4.03).
* [Rashidi](pilot.md) reports loss percentages among pregnancies. Figure 3 reproduces using 2/60 and 1/60 per allocated woman. These answer different questions. The latter includes the chance of becoming pregnant.
* In Figures 2, 3 and 5 only 52 oral participants fit Pabuccu among the two denominators tested. Table 1 lists 54. The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/36153226/) supports 52. The [Canadian guideline, Figures 5a–b](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=9) uses 54 oral and 55 vaginal against the same IM arm in two separate analyses. These estimates share patients. No duplicate row within either analysis was found. The guideline also evaluates a different comparator, so its two estimates and the oral review cannot be pooled as independent replications.

These reconstructions constrain possible inputs. They do not recover a review team's files, demonstrate misconduct or identify a preferred regimen.
