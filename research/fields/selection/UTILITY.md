# How much does Norway's economic verdict depend on the missing comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FUTILITY.md). Please use public evidence only.

The [economic evaluation](https://doi.org/10.1016/j.jval.2026.10.007) and [work study](NORWAY.md) use the same Norwegian programme trial. Count them once when assessing replication. Registry linkage supplies costs and work outcomes. Health utility comes from EQ-5D-5L. The intervention arm was surveyed to month 36, usual care only to month 12. Even a perfect registry cannot observe the missing comparison from those questionnaires.

## A large change in estimated benefit can leave the decision intact

[Table 3](https://www.valueinhealthjournal.com/action/showFullTableHTML?isHtml=true&pii=S1098-3015%2826%2905821-3&tableId=tbl3) and the authors' catch-up scenario give these healthcare results per participant. Net monetary benefit values an additional quality-adjusted life-year (QALY) at €30,000 and subtracts additional healthcare spending. A positive value need not save money.

| Scenario | Incremental QALYs | Additional cost | Cost per QALY | Net benefit |
|---|---:|---:|---:|---:|
| Year one | 0.07 | €1,710 | €23,809 | €445 |
| Three years, projected comparison | 0.24 | €1,551 | €6,376 | €5,746 |
| Three years, usual care catches up by month 24 | 0.109 | €1,551 | €14,260 | €1,712 |
| Our scenario, equality immediately after year one | ≈0.072 | €1,551 | ≈€21,592 | €604 |

The first-year net interval spans −€384 to €1,383. The authors report 84% probability of cost-effectiveness at one year and at least 97.5% under their three-year catch-up assumption. No probability is estimated for our scenario.

[Calculation](utility.py) holds three-year cost fixed, recovering approximate gains from (net + cost) / 30,000 to reduce rounding error. Catch-up removes about 55% of the main QALY gain and 70% of net value. These are differences between scenarios, not fractions proved fictitious. Even crediting only the first-year gain leaves €445 + €1,710 − €1,551 = €604. That scenario carries the one-year estimate into the longer horizon without assuming the separately fitted models coincide.

At willingness to pay between €6,376 and €14,260 per QALY the two published three-year point estimates give opposite decisions, away from rounded boundaries. At €30,000 both favour the programme. The threshold is a policy choice.

## How far would usual care have to overtake therapy?

Starting from the authors' catch-up scenario, let x and y be usual-care advantages in mean utility at months 24 and 36. Hold earlier estimates and costs fixed. Linear interpolation gives month 24 twice the weight of month 36 because it borders two annual intervals. Net value becomes €1,712 − €30,000 × (x + y/2).

* Equal advantages at both visits break even at about 0.03804. [Lean](Real.lean) verifies that 0.039 is the first reversing step on a grid of thousandths even allowing euro rounding.
* If instead the entire first-year gap vanishes immediately after month 12, a usual-care advantage averaging just over 0.01007 across the next two years consumes €604. This path assumes faster convergence and uses a different starting point.

These are conditional thresholds, not estimates of likely reversal. No late usual-care utility observations in this trial distinguish those paths. Linked work outcomes can support an external benefit while leaving its health-utility magnitude open. The most informative missing measurements are contemporaneous utility in both arms soon after month 12 and again at 24 and 36 months, with follow-up independent of attendance.
