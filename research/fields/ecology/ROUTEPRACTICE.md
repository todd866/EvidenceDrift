# When does comparing routes help?

> **Working reanalysis · open for review.** AI-assisted arithmetic on published human experimental results. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Route%20practice). The people in this study solved maps in a laboratory.

Imagine a crew whose members compare routes after trying their own approaches. Now give each person a way to restore the best route they have ever found. The value of comparing notes may change, even if the people and routes stay the same.

In [Bernstein, Shore and Lazer's route experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126746/), intermittent sharing led constant sharing by **15 percentage points** in the raw frequency of finding an optimal route. In a second set of trials where people could reload their own best answer, the gap was **0.2 points**. The way a group remembers past successes belongs in the same reconstruction as the timing of its meetings.

## What changed when people could reload a route?

Teams of three worked through 17 rounds on a 25-city map. Participants saw peers' previous routes every round after the first, only on rounds 4, 7, 10, 13 and 16, or never. Everyone could see their own preceding answer. Storage added a display of their personal best with the option to restore and edit it. The analysis covered 514 team trials on five maps after the authors excluded a sixth because of a programming error.

| Sharing | Optimum found without storage | With storage | Change in mean log error | Change in best log error |
|---|---:|---:|---:|---:|
| Constant | 33.3% | 39.1% | −0.302 | −0.047 |
| Intermittent | 48.3% | 39.3% | −0.271 | +0.133 |
| None | 44.1% | 38.1% | −0.237 | +0.051 |

The percentages are raw team outcomes. The last two columns subtract treatment coefficients in Table 1, storage on minus off. Lower error means a shorter route. The prose describes a higher error measure with storage in the constant condition. The printed coefficients give −0.400 − (−0.098) = −0.302, consistent with the authors' interpretation that mean performance improved. The table gives standard errors for individual coefficients but omits their covariance. These contrasts and the 14.8-point change in the raw gap are descriptive. A difference in significance between two settings would not establish an interaction.

## How many successes can the reported progress measure cover?

Table 2 asks how often a player gets close and then improves. A player is in range with 22 or 23 correct links before the team has found an optimum. With intermittent sharing, storage raises the share of player rounds in range from 10.6% to 17.8%. But the improvement rate from that position falls from 8.9% to 2.2%. Multiplying the two rates gives about 9.43 and 3.92 improvements per thousand player rounds respectively.

**At least 47.8% of successful intermittent trials with storage must lack even one such improvement**, if the tables use the same trials and the rates are pooled fractions as described. Here is the count behind that statement.

* Three people and 17 rounds allow at most 51 player rounds per trial.
* Allow rounding in favour of the proposed pathway. There can be at most 51 × 0.1785 × 0.0225 = 0.20483 improvements per trial, against at least 0.3925 successful trials per trial.
* Give every improvement to a different successful trial. This covers at most 52.19% of successes. Repeated improvements in one trial or improvements in unsuccessful trials only reduce coverage.

This leaves room for a direct jump from farther away, an early optimum, or a difference between the measure of progress and the route that solved the problem. It does not show that nobody in those teams learned from a near miss. A route can also be close by distance without sharing the required number of links.

I enumerated integer counts consistent with the six success percentages and both Table 2 columns, allowing either rounding convention at exact half units. A dynamic program combines candidate treatment sizes that sum to 514. Under a denominator of 51 player rounds per trial, at least **35 successful trials across all six conditions** lack a counted improvement. The intermittent storage bound tightens to 48%. Counting only 48 possible transitions per trial in both rates gives at least 59 uncovered successes overall. Those are conditional bounds. Different samples, averages of individual rates or different definitions of improvement would need a new calculation.

## What travels back to the coast?

The [earlier six-player experiment](PAIRWINDOW.md) rewarded combining separate advances. This task rewarded a short route and allowed multiple optima on some maps. Both give reasons to take intermittent exchange seriously. The route study adds a complication. A dependable way to recover past work may help a crew keep everyday performance high while reducing the number of different routes people try.

For a coastal history I would distinguish remembering the last trip, recalling the most successful trip and knowing how to adapt it when winds or landing rights change. A pilot, a returning relative and a durable record might serve different roles. Neither experiment measures the value of those roles at sea.

## Reproduce

Run `sh research/fields/ecology/replay_routepractice.sh` with Python 3, curl and Lean via elan. The [runner](replay_routepractice.sh) checks a digest of the published article through the [analysis code](routepractice.py). The [report](routepractice.txt) shows the rounding and allocation bounds. [Tests](test_routepractice.py) compare the calculation against enumeration on small cases. [Lean](RoutePractice.lean) checks the 47.8% inequality given the stated rate bounds. The [trial archive](https://doi.org/10.7910/DVN/TSSQLY) returned HTTP 403 here. I could not verify the denominators against individual trials or refit the regressions.
