# Same prevalence, same patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPAIRED_SCREEN.md). Please use public evidence only.

In [Army STARRS, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4027964/), a screen and a clinical reappraisal interview classified 6.8% and 6.7% of respondents respectively as having a major depressive episode. Overall agreement was 94.3%. **Among people positive on either assessment, only 41% were positive on both.**

For every 1,000 people at those weighted rates, approximately 39 would be positive on both, 29 on the screen alone and 28 on interview alone. A service planning staffing sees a difference of one place. A service using either list as its sole gate to assessment would change the status of 57 people. This is a hypothetical use of rounded rates, not an observed referral policy.

## All eight individual diagnoses

The authors explicitly chose thresholds to match prevalence and also reported individual agreement. We re-express their weighted results for 460 respondents as positive overlap (Jaccard index). The clinical reference is the SCID. The screening measures are CIDI screening scales and the PTSD Checklist. Mania/hypomania uses a lifetime window, the other rows are 30-day classifications.

| Classification | Screen % | Interview % | Different labels per 100 | Both positive among either positive |
|---|---:|---:|---:|---:|
| Major depressive episode | 6.8 | 6.7 | 5.7 | 41.0% |
| Mania/hypomania | 4.9 | 5.2 | 5.6 | 28.7% |
| Panic disorder | 5.0 | 5.1 | 4.1 | 41.8% |
| Generalized anxiety disorder | 6.6 | 6.8 | 7.4 | 28.8% |
| PTSD | 6.7 | 6.4 | 6.3 | 35.3% |
| Adult ADHD | 8.2 | 7.1 | 9.2 | 24.8% |
| Intermittent explosive disorder | 20.8 | 20.4 | 14.0 | 49.3% |
| Substance use disorder | 4.9 | 5.4 | 5.2 | 32.9% |

All eight point estimates remain below half after allowing for printing precision. Sampling uncertainty is larger. For depression the reported sensitivity is 58.8% (SE 9.0 points) and positive predictive value 57.5% (SE 6.6). These are related estimates in one sample. The table does not prove a population threshold or count eight independent replications.

## Does recalibration help?

In [Qatar, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11323773/), the weighted clinical calibration sample comprised 485 people. The lifetime major depressive episode reference prevalence was 14.7%. Recalibrating the CIDI improved both kinds of agreement.

| CIDI | Prevalence | Absolute gap | Different labels per 100 | Positive overlap |
|---|---:|---:|---:|---:|
| Original | 10.4% | 4.3 points | 14.8 | 25.8% |
| Recalibrated | 14.5% | 0.2 points | 14.0 | 35.0% |

The gap fell by 4.1 points while disagreement fell by 0.8. This is a comparison within the calibration sample. In [Germany, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4394554/), the two-week PHQ-9 algorithm and a CIDI recency measure produced positive overlap of 28.8%. The CIDI recency rule can capture a recent symptom from an earlier episode. Neither instrument was designated the truth. We do not pool across settings, time windows or definitions.

## What survives compression?

Let b be positive on both and x and y positive on just one. The prevalence gap is proportional to |x−y|. Disagreement is proportional to x+y. Twice the smaller one-sided count disappears by subtraction. [Lean](PairedScreen.lean) proves this identity and the exact overlap range given equal margins. For two lists of size k in a population n, every common count from max(0, 2k−n) through k is feasible.

[Python](paired_screen.py) computes positive overlap as 1/(1/sensitivity + 1/positive predictive value − 1) using proportions. It cross-checks against aggregate agreement and prevalence where available. Inputs were checked against PMC XML tables for all three studies. In Germany the two conditional positive agreement rates play the same algebraic roles.

A diagnostic disagreement is not itself evidence of clinical error. Recall, interview timing, wording and genuine change can all matter. For an AI system replacing one assessment with another, the next test is to follow the two discordant groups separately. How often did each need help, receive care and benefit? An accurate prevalence forecast cannot supply those answers.
