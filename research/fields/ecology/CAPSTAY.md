# Did capuchins still look for danger when food was at stake?

> **Working reanalysis · open for review.** AI-assisted reconstruction of [Wheeler (2010)](https://doi.org/10.1007/s10764-010-9419-1). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Capuchin%20vigilance). Individual observations would allow a within-animal check of the combined outcome.

[Playback evidence](CAPSOUND.md) shows what happened when listeners heard recordings of apparent false alarms outside competitive feeding.

**The monkeys most likely to show a visible response were just outside a feeding platform.** They responded in 10 of 17 observations, compared with 7 of 30 on the platform and 14 of 54 farther away. A simple account in which attention increases steadily with the amount of food immediately at stake misses that peak.

## Looking and leaving

In the [accepted manuscript](https://kar.kent.ac.uk/54728/1/Wheeler%202010%20IJP.pdf), Methods, every escape included vigilance. The published vigilance category counts only animals that looked without escaping. Counting both categories lets us ask how often a listener visibly checked for danger, then how often a visible response included flight. These are nested observations. The data give no order of mental decisions.

| Setting | Calls observed | Looked without escape | Escaped | Either | Escaped among responders |
|---|---:|---:|---:|---:|---:|
| Natural comparison | 44 | 11 | 12 | 52.3% | 52.2% |
| Experimental feeding | 105 | 23 | 8 | 29.5% | 25.8% |
| On food platform | 30 | 5 | 2 | 23.3% | 28.6% |
| Within 2 m, off platform | 17 | 6 | 4 | 58.8% | 40.0% |
| Beyond 2 m | 54 | 12 | 2 | 25.9% | 14.3% |

Among animals that stayed, 11/32 visibly checked in the natural comparison and 23/97 during feeding. A check could be a glance at the caller, a look down or a scan. Escape meant moving at least a metre up or horizontally. An animal could hear and assess a call without any scored response. Moving a metre need not forfeit a meal.

The original within-animal regressions found a context difference for escape and little evidence of one for vigilance alone. Pooling observations here, the fraction looking without escape barely moves (25.0% to 21.9%). The fraction showing **any** vigilance falls by 22.7 percentage points. Treating every animal that escaped as if it never checked would hide that difference.

The escape rate fell from 27.3% to 7.6%. Its 19.65 point gap can be split into **8.87 points** from the difference in visible response rates and **10.78 points** from the difference in escape shares among responders. Multiply each difference by the average of the other factor across settings. This averages the two possible orders of changing factors. It is an accounting identity. The animals responding in one setting may differ from those responding in the other.

## Four observations change the statistical reading

The location rows account for 101 of the 105 feeding observations and all eight escapes and 23 vigilance-only responses. Assuming these rows are subsets of the same observations, the four omitted cases all lacked a scored response. I found no explanation for the gap in the manuscript's Results.

Assigning the four to the three positions in all 15 possible ways leaves the adjacent response rate **24.3 to 38.2 points above** the on-platform rate and **21.7 to 34.7 points above** the distant rate. These ranges cover missing labels alone. They say nothing about sampling uncertainty.

For the 101 observations a two-sided Fisher calculation reproduces the reported location tests for escape (0.041) and vigilance alone (0.360). Combining them gives 0.032 for any response. Across the 15 assignments that last value ranges from 0.019 to 0.138. The descriptive ordering survives even as a conventional significance decision changes. These exploratory calculations treat observations as exchangeable given the margins. Only six animals were observed in all three positions and some contributed repeatedly. The original paper flags this problem. These values cannot replace an analysis by animal.

## Why this matters for the economics of communication

An animal holding food may lose its place by leaving. One waiting nearby may face similar danger with less to surrender. A distant animal may be far from the caller and any nearby predator. Wheeler proposes this combination of distance and cost. The unmeasured distance to the caller could also change how clearly an animal perceived the call. Feeding itself may divert attention. The natural comparison excluded contested high-quality foods and recent predator encounters. The platform analysis retained only the first bout per experiment. The comparison cannot isolate belief in deception.

The [caller study](CAPFOOD.md) counted cases in which **any neighbour** fled after a qualifying apparent false alarm. Here the observer tracked **one listener** during a spontaneous call. Dividing the two rates would mix different calls and audiences. Neither study alone tracks control of the resource through the entire encounter.

For a coastal landing, the distinction worth carrying forward is between someone already handling a catch, someone waiting to receive a share and someone beyond the immediate group. Each may hear the same warning. Looking up, moving and surrendering a claim have different costs. Whether claims survive an absence depends on others recognising them. The monkey observations provide a comparison for the first two actions. They supply no evidence of customary rights at ancient landings.

## Reproduce

Run `sh replay_capstay.sh` here with Python 3, uv, curl and Lean 4.36.0. The [replay](replay_capstay.sh) verifies the manuscript hash and [tests](test_capstay.py) check the counts against its Results and independently enumerate the tails. [Code](capstay.py) and [output](capstay.txt) include the conditional escape comparison. [Lean](CapStay.lean) checks a lower bound of 20 percentage points for both location gaps under the stated missing-label assumption.
