# Which exams did readers pick when the votes looked the same?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVOTEBUDGET.md). Please use public evidence only.

The [earlier comparison](ARBITRATE.md) reversed the sign of the difference between screening pathways by imitating decisions as accurately as possible. That imitation also changed recall volumes from 1,787 to 1,008 in the AI arm and from 1,926 to 2,138 in the human arm. **The reversal disappears when we keep the original volumes and shuffle decisions within identical vote groups.** This limits what the first comparison tells us.

In the [UK reader study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035470/), 45,602 exams each went through two study pathways. For each arm and centre, group exams by the two initial yes/no votes in order. Randomly assign the recorded number of recalls to exams in each group without replacement. This preserves even the local workloads and the relative influence of each vote. We compute the exact expectation of that experiment.

| Exams linked to cancer | AI recorded | AI shuffled mean (SD) | Human recorded | Human shuffled mean (SD) |
|---|---:|---:|---:|---:|
| Found at original screen | 325 | 256.92 (6.10) | 326 | 244.84 (6.60) |
| Interval or next round | 31 | 30.60 (4.05) | 21 | 17.52 (3.06) |
| Combined | 356 | 287.52 | 347 | 262.36 |

For the AI pathway, 68.08 of the 68.48 recalls above the shuffle mean came from cancers found at the original screen. For the human pathway it was 81.16 of 84.64. The later diagnoses provide a much weaker signal. The SDs describe hypothetical shuffling within each arm, not sampling uncertainty or a paired test of the two arms.

## Could a better weighting of votes recover the difference?

Give a hypothetical allocator the true cancer fractions in all eight groups per arm, including future outcomes. Let it move recalls freely between centres and vote groups, picking uniformly within each group. Even with hindsight, the maximum **expected** number of cancer-linked exams recalled depends strongly on the arm.

| Total recalls allowed in each arm | AI maximum expected | Human maximum expected |
|---|---:|---:|
| 1,787 | 359.73 | 285.99 |
| 1,926 | 366.28 | 304.21 |

At its own workload the human pathway recalled 347 cancer-linked exams, 42.79 above this ceiling on the mean. The AI pathway's 356 falls below its ceiling of 359.73. That leaves open whether reallocating its workload could match its total. Matching a count would still leave the identities of the selected exams unresolved. A lucky random draw can exceed either mean.

The original screening process helped determine which cancers entered the screen-detected category. Historical votes, image findings, clinical recalls, reader notes and arbitration rules can all matter. The calculation cannot isolate tacit skill or establish earlier detection, correct lesion localisation or patient benefit. The comparison that would best distinguish these explanations would retain lesion-level markings, reasons for recall and independent follow-up.

## Checks

For a group of n exams, r recalls and cancer fraction p, the shuffle mean is rp and variance is rp(1−p)(n−r)/(n−1). The [exact arithmetic check](votebudget.py) uses [Supplementary Table 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035470.1/43018_2026_1128_MOESM3_ESM.xlsx). It fills groups from highest p down, then verifies the resulting score against an independent upper bound. For any threshold t and recall budget B the score cannot exceed Bt + Σ n max(p−t, 0). [Lean 4.37.1](VoteBudget.lean) proves that inequality for integer allocations with rates scaled to a common denominator. Python checks attainment for these four budgets and arms. Neither check validates the study labels.
