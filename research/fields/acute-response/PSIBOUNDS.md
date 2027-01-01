# Could missing assessments erase the psilocybin response difference?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPSIBOUNDS.md). Please use public evidence only.

**No, for the direction of the sustained response comparison in this trial.** Even assigning every excluded niacin participant a success and every excluded psilocybin participant a failure leaves a 12.8 percentage point difference. Sustained remission is closer. Its contrast can reverse under one extreme assignment of totals.

[Raison et al., JAMA 2023](https://jamanetwork.com/journals/jama/fullarticle/2808950) randomised 51 adults with major depression to psilocybin and 53 to niacin, both with psychological support. The primary outcome was mean change on the Montgomery–Åsberg Depression Rating Scale (MADRS) at day 43. The reported difference was −12.3 points (95% CI −17.5 to −7.2). We examined two separate secondary outcomes that require **the same person** to meet a criterion on days 8, 15, 29 and 43.

| Criterion at all four visits | Psilocybin | Niacin | Raw complete-case difference | Bounds across all randomised participants |
|---|---:|---:|---:|---:|
| At least 50% MADRS reduction | 20/48 | 5/44 | +30.3 points | +12.8 to +35.7 points |
| MADRS at most 10 | 12/48 | 4/44 | +15.9 points | −1.0 to +21.9 points |

Differences are percentage points, not MADRS score units. The [registry results](https://clinicaltrials.gov/study/NCT03866174?tab=results) match the paper. The [analysis plan, p. 33](https://cdn.clinicaltrials.gov/large-docs/74/NCT03866174/SAP_001.pdf#page=33) specifies complete assessments for the main binary analyses. Three psilocybin and nine niacin participants were excluded from these comparisons. The authors also report imputation sensitivity analyses for the continuous primary and key secondary outcomes.

## What the missing data can change

Let x and y be additional successes in those excluded groups. For response the smallest difference is 20/51 − 14/53. For remission, (12+x)/51 can fall below (4+y)/53 only when x = 0 and y = 9. [Lean proof](PsiBounds.lean) verifies both inequalities. The [checker](psibounds.py) enumerates the 40 possible pairs of totals. These pairs are not equally probable. Known failures at observed visits could rule out some completions, so these are conservative outer bounds. They do not include sampling uncertainty or address expectancy, masking, treatment after dosing or selection into the trial.

## Why the remission interval excludes zero while the test misses .05

JAMA describes the absolute differences as adjusted. The following calculations use only the raw proportions and the ordinary unpooled Wald standard error, √[p(1−p)/n + q(1−q)/m]. They reproduce **all three reported point estimates and all six confidence limits** to the printed precision.

| Comparison | Raw difference and 95% CI, percentage points | Raw Wald p | Reported regression p |
|---|---:|---:|---:|
| Sustained response | 30.3 (13.5 to 47.1) | .00041 | .002 |
| Sustained remission | 15.9 (1.0 to 30.8) | .03646 | .051 |
| Per-protocol sustained remission, 12/44 vs 3/36 | 18.9 (3.0 to 34.9) | .02002 | .04 |

The paper rounds the main remission p to .05. The registry gives .051 and identifies the logistic model adjusted for sex and treatment resistance. The authors explain why they dropped site from the planned adjustment. The raw interval and the regression test need not agree at the threshold. The numerical match alone cannot establish how the authors generated the absolute differences. The calculation code or a precise statement of the adjustment used for each column would settle that question.

The trial used sequential testing and correctly described sustained remission as inconclusive in the main analysis. Selecting the per-protocol result or the raw interval instead would change that impression. The sustained response difference is much harder to explain away by missing visits alone. Neither result tells us whether participants stayed well beyond six weeks or regained the activities they valued.

This is a positive comparison for the [audit of visit definitions](VISITCHOICE.md). The four-visit rule preserves some information about individual trajectories that separate group means cannot supply. We did not pool trials across compounds or reconstruct individual records.
