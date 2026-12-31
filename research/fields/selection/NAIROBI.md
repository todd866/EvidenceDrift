# How much does the Nairobi PM+ result depend on whom and what we count?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FNAIROBI.md). Please use public evidence only.

The [2017 trial](https://doi.org/10.1371/journal.pmed.1002371) recruited women with psychological distress and functional impairment. The main report concerns 421 women with a history of gender-based violence. The authors randomised 518 women overall to avoid publicly identifying survivors. The [protocol](https://doi.org/10.1371/journal.pmed.1002371.s001) specifies change in continuous GHQ-12 distress as primary at three months. Lower distress favours Problem Management Plus (PM+) over enhanced usual care.

* Main report, Table 3. The estimated improvement relative to the comparator was 3.33 points (95% CI 1.86–4.79).
* [Supplement S3](https://doi.org/10.1371/journal.pmed.1002371.s003). Among all 518 randomised women the corresponding estimate was 1.45 (0.07–2.82).

The groups overlap. Both estimates favour PM+. They cannot be subtracted to infer an effect in the remaining 97 women, and the difference alone cannot establish moderation by violence history.

## A checkable reporting discrepancy

The Results paragraph beginning “Table 3 provides” and [Table 3](https://doi.org/10.1371/journal.pmed.1002371.t003) give different GHQ-12 morbidity rates at three months. The methods describe categorical outcomes among completers and continuous outcomes from a hierarchical model. [Our check](nairobi.py) reads the publisher XML and S3. All calculations below use aggregate data.

| Three-month categorical result | PM+ | Enhanced usual care | Absolute gap | Usual care vs PM+ odds ratio |
|---|---:|---:|---:|---:|
| Table counts | 39/156 (25.0%) | 59/163 (36.2%) | 11.20 points | 1.70 |
| Prose percentages with table denominators assumed | 33/156 (21.15%) | 63/163 (38.65%) | 17.50 points | 2.35 |

The latter counts are the unique integer solutions under ordinary rounding with those denominators. They reproduce the direction and approximate magnitude of the prose OR of 2.3. [Lean](Real.lean) proves that a common cutoff change on unchanged scores and respondents cannot account for both shifts. A different scoring algorithm, analysis population or manuscript version could. We do not know which figures were intended.

The two-sided Fisher p-values are .0388 and .00093 respectively. These are diagnostics, not an assertion that the authors used Fisher tests. For a crude independent 2×2 log-Wald interval, the sum of four inverse cell counts is at least 4/156 + 4/163. Even the narrowest resulting 95% log interval has width .878. The prose interval of 1.7–3.0 permits at most .615 after rounding. Another model or interval procedure would need clarification. Neither issue invalidates the primary continuous analysis.

## Can targeting explain the rural result?

The [rural working paper](KENYA.md) reports PM+ by high baseline distress interaction estimates of +0.05 SD (SE .11, top third) and +0.06 (SE .09, top half) on a composite in Appendix D.2. Approximate normal intervals span −.17 to .27 and −.12 to .24. These are differences between subgroup effects. They are not estimates of benefit within distressed participants. The rural study differs in recruitment, setting, comparator, outcome and follow-up horizon. No common comparison here identifies whether targeting or elapsed time explains the different results.

[Did the conflicting counts reach a pooled result?](TRACE_PM.md)
