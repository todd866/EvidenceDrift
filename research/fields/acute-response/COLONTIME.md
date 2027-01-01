# A colon cancer result that reverses only when the model can recognise the history

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOLONTIME.md). Please use public evidence only.

Over five years the combination arm averaged about **228 more observed days alive without recorded recurrence** than the observation arm. It also averaged **118 fewer observed days alive after recurrence**. The net difference was about **111 days alive**. Both arms contain people with incomplete follow-up.

We tried to reverse that advantage by changing how time after recurrence counts. A rule using either of two clocks alone could not do it. A rule using both clocks at daily resolution could, but its reversal disappeared when tested on held-out people.

## Reconstruct the histories before scoring them

The [final trial report](https://pubmed.ncbi.nlm.nih.gov/7847642/) found lower recurrence and mortality rates with fluorouracil plus levamisole. We used the [survival package data](https://github.com/therneau/survival/blob/master/man/colon.Rd), described as closest to that report. These are different estimands from the paper's rate reductions. This is a historical methods audit.

The [checker](colontime.py) links two event rows per person in a [hash-pinned CSV mirror](https://vincentarelbundock.github.io/Rdatasets/csv/survival/colon.csv). It verifies that recurrence follow-up never exceeds vital follow-up and that the two end together when recurrence is unobserved. It partitions each horizon into observed days alive before and after a recorded recurrence, days after death and unobserved days. Same-day recurrence and death contribute zero days after recurrence. All 929 people are accounted for. We compare the combination (304) with observation (315), keeping levamisole alone (310) separate.

| Horizon | Extra observed recurrence-free days | Difference in observed days alive after recurrence | Possible difference in days alive |
|---|---:|---:|---:|
| 365 days | +20.15 | −22.44 | −2.29 |
| 1,095 days | +114.05 | −81.58 | +30.44 to +32.48 |
| 1,825 days | +228.33 | −117.78 | +105.99 to +114.99 |

Six people per compared arm were censored before day 1,825. The ranges allocate every unobserved day first against and then in favour of the combination. They address missing time, not sampling error. Approximate normal outer limits using the two extreme completions are −9.4 to +4.8 days at one year and +13.9 to +207.3 at five. The short-term estimate cannot establish early harm. Less total time after recurrence could reflect fewer or later recurrences. It does not establish shorter survival among comparable patients who recur.

## How much freedom does the scoring rule need?

Give each day alive without recorded recurrence weight one and each day after death zero. Allow days alive after recurrence any weight from zero to one, using the same rule for both arms. This is a stress test. The file lacks patient preferences, toxicity histories and direct quality-of-life measurements.

At one year a constant weight above 0.898 approximately changes the sign. At five years even the least favourable constant weight leaves +105.99 days, counting all missing time against the combination. Allowing a different weight every day since study entry leaves at least +105.86. Using days since recurrence instead leaves at least +105.92.

For each time cell, subtract the observation arm's mean post-recurrence days in that cell from the combination arm's. Give negative differences weight one and positive differences zero. This minimises the sum because each weight is free to vary independently. The [Lean proof](ColonTime.lean) checks the constant-weight inequalities, summation of lower bounds and the numerical bound for either single clock, conditional on the inputs. Python computes the event histories and cell counts.

| Width of bins on both clocks | Occupied cells | Worst difference in weighted days |
|---|---:|---:|
| 365 days | 15 | +105.99 |
| 90 days | 230 | +88.18 |
| 45 days | 848 | +76.34 |
| 15 days | 5,705 | +46.02 |
| 5 days | 28,673 | +7.51 |
| 1 day | 123,187 | −33.26 |

These grids illustrate sensitivity to resolution. Five days is not a universal transition point.

## Why the reversal fails

Subtracting the second clock from the first gives the day of recurrence. Only **19 distinct recurrence days** with positive observed post-recurrence time were shared across arms. A daily rule can therefore distinguish many histories without an explicit treatment label.

We learned that rule on four fifths of each arm and applied it to the held-out fifth, rotating through all participants. Tied or unseen cells received weight one half. Across 100 seeded partitions the held-out difference ranged from **+160.2 to +171.1 days**, averaging +165.6. This range describes split sensitivity, not a confidence interval. Unseen cells often fall back to half weight, which itself favours the combination. The held-out result evaluates this rule and fallback only.

The reversal is something we deliberately constructed. The investigators did not use this procedure. It shows why an audit should test whether the extra dimensions represent a reproducible patient distinction or provide enough detail to fit noise. The five-year result survived every common single-clock weighting examined here. That is a substantive positive finding for the trial.
