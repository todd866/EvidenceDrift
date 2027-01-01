# How unusual was the two-response reversal?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FARM_GAP.md). Please use public evidence only.

[Study 516](VORT_DEN.md) was exceptional. Of 218 arms with room for two additional responses in the workbook denominator gap, **only its venlafaxine arm changed the first-place set** at the [tutorial's](RANK_TRIAL.md) 1.25 threshold. Smaller changes elsewhere were common. Two additional responses changed at least one of 153 pair classifications in 86 of the 218 arm tests, across 75 of 120 eligible study IDs.

These are one-arm sensitivity tests. The scenarios are neither equally likely nor independent. None establishes what happened to any missing participant.

## Reconstructing the denominator

All 179 study IDs (361 arms) had a unique match in the [review workbook](https://doi.org/10.17632/83rthbp8ys.2) after combining dose arms within drug and rounding responder sums to the nearest integer. The match uses the complete set of drug names, randomised totals and response counts per study. It consumes 366 workbook rows. [Two IDs share a protocol](C1763.md), so 33,428 summed randomised entries cannot be interpreted as unique people.

The workbook gives a response denominator for completers plus imputed observations. It can include last observations carried forward. A difference from the randomised total does not establish the reason for exclusion or the true outcome. The [review protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC4947714/) initially treats unknown binary outcomes as nonresponse. We asked how much that convention can matter downstream.

* 41 IDs have identical denominators. Three (175, 178 and 412) lack complete denominator data and stay unchanged.
* 99 IDs have a gap with no response count flagged as imputed. Their denominators fall from 24,023 to 22,574. Another 36 have at least one flagged response count and fall from 3,714 to 3,198. The latter group needs extra caution because the numerator itself was estimated.
* Holding randomised totals fixed, adding one hypothetical response in one eligible arm at a time changes at least one comparison in 23/181 unflagged and 23/69 flagged-group tests. None changes the leader. Adding two changes 58/160 and 28/58 respectively. We only add up to the recorded gap, with no changes to other arms. This does not search joint changes across arms.

## Changing the denominator instead

For each of the 135 IDs with complete data and a gap, we replaced all its randomised denominators with the workbook response denominators, holding response counts fixed. We refitted the network after each substitution. Counts below refer to study IDs, not comparisons.

| Worthwhile odds ratio | At least one pair changes | Set of leaders changes |
|---:|---:|---:|
| 1.10 | 74 | 0 |
| 1.20 | 63 | 8 |
| 1.25 | 36 | 1 |
| 1.30 | 32 | 1 |
| 1.40 | 21 | 0 |
| 1.50 | 23 | 1 |

At 1.25, changing all 99 unflagged IDs together produces a three-way tie between bupropion, escitalopram and vortioxetine. Changing the other 98 while leaving study 516 untouched keeps vortioxetine alone in first place. Changing all 135 yields a tie between escitalopram and vortioxetine and changes 12 of 153 calls. Both joint ties persist after dropping either version of the repeated protocol. A uniform change across studies has a different effect from changing the most influential study alone.

[Code](armgap.py) uses the [independent tutorial reconstruction](ranktrial.py). In this complete round robin each pair contributes one win, loss or tie. For fixed tie parameter the Davidson log likelihood has a permutation-invariant denominator term and symmetric regularisation. Each log ability's linear coefficient is wins plus half the ties, equivalently half the net wins plus a common constant. Thus the top net score identifies all leaders. The joint scenarios also check this against numerical optimisation. The analysis concerns one teaching network and a response endpoint. It cannot estimate the prevalence of fragile prescribing decisions.
