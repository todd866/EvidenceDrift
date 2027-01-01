# When depression ratings disagree, what happens a year later?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERFOLLOW.md). Please use public evidence only.

At ten weeks, the interviewer-rated MADRS and self-reported PHQ-9 each identified 19 people with at least 75% improvement. [Only 12 were the same people](BOULDERSCALE.md). All 14 with conflicting assessments had both scores at the one-year visit. That lets us check the disagreement directly.

| Met the 75% threshold at ten weeks | Both at one year | MADRS alone | PHQ-9 alone | Neither | Missing |
|---|---:|---:|---:|---:|---:|
| Both | 3 | 2 | 0 | 5 | 2 |
| MADRS alone | 1 | 3 | 0 | 3 | 0 |
| PHQ-9 alone | 3 | 0 | 1 | 3 | 0 |
| Neither | 11 | 6 | 3 | 75 | 19 |

Of the seven initially identified by MADRS alone, one met both criteria later. Of the seven identified by PHQ-9 alone, three did. If we instead judge by later MADRS alone, the comparison becomes four versus three. There is no independent recovery standard here, and a single person changes each rate by 14.3 percentage points.

## Does agreement add information?

Among people meeting at least one threshold after therapy, compare those meeting both with those meeting exactly one. The outcome is meeting **both** thresholds a year later. We varied the threshold at each visit separately. The intervals below assign every missing later outcome first against and then in favour of the initial agreement group. They bound the observed sample, without accounting for sampling uncertainty.

| Ten-week cutoff | One-year cutoff | Both initially, later successes / observed | Exactly one initially, later successes / observed | Possible difference, percentage points |
|---|---|---:|---:|---:|
| 50% | 50% | 18/33 | 4/18 | +10.9 to +40.9 |
| 50% | 75% | 10/33 | 0/18 | +6.0 to +36.1 |
| 75% | 50% | 7/10 | 7/14 | +8.3 to +25.0 |
| 75% | 75% | 3/10 | 4/14 | −3.6 to +13.1 |

At 50% at both visits, even counting every missing outcome in the first group as a failure and every missing outcome in the second as a success leaves 18/36 versus 9/23. At 75% at both visits, the comparison turns on two missing outcomes. If neither person met both thresholds later, the agreement group trails. If even one did, it leads.

The distinction matters for automated follow-up. A system trained to reproduce a questionnaire label can look better or worse depending on which later questionnaire is used to judge it. These data do not show who would benefit from additional care.

## What was checked

We pooled treatment arms in this [psychotherapy trial](https://doi.org/10.1111/bjc.12347) for a descriptive prognosis question. Participants could receive other care after treatment. All changes use the same pretreatment baseline. The groups were selected after treatment and were never randomised to agreement. Of 156 allocated participants, 140 had both ten-week measurements and 119 of those had both later measurements. Nothing here bounds the classifications of the 16 without ten-week scores.

The [aggregate checker](boulderfollow.py) uses the same pinned totals from the [MADRS](https://itemresponsewarehouse.org/tables/luttenberger_2021_madrs/) and [PHQ-9](https://itemresponsewarehouse.org/tables/luttenberger_2021_phq9/) mirrors of the [trial deposit](https://doi.org/10.5281/zenodo.5645184). The [Lean proof](BoulderFollow.lean) checks the two equal-cutoff arithmetic claims conditional on those counts. It cannot validate an instrument or establish causality.
