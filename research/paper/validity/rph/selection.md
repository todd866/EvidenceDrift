# Who reaches embryo transfer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fselection.md). Please use public evidence only.

In the [STAR trial](https://pubmed.ncbi.nlm.nih.gov/31551155/), the point estimate changed sign depending on which patients counted. The endpoint here is ongoing pregnancy at 20 weeks. Both overall comparisons were statistically inconclusive.

| Measure | PGT-A | Morphology | Difference in percentage points |
|---|---:|---:|---:|
| Reached transfer | 274/330 | 313/331 | −11.53 |
| Ongoing pregnancy per transfer | 137/274 | 143/313 | +4.31 |
| Ongoing pregnancy per randomised patient | 138/330 | 144/331 | −1.69 |

One extra event in each intention-to-treat numerator matters for reproducibility. Simply replacing the denominators would be wrong. As an accounting identity, weight the per-transfer difference by the PGT-A transfer rate (+3.58 points), then weight the difference in transfer rates by the control pregnancy rate (−5.27 points). Add the residual from the extra events (+0.00092 points). The choice of reference arm affects this decomposition. It cannot assign causal mechanisms.

The [trial](https://d4z821dl16yci.cloudfront.net/pdf/Munne-2019-FS-STAR-CRT.pdf) and the [2024 ASRM opinion](https://www.asrm.org/practice-guidance/practice-committee-documents/the-use-of-preimplantation-genetic-testing-for-aneuploidy-a-committee-opinion-2024/) both distinguish the post hoc finding in women aged 35–40 per transfer from the inconclusive intention-to-treat result. This is a positive control for faithful transmission. The calculations below concern the overall population only.

## Would testing help patients who would reach transfer either way?

Randomisation identifies a strategy comparison under usual trial assumptions. It does not label the patients who would transfer under both assignments. Suppose the empirical arm proportions are exact population margins. Pair the three possible states under one strategy with the three under the other. Each strategy allows transfer with ongoing pregnancy, transfer without it, or no transfer. Only pregnancies counted in the transfer analysis enter this calculation.

| Assumption | Minimum share transferring either way | Compatible difference among those patients |
|---|---:|---:|
| Any pairing | 77.59% | −9.18 to +19.70 points |
| Nobody transfers only because of testing | 83.03% | −2.03 to +11.86 points |

These are sharp identification bounds at the observed margins. They exclude sampling uncertainty and are **not confidence intervals**. The second assumption is unverified. Neither interval estimates the chance that a particular patient benefits.

[Lean](Selection.lean) checks the joint table construction, the bounds on the difference in success counts and attainment at the minimum overlap. On the common scale 330 × 331, the unrestricted overlap is at least 84,754 units. The difference is between −7,783 and +16,693 units. Both extremes occur at that smallest denominator, so dividing by it gives the sharp rate limits. The scale represents probability mass, not extra trial participants.

The [calculator](selection.py) returns both extreme tables. For overlap m, selected mass s and successes x, the successes inside the overlap range from max(0, m − (s − x)) to min(m, x). Divide by m. The lower rate increases weakly with m and the upper decreases weakly. Thus the smallest feasible positive overlap gives the widest contrast when overlap is guaranteed. The calculator declines cases where overlap could be empty. [Tests](test_selection.py) independently enumerate every assignment of paired states for four people.

## What an evidence system should retain

Store the assignment denominator, transfer denominator, events on each basis, timing, subgroup status and reasons for non-transfer separately. Preserve the comparison a source actually makes. A per-transfer improvement cannot by itself answer the pre-treatment decision, even if the patient is thought likely to reach transfer. Baseline predictors measured before assignment could narrow these bounds by repeating the construction within strata. They cannot reveal both potential trajectories for the same patient.

[The subgroup claim in two professional guidance documents](star_age.md) follows the earlier abstract and the full trial separately.
