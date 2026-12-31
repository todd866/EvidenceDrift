# Does the forecast change the decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ftransport.md). Please use public evidence only.

We [fixed the evaluation plan](transport_plan.md) in 27cbd90 before scoring five historical datasets. This tests the [COMPETE procedure](rule_value.md) by refitting within each dataset. The endpoints and baseline predictors differ. No model trained on fertility data was transported to another disease.

## Primary split

Change from assigning everyone the better observed training arm. Negative Brier differences mean more accurate predictions. Negative yield differences mean worse estimated outcomes under the rule. Ranges cover all binary completions of censored test outcomes for fixed models. They do not quantify sampling uncertainty.

| Dataset | Included / held out / unknown in test | Additive Brier change | Interaction Brier change | Interaction rule yield change (percentage points) |
|---|---:|---:|---:|---:|
| [Colon](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html) | 619 / 310 / 1 | −.00367 to −.00309 | −.00417 to −.00366 | 0 |
| [Veteran](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html) | 137 / 69 / 3 | −.10908 to −.07027 | −.10914 to −.06902 | 0 |
| [Mayo PBC](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html) | 312 / 156 / 2 | −.05013 to −.04885 | −.04972 to −.04807 | −3.24 |
| [GBSG, stress only](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/gbsg.html) | 686 / 343 / 24 | −.03163 to −.00867 | −.03140 to −.00835 | +0.13 |
| [UDCA1, stress only](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/udca.html) | 170 / 85 / 8 | −.00885 to +.01203 | −.00921 to +.01127 | 0 |

The additive rule made exactly the reference choices in every primary split. The interaction rule changed none in colon or veteran, 35 in Mayo, one in GBSG and none in UDCA1. Switching to arm-mean adjustment gave −2.90 points in Mayo and +0.11 in GBSG. Neither stress dataset is used as evidence of causal effects. Preservation of random assignment in the released contrasts was not established.

## Mayo case

Among the 312 assigned participants, survival without transplant at 1,095 days was unknown for five. The training complete-case rates were 76.0% for placebo and 76.9% for D-penicillamine. The reference therefore chose the latter. The interaction rule instead chose placebo for 35 of the 156 held-out participants. In that subgroup, 7 of 15 assigned placebo versus 13 of 20 assigned active treatment met the endpoint. Neither unknown test outcome was in that subgroup.

The prediction gain was largest where the rule changed its choice. Brier loss fell by 0.0906 among those 35 and by 0.0358–0.0379 elsewhere. Yet estimated overall yield fell by 3.24 points. The exploratory paired 95% normal interval conditional on training runs from −9.72 to +3.24 points. The additive regression had slightly better Brier loss than the interaction model and retained the reference choices. This example separates prognostic improvement from evidence of useful treatment interactions. It gives no basis to claim established harm or recommend treatment.

## Repeated splits

For the interaction model over seeds 1621–1720, count a forecast gain or lower yield only when that direction survives all test completions. The final column additionally requires lower yield with arm-mean adjustment.

| Dataset | Better forecast | Higher yield | Same choices | Lower yield | Unresolved yield | Better forecast and lower yield | Both, second adjustment too |
|---|---:|---:|---:|---:|---:|---:|---:|
| Colon | 96 | 28 | 16 | 55 | 1 | 51 | 46 |
| Veteran | 100 | 9 | 82 | 8 | 1 | 8 | 7 |
| Mayo PBC | 100 | 41 | 20 | 32 | 7 | 32 | 24 |
| GBSG | 74 | 21 | 9 | 40 | 30 | 32 | 29 |
| UDCA1 | 46 | 0 | 98 | 1 | 1 | 1 | 1 |

Additive models improved prediction in 97, 100, 100, 76 and 46 splits respectively. Corresponding counts with both improved prediction and lower yield were 0, 1, 8, 2 and 0. An additive model can flip the overall choice after adjustment, even though it cannot individualise it. Splits share patients and are dependent. These frequencies describe instability and do not estimate prevalence across medicine.

## Audit trail

The [replay](transport.py) verifies [Rdatasets CSV](https://vincentarelbundock.github.io/Rdatasets/) hashes and uses only baseline features. Colon has two rows per person. We use death records and omit the levamisole-only arm. Mayo excludes 106 unassigned cases. The remaining endpoints and features are in the plan. No claim is made that these historical releases are complete contemporary trial records.

For each test participant compute the paired score with outcome 0 and 1 if unknown. Sum row minima and maxima separately. [Lean](CompletionBounds.lean) proves these endpoints attainable for additive scores on common integer scales. Tests check against enumeration. Bounds do not cover missing training outcomes, unmeasured harms, selection into these datasets, treatment crossover or uncertainty in event definitions. Complete-case training may itself be biased. Repeated splits cannot replace external validation.

[Cross-fitted comparison](crossfit.md) counts each patient once per endpoint and checks both fixed choices.
