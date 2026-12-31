# How can a subgroup contain more cases than the whole trial pool?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVIL_SHIFT.md). Please use public evidence only.

[The vilazodone pooled analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5540350/) defines Columbia scale (C-SSRS) behaviour as any endorsement in categories 6–10 during double-blind treatment. These include preparatory behaviour and interrupted or aborted attempts. Do not equate the counts with attempts or deaths.

## An internal contradiction

[Table 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4091/5540350/1694bc8f3f57/yic-32-281-g004.jpg) reports 10 of 846 treated anxiety participants with behaviour. Its five component counts sum to 10. The denominator requires at least one postbaseline assessment. [Table 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4091/5540350/3d5099b0be55/yic-32-281-g007.jpg) additionally requires a baseline assessment. Among treated anxiety participants it reports 11 of 788 moving from neither ideation nor behaviour to behaviour and 2 of 38 moving from ideation to behaviour. Both rows sum correctly. The groups are disjoint. Under the stated common window and scoring, at least 13 of the 846 must therefore have had behaviour.

| Pool | Postbaseline behaviour count | Possible count from transition table |
|---|---:|---:|
| Depression, placebo |28|8–37|
| Depression, vilazodone |22|4–46|
| Anxiety, placebo |8|7–15|
| Anxiety, vilazodone |10|13–33|

The upper bound allows everyone outside the two baseline strata to have an event. If the transition counts stand and all other Table 4 values stay fixed, the crude ordering changes from 10/846 < 8/618 to at least 13/846 > 8/618. This conditional calculation cannot determine the correct count, let alone a treatment effect. The [Lean check](VilShift.lean) proves the subset contradiction and ordering.

## The three original reports

All three original anxiety papers explicitly report no suicidal behaviour in their C-SSRS results. This comparison uses structured assessments on both sides. It does not compare spontaneous adverse-event codes with scale answers.

| Trial | Placebo / active safety N | Ideation, placebo / active | Behaviour reported |
|---|---:|---:|---|
| [NCT01629966, adverse events, PDF p 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC4676920/) |221 / 452|22 / 15 + 15|None|
| [NCT01766401, suicidality, PDF p 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC4593467/) |198 / 200|8% / 6%|None|
| [NCT01844115, PDF p 6](https://www.psychiatrist.com/wp-content/uploads/2021/02/18635_vilazodone-in-generalized-anxiety-disorder.pdf#page=6) |202 / 202|11 / 16|None|

[Python](vil_shift.py) checks the registered adverse-event group sizes, matching all 621 placebo and 854 drug recipients in the pooled safety set. Even rounding the second study's rates generously, at most 16 placebo and 13 treated patients fit them. Summing across trials gives at most 49 and 59 with ideation versus 58 and 65 in Table 4. Its 8 + 10 behaviour cases also require reconciliation with the original reports. A different reanalysis of the same records could explain cross-publication changes. I found no reconciliation in the pooled methods. Request the per-trial coding rules, time windows, exclusions, baseline strata and aggregate counts of maximum categories before accepting either version. The registries establish group sizes only.

## Does the earlier coding gap recur?

On the printed numbers, yes. [Table 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4091/5540350/dfa2e4347880/yic-32-281-g003.jpg) reports five anxiety participants with the specific treatment-emergent adverse-event term for ideation. Table 5 reports 71 moving from neither category to ideation. At least 66 lack that specific code. In depression the corresponding bound is 129 of 137, even allowing all eight codes from the broader four-study pool to fall among the three assessed trials. These bounds depend on the transition table. The authors explicitly distinguish methods. No estimate of coding misconduct or true population incidence follows. See [the earlier levomilnacipran comparison](LEV_SHIFT.md).

[Follow the age comparison into a clinical review](VIL_TRACE.md)
