# When response rates stay steady, do the same people stay better?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERJOINT.md). Please use public evidence only.

Among 53 group CBT participants with complete scores, **13 met both response thresholds at treatment end and 14 did a year later. Only four met both at both visits.** Nine left that category and ten entered it. The net gain of one hides 19 changes of status in the same 53 people.

This is an exploratory reanalysis of [Luttenberger et al.](https://doi.org/10.1111/bjc.12347) using the authors' [unimputed participant data](https://doi.org/10.5281/zenodo.5645184). The original trial studied noninferiority of bouldering psychotherapy (BPT) to group cognitive behavioural therapy (CBT) on depression severity. The paired thresholds below are our question. The authors did not claim continuous individual recovery.

## Follow the same people

I summed all ten interviewer-rated MADRS items and all nine self-reported PHQ-9 items at baseline, after ten weeks and twelve months after treatment. Response here means at least a 50% decrease from baseline on **each** scale. A score missing any item was left missing. These comparisons keep the same complete panel in each row.

| Original assignment | Complete / allocated | Both visits | End only | Follow-up only | Neither visit |
|---|---:|---:|---:|---:|---:|
| BPT | 66/79 | 14 | 6 | 8 | 38 |
| CBT | 53/77 | 4 | 9 | 10 | 30 |

The threshold matters. Of 15 people meeting the rule only at treatment end, three still improved by at least 40% on both scales a year later. Two had less than 25% improvement on both. Crossing a cutoff does not diagnose relapse. Two observations cannot prove uninterrupted recovery.

## Can a relationship measured at one visit be reused across time?

Within each arm, compare PHQ-9 response rates among MADRS responders and nonresponders. For the last row each scale requires response at both visits. All rows use the same 119 people.

| Response window | BPT difference | CBT difference | BPT minus CBT |
|---|---:|---:|---:|
| Treatment end | 69.42 points | 62.58 points | +6.84 |
| One year later | 59.44 | 60.91 | −1.46 |
| Both visits | 65.17 | 43.33 | +21.84 |

The [ten-point sensitivity assumption](SOLUTIONLINK.md) holds descriptively at either visit alone and fails when both visits are required. Only eight CBT participants met the MADRS rule twice. This comparison is noisy. These are different measures and therapies from SOLUTION and cannot establish a bound for that trial. The exercise shows why the time window belongs in the definition of the outcome.

## What could missing scores change?

One recorded failure rules out meeting all four thresholds even when another score is missing. At 50%, this leaves seven unknown joint outcomes in BPT and ten in CBT. Across all 156 assigned participants, CBT leads only if all ten unknowns there succeed and all seven BPT unknowns fail. This is a logical condition, not a probability.

| Required decrease on each scale | Both visits, complete BPT / CBT counts | BPT minus CBT, all possible completions |
|---|---:|---:|
| 40% | 16 / 9 | −4.42 to +19.96 points |
| 50% | 14 / 4 | −0.46 to +21.39 points |
| 60% | 11 / 4 | −2.96 to +15.06 points |

These ranges address missing outcomes only. Sampling uncertainty and group delivery remain. After treatment, 20 CBT participants attended at least one BPT session. Additional therapy was common in both arms. The observations cannot establish which therapy caused longer-lasting recovery.

[Reproduction code](boulderjoint.py) verifies the deposit hash and treatment labels and prints aggregate counts only. The deposit uses t0, t1 and t4 for these visits, with the first follow-up PHQ item stored as t4sphq1.
