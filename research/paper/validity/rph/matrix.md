# Which patients count as a miss?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fmatrix.md). Please use public evidence only.

Two Swedish protocol evaluations give opposite answers to two questions about the same patients. Among severe injuries, how often was the full team absent? Among patients without a full team, how often was the injury severe? The numerator is identical. The second question uses the matrix denominator.

| Study | Severe without a full team / severe | Severe without a full team / all without a full team |
|---|---|---|
| [Karolinska](https://pmc.ncbi.nlm.nih.gov/articles/PMC5753828/), 2011 to 2013 | 17/247 → 24/249 (6.88% → 9.64%) | 17/314 → 24/610 (5.41% → 3.93%) |
| [TRAUMALERT](https://pmc.ncbi.nlm.nih.gov/articles/PMC6492485/), former to new criteria | 50/93 → 39/79 (53.76% → 49.37%) | 50/1,037 → 39/551 (4.82% → 7.08%) |

TRAUMALERT reports both measures and discusses the shrinking denominator. Karolinska reports the severe-patient measure. We reconstructed the other from its sensitivity and specificity counts. The latter cohort comprises activations. TRAUMALERT also includes patients without activation. Do not rank hospitals from these rates.

The papers discuss 5% as a benchmark. Apply it mechanically and Karolinska crosses into the acceptable range on the matrix calculation even as the fraction missed among severe cases rises. TRAUMALERT crosses out while the severe-case fraction falls. Neither study clears 5% among severe cases in either period. This is a sensitivity analysis of a reporting rule. It establishes no universal standard or actual change in policy. With m misses, a 5% ceiling requires at least 19m others in the denominator. The choice is between severe patients who got a full team and nonsevere patients who did not.

## Separate severity mix from the response

At severe share p, severe miss rate m and nonsevere no-full-team rate s, the matrix fraction is pm / (pm + (1−p)s). Hold p at each study's initial value, retaining each period's conditional rates. Karolinska then moves from 5.41% to 4.08%. The proportion of nonsevere cases without full activation rose from 25.58% to 48.15%, enough to offset more frequent misses among severe cases. TRAUMALERT moves from 4.82% to 4.81%. Its observed severe share rose from 7.83% to 11.37%. In this standardisation its upward threshold crossing disappears. Selection into the registry can itself change with activation policy. This arithmetic controls one margin only.

## A separate conflict in the four-hospital analysis

One TRAUMALERT hospital changed who performed triage. The sensitivity analysis excluding it is therefore particularly relevant to claims about the protocol itself. The published results for the remaining hospitals cannot all come from one ordinary count table.

* With new criteria, all five hospitals together had 39 severely injured patients without full activation. A subset has at most 39. To round to 67.6% missed among severe patients, the only possibilities are 23/34 and 25/37.
* That leaves either 11 or 12 severe patients with full activation. Neither permits any integer number of nonsevere full activations giving the reported 68.2% overtriage. [Lean](Matrix.lean) proves the conflict even allowing either rounding tie.

This argument needs no test statistic, former cohort or matrix denominator. It assumes unchanged classifications, common inclusion, unweighted proportions and nearest rounding. Separate analytic subsets, a transcription error or reclassification could explain it. No claim about intent follows.

### How much does the disputed information matter?

The [enumerator](matrix_replay.py) also retains the reported 1,311 patients, 707 and 316 limited responses and the parent cohort cell caps. The parent had 1,037 − 988 = 49 and 551 − 531 = 20 patients without activation. Each subset can contain at most that many. The six percentage constraints are overtriage, matrix undertriage and severe-case misses in each period. Counts below refer to distinct pairs of collapsed tables, without fitting p values or assigning probabilities.

| Percentage constraints set aside | Compatible pairs | Implication |
|---|---:|---|
| None | 0 | Inconsistent |
| New severe miss rate alone | 0 | Changing 67.6% alone cannot reconcile the rest |
| New overtriage alone | 20 | Severe miss rate rises from 53.66% to 67.57%. New overtriage must be 89.19–89.66% |
| Both severe miss rates | 21 | Severe miss rate falls from 51.76–53.01% to 41.67–42.37% |

These are conditional reconstructions, not estimates of the actual rates. The opposite directions show why silently choosing a repair is consequential. To settle this, obtain severe and nonsevere counts by full, limited and absent activation for each period and hospital, with exclusions and the denominator for each test. To assess patient safety, also link missed cases to delays, interventions and outcomes. A threshold crossing or a nonsignificant difference cannot settle that question.

The earlier Gemini screen flagged other discrepancies in Table 2. The subset result came from checking the full Results text separately. These were selected cases in a local collection, with no estimate of prevalence or claim of priority.

[Follow the two Swedish studies into later citations](nordic.md), including a documentation audit and a separate Norwegian policy simulation.
