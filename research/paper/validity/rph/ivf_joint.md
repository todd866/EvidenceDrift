# Can the same trial summaries imply a halving of risk?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fivf_joint.md). Please use public evidence only.

[Oudshoorn et al., Tables III and IV](https://researchmgt.monash.edu/ws/portalfiles/portal/255080485/255080255_oa.pdf#page=6) report events over repeated cycles. The question here concerns the proportion of women with at least one recorded OHSS event among the 253 and 266 women with cycle data. The two missing women are outside this estimand. The halving threshold is an illustrative post hoc decision, with no claim of clinical significance.

Two synthetic assignments satisfy the published cycle reaches, first-cycle grade counts, assessed-cycle totals and grade counts, and the five rounded Table III tests below under one set of assumptions. They differ in who experiences a later event. Each has 24 and 56 events. Each has six and five women with severe events.

| Assignment | Women affected, reduced | Women affected, standard | Observed RR | Difference |
|---|---:|---:|---:|---:|
| A | 23/253 | 53/266 | 0.456 | −10.83 pp |
| B | 24/253 | 44/266 | 0.573 | −7.06 pp |

| Test | A | B | Printed |
|---|---:|---:|---:|
| Any OHSS | .000971 | .001004 | .001 |
| Mild | .008031 | .008013 | .008 |
| Moderate | .001066 | .001066 | .001 |
| Severe | .712436 | .712436 | .712 |
| Ordered grade | .000881 | .000978 | .001 |

The earlier [severe-event analysis](ivf_cycles.md) recovers one aspect of recurrence conditional on the model. That does not recover the overlap between other grades. [Lean](JointCounts.lean) proves that no rule using just the two event totals correctly decides the half-risk predicate for every profile with these totals. The additional statistical compatibility comes from [numerical tests](test_ivf_joint.py), outside Lean.

## How the examples were constructed

The [plan](ivf_joint_plan.md) targeted four binary rows. Gemini reviewed the initial restricted family, including lack of cross-grade repeats. We then allowed changes of grade and added an exploratory ordinal check. We retained distinct moderate cases as stated in the trial footnote.

The [generator](ivf_joint.py) has three parameters per arm. They count mild recurrences, first mild cases assessed twice, and second-cycle events in people with a different first grade. The paired values are (1,1,0) and (0,18,3) in A, and (0,7,0) and (7,29,5) in B. For each combination one deterministic allocation fills mild to severe, mild to moderate and moderate to mild transitions in that order. First severe cases have depth one in the reduced arm and three in the standard arm. First moderate cases have depth two. All later events occur in cycle two of women with two cycles. Unassessed cycles are second cycles of separate noncases. Remaining cycle counts are filled with event-free histories.

These constraints deliberately simplify follow-up. The construction cannot establish what happened, probability of a history, compatibility with all other clinical outcomes, or whether every synthetic transition would have occurred under actual care.

## Sensitivity to statistical implementation

We used the [companion methods](https://pure.rug.nl/ws/portalfiles/portal/51688656/dex318.pdf#page=4) as a starting point. Binary outcomes use unadjusted log-link GEE, independent working correlation and uncorrected woman-clustered sandwich Wald tests. Moderate uses uncorrected Pearson chi-square as a separate calculation. [Ordinal sensitivity](ivf_ordinal.py) assumes a common arm effect on three cumulative logits. The first working covariance keeps the mathematical dependence between nested indicators in a cycle, assuming independence across cycles. A second version treats the three indicators as independent in the working covariance. Both use woman-clustered sandwich inference. Neither is confirmed as the exact trial implementation.

| Filter | Parameter pairs | Distinct pairs of affected counts |
|---|---:|---:|
| Four binary rows | 15,247 | 41 |
| Also ordinal, within-cycle blocks | 15,201 | 41 |
| Instead ordinal, diagonal | 0 | 0 |
| Blocks plus tighter mild and any p tolerances | 151 | 11 |

There were 109 × 3276 = 357,084 parameter pairs before filtering. The tighter tolerance is ±0.00005 for mild and any, one tenth of a rounding half-width. The two examples above pass it. A failure of the diagonal model within this family cannot disprove the published analysis. Binary and ordinal ledgers count parameter choices, not independent patients, posterior probabilities or sharp bounds.

Checks reconstruct all accepted binary profiles from the grouped histories. Statsmodels 0.15.0 independently reproduces both examples using ordinal GEE with two covariance structures, plus log-link Poisson GEE with robust variance, equivalent here to the two-group independent-working log-binomial sandwich. SciPy verifies the Pearson calculation. The model choice and equivalence are conditional on this saturated binary arm design.

A low-burden addition to a trial report resolves this particular ambiguity. Publish distinct women affected by arm alongside counts of episodes, with denominators, observation horizon and missing follow-up. No patient identifiers are necessary.
