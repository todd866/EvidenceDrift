# Who recovered when the work question did not apply?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLUR_JOINT.md). Please use public evidence only.

[Goldberg et al.](https://doi.org/10.1017/S1092852917000025) reanalysed a six-week lurasidone trial in major depression with two or three manic symptoms. This narrow population and post hoc endpoint are important. The authors report improvement on both symptom and disability measures. Their published agreement count also lets us recover the joint classification by treatment arm.

## The missing cross-tabulation

Read Figures 1–3 as inclusive thresholds, MADRS ≤12 and all three Sheehan Disability Scale (SDS) domains ≤3. Some prose uses strict inequalities. The abstract gives 31.3% while 33/106 in Results gives 31.1%. We use the counts. Week six uses last observation carried forward.

| Arm with SDS classification | Both | Symptoms only | Function only | Neither |
|---|---:|---:|---:|---:|
| Lurasidone, 106 | 33 | 20 | 8 | 45 |
| Placebo, 98 | 12 | 11 | 6 | 69 |

The article gives 53/108 and 23/100 symptom remitters, 41/106 and 18/98 functional remitters, 33 and 12 meeting both and 159/204 agreements. If the same cutoffs and nested samples were used, the number of symptom remitters among those with SDS is forced. With 45 disagreements, 59 functional remitters and 45 meeting both, it is 45 − 59 + 2×45 = 76. That exhausts all 53 + 23. Thus all four missing SDS classifications belonged to symptom nonremitters under those assumptions. [Lean](LurJoint.lean) and [Python](lur_joint.py) verify uniqueness. These are reconstructed aggregates, not accessed patient records.

Across arms 31/76 (40.8%) symptom remitters missed functional remission and 14/59 (23.7%) functional remitters missed symptom remission. Failure to cross a threshold can coexist with improvement. Comparing percentages among remitters does not estimate a causal effect in a common population.

## What changes the treatment contrast?

* At the main figure thresholds the combined difference is 18.89 percentage points. At MADRS ≤8 and all SDS domains ≤2 it is 21/106 versus 10/98, or 9.61 points. Unadjusted two-sided Fisher p values are .00127 and .0780. The paper reports adjusted logistic regression with baseline measures and region. The second unadjusted p does not refute its adjusted p < .05.
* The [core registry results](https://clinicaltrials.gov/study/NCT01421134?tab=results) use 70 and 69 for the SDS total change. The registry sets the total missing for people who did not work or study for reasons unrelated to their disorder. The post hoc analysis classifies at least 65 people outside that analysis. Different baseline requirements, carrying observations forward and rules for inapplicable domains could all contribute. We cannot attribute all 65 to employment status. The total and a domain threshold are different endpoints.
* Sensitivity only. Suppose those 139 are subsets with unchanged labels and retain all 12 placebo recoveries. The lurasidone advantage reverses if 21 or more of the 33 recoveries fall outside the 70. Both allocations fit the sample sizes. This is a bound on what the denominators leave unknown, not evidence of an actual reversal.

## Did the acute responders stay well?

At US sites 29 initially treated and 19 initially assigned placebo entered the [open-label extension](https://clinicaltrials.gov/study/NCT01423253?tab=results). Both groups then received lurasidone. Figure 5 reports 8/29 and 1/19 recovered at week six. The later definition requires meeting both criteria at extension months one and three, with 5/24 and 2/16 meeting it. The overlap with week-six recovery can be anywhere from zero to five and zero to one respectively. At least one of the two switch-group recoveries was not recovered at week six. The later label cannot establish persistence in the original responders or continued benefit versus placebo. The extension's registered primary outcomes concern adverse events.

Retain the work-item applicability rule, the scoring denominator, exact visits and whether both outcomes belong to the same individuals. [Related pooled analysis](FIXED.md) and [another trial programme with missing work scores](../selection/WORK_ROLE.md).

[How often do the two analysis populations differ across registry records?](SDS_REGISTRY.md)
