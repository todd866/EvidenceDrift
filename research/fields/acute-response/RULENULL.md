# How often do 8,000 fits agree by chance?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRULENULL.md). Please use public evidence only.

All 8,000 [training fits](RETURNRULE.md) assigned the higher-severity side to active treatment and the lower side to placebo. We reproduced that unanimity in 142 of 2,000 shuffled datasets even after breaking the link between severity and documented improvement within each arm and investigator group.

Each dataset reuses the same 172 participants across 2,000 four-fold partitions. The [masked extract](https://rdrr.io/cran/rbmi/man/antidepressant_data.html) pools three active arms and omits post-discontinuation measurements. We score a documented week-six patient global improvement rating of 1 or 2. Missing ratings contribute no documented success. We compare each learned rule with assigning everyone to the pooled active arm.

## What does unanimity rule out?

The [replay](rulenull.py) fixes the original partitions and searches both constant assignments and both directions at ten Hamilton cutoffs in every training fold. Each shuffle moves the binary response indicator once per person before refitting all 8,000 rules.

| Preserve response totals within | All fits choose active above some cutoff | Held-out gain at least the observed 8.89 percentage points | Both |
|---|---:|---:|---:|
| Arm | 51/2,000 | 27/2,000 | 15/2,000 |
| Arm and pooled investigator | 142/2,000 | 42/2,000 | 29/2,000 |

No shuffle produced unanimous selection of the reverse direction. The comparison need not be symmetric. For example, 42 of 84 active participants and 36 of 88 placebo participants started at 19 or above. The scoring rule weights matches by arm size and retains this imbalance. The stratified shuffle also retains group differences and can leave small cells entirely unchanged.

## Hold out each investigator group

The 17 pooled investigator groups range from 4 to 38 participants. Each group was excluded once. The remaining groups chose a cutoff of 19 fourteen times, 18 once and 17 twice. We divided training successes matching each rule by the corresponding training arm sizes. For evaluation we pooled held-out matches using the original arm denominators of 84 and 88.

The resulting gain was 9.63 percentage points. Eight groups contributed positively, six negatively and three zero. These contributions have different weights and do not estimate separate group treatment effects.

We then held this validation procedure fixed and changed what the shuffle preserves.

| Shuffle within pooled investigator | What survives | Gains at least 9.63 points |
|---|---|---:|
| Documented response separately inside each arm | Arm response totals and severity imbalance | 402/10,000 |
| Treatment labels, keeping each baseline and outcome together | Prognostic association and group arm sizes | 1,053/10,000 |

The first asks whether the ordering of responses by severity matters within arms. Even an ordinary prognostic association can matter here. The second asks how often comparable gains occur under exchangeable treatment labels with unchanged individual outcomes. It allows the overall arm difference to vary. Neither isolates treatment modification under a constant nonzero drug effect.

These are empirical tail frequencies for two reference models. The released data do not establish the original allocation blocks or exchangeability after masking. We also chose the outcome after [exploring this sample](SEVSEARCH.md). Neither frequency is a confirmatory trial test. The 17 groups come from the same study. An independent test of the treatment rule remains open.
