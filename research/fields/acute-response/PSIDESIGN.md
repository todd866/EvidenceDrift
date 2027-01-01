# Can a depression scale explain a difference between four trials?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPSIDESIGN.md). Please use public evidence only.

A [2026 psilocybin review](https://doi.org/10.3390/psychiatryint7030137) reports that the depression scale strongly moderated the effect in comparisons between groups. We recovered its test and both coefficients from the nine rows of [Figure 4](https://mdpi-res.com/psychiatryint/psychiatryint-07-00137/article_deploy/html/images/psychiatryint-07-00137-g004.png). Two rows match changes within the same people. More fundamentally, **no trial contributes a second scale to that comparison**.

## Which patients supply the reference category?

All three GRID-HAMD rows come from the same Johns Hopkins trial. The [original report](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2772630) distinguishes two questions.

* How much did the 24 treated participants change from their own baseline? At weeks 1 and 4 the paired estimates were both d = 2.3 (95% CI 1.5–3.1). The [follow-up](https://doi.org/10.1177/02698811211073759) reports the same values. Both estimates, times and intervals match rows attributed to Gukasyan in the review's between-subjects panel.
* How far apart were the immediate and delayed groups? At weeks 5 and 8 after enrolment the estimates were 2.5 and 2.6. The panel includes the week 5 contrast under Davis. Its week 8 counterpart is absent.

These are different comparisons even though the post-treatment visits correspond. Clustering can account for correlated observations. It cannot supply the missing comparison group. A [2024 review](https://doi.org/10.3389/fpsyt.2024.1359088) explicitly links the two reports as stages of one study. The same cohort also affects the [safety plots](PSISAFETY.md).

## Reconstructing the reported test

We used the printed percentage weights, fitting a shared linear week slope with and without separate scale intercepts. The partial F test compares their weighted residual sums of squares. Coefficients are differences from GRID-HAMD in standardised effect size.

| Rows | MADRS | QIDS-SR | F | Nominal p |
|---|---:|---:|---:|---:|
| All nine | −1.47 | −2.02 | 23.44 (2, 5) | .0029 |
| Remove the two paired rows | −1.61 | −2.15 | 5.54 (2, 3) | .0984 |

The first row matches section 3.4.1. The second holds the remaining weights fixed. The gaps grow while the nominal evidence weakens. Neither calculation estimates a new variance component or validates row independence. The authors describe study-level clustering. Reproducing the reported numbers without cluster identifiers does not establish what software options they used. The extraction file and model output would resolve that question. This check concerns the scale test only.

## What the data cannot separate

The nine rows cover four cohorts. Carhart-Harris supplies QIDS-SR, Hopkins supplies GRID-HAMD, and Goodwin and Raison supply MADRS. Four visits from Raison still give only one instrument.

Suppose each predicted effect adds a trial intercept, a scale effect and a visit term. Set every scale effect to zero and add its old value to the corresponding trial intercept. Every fitted observation stays identical. Any other set of scale effects works too. [Lean proof](PsiDesign.lean) verifies this for rational-valued additive models with unrestricted trial intercepts and a single instrument per trial. [Numerical check](psidesign.py) verifies the mapping and reproduces the test from the transcribed figure.

A random-effects model can impose assumptions about how trial differences relate to scale choice. Those assumptions do the work of separation here. A direct check would compare instruments measured in the same participants at the same visits against the same comparator, retaining their covariance. The review's result alone cannot tell a clinician how much changing the questionnaire would change the measured treatment effect.
