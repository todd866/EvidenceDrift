# How did a diet intervention reach nearly five standard deviations?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREVIEW_SCAN.md). Please use public evidence only.

The 2020 Cochrane review [Analysis 18.2](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=183) enters diet and social support endpoint depression means of 14.8 and 20.5 with SDs 1.1 and 1.2, using 31 and 25 participants. [Jacka et al., SMILES Table 2](https://doi.org/10.1186/s12916-017-0791-y) labels those exact parenthetical values as **standard errors of mixed-model estimates**. Substituting them into the SD fields reproduces the review's entire result, Hedges g −4.91 [−5.99, −3.83]. The review identifies the trial via the [Chatterton economic report](https://doi.org/10.1186/s12889-018-5504-8). The [SMILES correction](https://doi.org/10.1186/s12916-018-1220-6) concerns recruitment and participant information.

## An independent impossibility check

At 12 weeks, 10 dietary and two support participants had MADRS below 10. Suppose the review's columns were descriptive means and sample SDs for those same participants. Even allowing ±0.05 in each printed value, every dietary remitter lies at least 4.75 points below the assumed mean. Each support remitter lies at least 10.45 below it.

| Arm | Minimum sum of squared deviations from remitters alone | Maximum allowed for everyone by printed SD |
|---|---:|---:|
| Diet | 10 × 4.75² = 225.625 | 30 × 1.15² = 39.675 |
| Support | 2 × 10.45² = 218.405 | 24 × 1.25² = 37.5 |

Both interpretations are impossible. [Lean](Smiles.lean) checks the inequalities conditional on the counts, gaps and SD bounds. [Python](smiles.py) verifies the original structured table, remission text and review calculation. There is no such contradiction in the trial's own interpretation as model estimates. Its reported difference in change was 7.1 points [3.9, 10.4], favouring diet, with Cohen's d −1.16. That answers a different question. The endpoint SMD needs actual endpoint dispersion. Multiplying a model SE by the square root of a completer count is unjustified here.

## What would a citation checker miss?

[The scan](review_scan.py) takes the [specific review PDF](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf) and extracts all 73 SMD or RR statements containing an estimate and conventional 95% interval in Effects of interventions before Discussion. Each manually assigned target analysis is checked for the exact printed triple in any row of its forest plot. This checks numerical presence only. It cannot verify the trial, arm, subgroup, direction or meaning. The scope excludes unlabelled differences, other statistics, abstract and discussion. The unit is a statement, not a trial.

70 matched, including the diet result. Three did not. All three depression statements match the sickness absence analysis for the same comparison.

| Section | Depression comparison | Prose and absence plot | Depression plot |
|---|---|---|---|
| 2.4 | Short psychodynamic vs solution-focused | −0.91 [−1.62, −0.19] | −1.28 [−1.69, −0.86] |
| 2.4 | Long psychodynamic vs solution-focused | −4.61 [−5.84, −3.39] | −2.44 [−2.90, −1.97] |
| 2.10.2 | Aerobic vs relaxation/stretching | −0.06 [−0.36, +0.24] | +0.18 [−0.12, +0.48] |

See [section 2.4](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=28), [Analyses 10.1 and 10.3](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=172) and the [exercise reconstruction](DEMO.md). None changes which intervals exclude zero. The Helsinki psychotherapy trial inputs need separate source verification. No prevalence estimate beyond this section follows.

For evidence reuse, quarantine the −4.91 magnitude and preserve the original trial's reported change contrast. This is a single-study diet comparison. It does not enter the combined workplace intervention estimate. Independent source review pending.

[Which Helsinki participants support each outcome?](HELSINKI.md)
