# Did alarm calls help capuchins get food when rivals could monopolise it?

> **Working reanalysis · open for review.** AI-assisted reconstruction of [Wheeler (2009)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2817219/). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Capuchin%20platforms). The joint counts of platform number, food quantity and outcome would be particularly valuable.

[Listener responses](CAPSTAY.md) were most frequent just off the platform. This separate analysis follows one listener per observation.

**Apparent false alarms were 5.3 times as frequent per observation with one or two platforms as with five or six.** We can put a number on how much the unequal food supply could matter. We cannot tell which arrangement gave callers the better chance of getting food after calling.

Wild tufted capuchins were given pieces of banana on suspended platforms. A listener that leaves food in response to an alarm may lose its place. Staying put risks ignoring a real predator. For the caller, even a genuine escape by a neighbour may leave another animal in control. This makes the distribution of food and the decisions of third parties part of the same communication problem.

## Where the calls happened

I read the three alarm bars from [Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/795e/2817219/74ecd8712664/rspb2009054401.jpg) using the lower axis and added adjacent rows of Table 1 for the denominators. The upper bars agree with the implied counts without alarms. The caption refers to experiments, but these totals correspond to 499 observations of individual animals across 321 experiments. Repeated observations share animals and sometimes events.

| Platforms | Observations with qualifying alarm | All observations | Percentage |
|---|---:|---:|---:|
| 1–2 | 14 | 147 | 9.52% |
| 3–4 | 9 | 240 | 3.75% |
| 5–6 | 2 | 112 | 1.79% |

The study excluded apparent threats, responses to other alarms and aggression from this category. A missed threat, stress or a learned association could still produce a call. Twenty-four qualifying calls came from subordinates. The paper's separate within-animal comparison used **1–3 versus 4–6** platforms with matched numbers of observations. Eight animals called more often with fewer platforms, two less often and one equally often. The pooled figure answers a different question. The text gives both 13 and 14 callers, so I avoid using unique callers as a denominator.

## How much could food quantity explain?

Only the 5–9.9 and 10–19.9 banana bands occurred at both platform extremes. I gave both groups the same mix of these bands, weighting them by their pooled observations (71 and 143). This leaves out 12 observations with 2–4.9 bananas at the concentrated end and 33 with 20–30 bananas at the dispersed end. The paper's separate split at ten bananas cuts across the table bands.

There are 702 ways to distribute the 14 and two alarms across their respective quantity bands given those margins. Across them the standardised difference ranges from **−3.96 to +12.15 percentage points**. These are bounds under the published margins used here. The allocations have no assigned probabilities and need not all fit the unpublished individual histories.

| Maximum alarms allowed among the 12 smallest provisions | Lowest possible standardised difference |
|---:|---:|
| 0 | +2.90 points |
| 3 | +1.19 points |
| 5 | +0.04 points |
| 6 | −0.53 points |

Erasing the advantage requires at least six alarms in those twelve observations. One reversal puts six there, eight in the next band and both dispersed alarms in that same next band. The arithmetic makes the required concentration visible. We have no direct count for it. Even equalising these broad bands leaves differences in rank, time at risk, season and the identities present.

## Who gained control?

At least one neighbour fled in ten of 25 cases. The caller entered and got food four times, continued eating as others left three times and remained blocked three times. Counting continued feeding as a benefit assumes the departures helped. We lack a measurement of extra intake.

I enumerated 532 tables assigning those outcomes and the 15 cases without escape to the three platform groups. Comparing 1–2 against all 3–6 platforms gives two different thresholds.

| Outcome | Total | Minimum in 1–2 for higher frequency per observation | Minimum in 1–2 for higher frequency per qualifying call |
|---|---:|---:|---:|
| Any escape | 10 | 3 | 6 |
| New access | 4 | 2 | 3 |
| New access or continued feeding | 7 | 3 | 4 |

For example, if three of seven apparent benefits occurred at one or two platforms, the caller would benefit more often per observation (3/147 versus 4/352) and less often per call (3/14 versus 4/11). Every count from zero to seven fits these margins. That example is hypothetical.

The [later playback study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3746121/) found similar overall antipredator responses to recordings from genuine and apparent false alarms outside competitive feeding. That leaves room for context to shape what listening costs. In the [chimpanzee food experiment](GRUNTCHOICE.md), approaching a sound and eating at its source also came apart.

For a coastal reconstruction, imagine a landing where one household can exclude others from a catch. A warning could draw people away while a second claimant still controls access. A dispersed harvest changes both what a listener stands to lose and who can take advantage of a departure. The capuchin observations suggest recording who stayed, who moved and who ultimately ate. They cannot establish how human language began or how ancestral landings were governed.

## Reproduce

Run `sh replay_capfood.sh` here with Python 3 and Lean 4.36.0. [Code](capfood.py), [output](capfood.txt), [tests](test_capfood.py) and [replay](replay_capfood.sh) use manually transcribed aggregate counts. [Lean](CapFood.lean) checks the six-alarm necessity and both seven-benefit thresholds conditional on those counts. The replay cannot verify the graph reading independently.
