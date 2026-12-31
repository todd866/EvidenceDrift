# Can the network explain the motivational interviewing estimate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMI_LEAF.md). Please use public evidence only.

The [depression review](https://doi.org/10.1002/wps.20906) reports a sustained-response odds ratio of **3.81 (95% interval 1.05–13.88)** for motivational interviewing added to usual care versus standard care in its subtype analysis. The [appendix D.1 counts](https://osf.io/download/gtezd/) give **3.40**. The treatment occurs in one trial with only one comparator. There is no second path through the network to explain the change.

## Four representations of the same 36-week assessment

| Source | Intervention | Control | Odds ratio calculated from displayed values |
|---|---:|---:|---:|
| [Registry results](https://clinicaltrials.gov/study/NCT01114334?tab=results), assessed participants | 15/67 | 4/58 | 3.89 |
| Registry events with missing counted as failures, our sensitivity check | 15/88 | 4/80 | 3.90 |
| [Trial Table 3](https://www.researchgate.net/publication/307886521_Motivational_Interviewing_Improves_Depression_Outcome_in_Primary_Care_A_Cluster_Randomized_Trial), imputed percentages | 21.76% | 7.25% | 3.56 |
| Review D.1 | 19/88 | 6/80 | 3.40 |

Multiplying the imputed rates by the randomized totals gives 19.1488 and 5.8. Rounding reproduces D.1 exactly. This is a plausible explanation for the count difference. We cannot establish how the review obtained its analysis inputs. Converting imputed percentages to integer counts cannot preserve the uncertainty of the imputation.

The [trial](https://pubmed.ncbi.nlm.nih.gov/27599229/) randomized ten care teams, four versus six. Its authors reported a week 36 remission difference of 14.53 percentage points (1.79–27.26) and no significant group-by-time interaction for remission. A PHQ-9 score below five at that visit does not establish continuous remission between visits.

## A check using the network structure

We screened every nonreference treatment in appendix J.7, page 104. Three occur in a single study whose only other subtype is standard care. We pooled arms with the same code. The two controls for this check reproduce their published odds ratios.

| Added treatment | Response counts | Calculated | J.7 |
|---|---|---:|---:|
| Psychodynamic therapy | 37/76 vs 25/73 | 1.8215 | 1.82 |
| Family therapy | 20/60 vs 4/23 | 2.3750 | 2.38 |
| Motivational interviewing | 19/88 vs 6/80 | 3.3961 | 3.81 |

In an unconstrained weighted least-squares network with one independent contrast for this treatment, its fitted log odds ratio must match the input. Moving it to the observed contrast makes its residual zero without changing any other residual. Changing its positive weight alone cannot shift the estimate. [Lean](SingleEdge.lean) checks this minimization principle for an abstract integer loss and the rounding inequality. It does not verify the review software. A different input, cluster-adjusted estimate, model constraint or reporting error could account for the gap.

## Does the difference matter?

With the D.1 counts and ordinary independent-cell log odds variance, the lower 95% limit reaches one when the added between-study variance is about 0.142. The main network variance of 0.196 gives 3.40 (0.92–12.52). A value of 0.176 gives 3.40 (0.95–12.16). The latter approximates the variance implied by the family therapy interval under the same formula. With zero added variance the interval is 1.28–9.00.

These are sensitivity checks. Neither variance is established as the exact subtype setting. Raw cells ignore clustering and the trial's imputation model. We cannot conclude the published test was wrong or that the intervention was ineffective. The missing pieces are the actual contrast estimate and standard error supplied to J.7.

[Python](mi_leaf.py) uses the pinned OSF PDF and [registry JSON](https://clinicaltrials.gov/api/v2/studies/NCT01114334), matching outcome groups by title. Two AI readers checked the source figures. No human review is claimed.
