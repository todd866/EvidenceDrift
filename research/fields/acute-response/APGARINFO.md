# How much precision can 17 low Apgar scores support?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAPGARINFO.md). Please use public evidence only.

[Arnison et al.](https://doi.org/10.1111/acps.13623) report an odds ratio of 3.68 (95% CI 1.58–8.55, p < 0.001) for a five-minute Apgar score below seven after ECT in pregnancy versus matched psychiatric inpatients. **The interval requires at least 22 informative matched sets under the model below. Table 4 shows only 17 low scores.** A separate outcome from the same paper passes the same type of check.

## Reconstruct the endpoint first

| Table 4 | Pregnancies | Apgar 0–3 | 4–6 | 7–10 | Outside displayed categories |
|---|---:|---:|---:|---:|---:|
| ECT | 97 | 0 | 9 | 86 | 2 |
| Inpatient comparison | 388 | 0 | 8 | 370 | 10 |

The last column is subtraction. It does not identify why the scores are absent. The calculation assumes the 17 displayed low scores are the only events used. Dropping incomplete sets cannot add events. Reclassifying unreported outcomes could change the bound. At least five additional events in distinct additional informative sets would be necessary, and might still be insufficient. That is a diagnostic threshold, not an imputation proposal.

## A ceiling independent of how the sets were formed

Assume independent matched strata with one exposed pregnancy each, binary outcome, unit weights, a common exposure coefficient and ordinary conditional logistic likelihood. Condition on each set's event count. The exposed member either has an event or does not. With conditional probability q its contribution to the information for the log odds ratio is q(1−q), at most 1/4. Sets with no events or all events contribute zero. A set cannot be informative without at least one event. Thus information I is at most 17/4 = 4.25. The argument permits unequal control counts.

For a conventional model-based 95% Wald interval on the log scale the full log width is 3.92/√I. Even allowing both endpoints to round outwards, log(8.555/1.575) is below 1.70. This requires I > (3.92/1.70)² = 5.317… . The same bound gives a two-sided Wald p-value above 0.0069 for any odds ratio rounding to 3.68. A different significance test need not obey that p-value bound.

## Positive control using Table 2

The authors also compare response among pregnant and nonpregnant patients who both received ECT. Response counts are 40/54 and 141/216. A feasible set histogram, counting **nonresponders** from zero to five per set, is (14, 15, 4, 18, 3, 0). It has 54 sets, 89 nonresponders and permits 14 nonresponders in the exposed position. The conditional response odds ratio is 1.6117, limits 0.79457 and 3.26919, p = 0.18593. All round to the published 1.61, 0.79, 3.27 and 0.19. This establishes feasibility only. The actual matches are unknown.

## Scope of verification

[Lean theorem](ApgarInfo.lean) `ApgarInfo.incompatible` proves the event count and information contradiction for rational q values given the lower bound on information. It was checked with Lean 4.37.1 and Std. The elementary real-valued inequality follows from (2q−1)² ≥ 0. [Python checker](apgarinfo.py) bounds the logarithms by rational Taylor inequalities for the exponential and searches for the positive control. The clinical transcription, likelihood interpretation, normal approximation and floating-point witness are outside the Lean proof.

The paper mentions conditional regression for testing. It does not establish that all printed statistics use one model-based Wald fit. An alternative interval procedure, weights, different matching unit or endpoint coding would need its own analysis. The decisive evidence would be the analysis specification and event counts actually entering each model. This result does not identify a causal effect of ECT or a replacement estimate. See the [premature birth analysis](ECTMATCH.md) for another endpoint and the [primary abstract](https://pubmed.ncbi.nlm.nih.gov/37852926/) for the authors' conclusions.
