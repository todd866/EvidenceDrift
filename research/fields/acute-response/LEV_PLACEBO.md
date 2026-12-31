# Five trials or eight independent effects?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEV_PLACEBO.md). Please use public evidence only.

[Figures 4 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087770/) compare levomilnacipran with placebo in depression. The 40, 80 and 120 mg comparisons in Asnis each use the same 175 controls. The 40 and 80 mg comparisons in Bakish each use the same 185 controls. These are legitimate individual comparisons. The overall forest plots count 1,567 placebo observations where there were 1,032 distinct control participants in the efficacy population. The extra 535 entries also carry 101 repeated remission events. [Trial designs and pooled sample](https://pmc.ncbi.nlm.nih.gov/articles/PMC4411644/) confirm the shared arms. The difference between the randomised and efficacy populations is a separate issue.

## What changes under the review's analysis rule?

[Python reconstruction](lev_placebo.py) uses the risk ratio, Mantel–Haenszel centring of Q, DerSimonian–Laird between-study variance and normal intervals on log risk ratios. It reproduces the review's remission estimate, interval, heterogeneity and p value to published precision. For an overall comparison of the trial-specific mix of doses with placebo, [Cochrane chapter 23](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) recommends combining eligible arms. The review used random effects at I² ≥50%. Both main remission analyses meet that rule.

| MADRS ≤10 remission | Units | I² | Risk ratio (95% CI) | p |
|---|---:|---:|---:|---:|
| Published counts, shared controls repeated |8|58.7%|1.302 (1.064–1.593)|.0105|
| Same counts, active arms combined within trial |5|70.6%|1.304 (0.991–1.715)|.0577|
| Regulatory counts for Bakish, controls repeated |8|55.8%|1.290 (1.061–1.567)|.0105|
| Regulatory counts for Bakish, arms combined |5|69.2%|1.294 (0.990–1.690)|.0589|

The average effect barely moves. The trial-level estimate is less precise. With five trials, a Hartung–Knapp interval using the printed counts spans 0.895–1.900. A fixed common-effect calculation instead gives 1.378 (1.195–1.591). Splitting each shared control and its events equally across doses as fractional counts gives I² 48.6% and a fixed-effect interval of 1.195–1.591. Even retaining random effects there gives 1.311 (1.055–1.629). Splitting preserves eight dose rows and does not model their correlation. Thus the significance change depends on the unit used for heterogeneity, beyond removing duplicated denominators. There is no claim that every defensible model loses significance or that the drug has zero effect.

As a control, the ≥50% symptom response result survives combining arms. Under the paper's fixed-effect rule, RR 1.346 (1.232–1.471) becomes 1.345 (1.214–1.489). These outcomes describe symptom thresholds, distinct from [combined functional remission](LEV_JOINT.md).

## Independent check on the counts

[Australian assessment, Table 44, p 61](https://www.tga.gov.au/sites/default/files/auspar-levomilnacipran-161213-cer.pdf#page=61) gives week-eight last-observation-carried-forward counts. In order 40 mg, 80 mg, placebo, response is 90/185, 87/187, 62/185 against 91, 88, 63 events in Figure 4. Remission is 55, 59, 34 against 56, 60, 33 in Figure 5. Analysis versions could differ. Substituting only that trial after combining doses yields 700/1,566 versus 356/1,032 responses and 434/1,566 versus 222/1,032 remissions. All four percentages now match the pooled symptom paper to one decimal. These reports overlap. They do not provide independent replication.

[Lean](LevPlacebo.lean) verifies the repeated denominators and event arithmetic. The statistical analysis is numerical. I found no evidence here that a clinical recommendation depended on this particular pooled result.

[What happens to withdrawals in the same review?](LEV_SAFETY.md)
