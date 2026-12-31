# Can admission scores tell clinicians which measure to choose?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FECT_RANKING.md). Please use public evidence only.

[The 2018 study](https://pubmed.ncbi.nlm.nih.gov/29857265/) reports the lowest perceived coercion among ECT recipients. A [2019 clinician survey by the same group](https://pmc.ncbi.nlm.nih.gov/articles/PMC6425791/) repeats the admission ranking and explicitly relates it to clinicians choosing measures. [Python](ect_ranking.py) resolves reference 24 in that paragraph to the original DOI. This is a documented suggestion for practice. No evidence here establishes a policy change, treatment substitution or clinical harm.

## What was ranked?

[Methods and Table 3](https://www.academia.edu/90920458/Restraint_prevalence_and_perceived_coercion_among_psychiatric_inpatients_from_South_India_A_prospective_study) describe a five-item MacArthur perceived coercion score measured near admission and discharge and exposure information collected about the hospital stay. I found no separate patient rating of how coercive each procedure felt. The admission score could precede an exposure. The paper reports multiple measures for many patients. The same person's score can contribute to several means.

| Recorded exposure | Admission mean among recipients | Difference vs nonrecipients | Discharge mean among recipients | Difference vs nonrecipients |
|---|---:|---:|---:|---:|
| Physical restraint |4.80|+1.54|2.27|+.57|
| Involuntary medication |4.51|+1.39|2.15|+.50|
| Isolation |4.44|+1.07|2.02|+.26|
| Chemical restraint |4.25|+1.62|2.14|+.77|
| ECT |3.06|−.59|1.48|−.39|

Physical restraint comes first by exposed mean, chemical restraint by exposed minus unexposed at both visits. These are different descriptive questions. The two measures have different comparison groups. Neither comparison adjusts for indication, severity, other exposures or timing. ECT stays lowest on both summaries. The paper gives p = .207 and .282 for ECT versus no ECT at the respective waves. Neither tests a head-to-head comparison with another procedure. The [paired column problem](TRAJECTORY.md) concerns a third contrast.

## An explicit reversal with the published admissions margins

Take only physical and chemical restraint. The reported counts are 40 and 116 of 200. Hold their overlap at a hypothetical 34. Each example below matches all four Table 3 admission means for these two exposures, including their respective nonrecipients, to the displayed precision.

| Synthetic case | Physical without chemical, n=6 | Chemical without physical, n=82 |
|---|---:|---:|
| A |22/6 = 3.667|323/82 = 3.939|
| B |25/6 = 4.167|326/82 = 3.976|

The full score histograms for each exposure and its complement are identical across A and B. Move three score-five observations from each of the both and neither groups to the two single-exposure groups, and move three score-four observations in the opposite direction from each. [Lean](EctRanking.lean) checks preservation of the margins and the reversal. Python verifies the nonnegative integer histograms. This construction addresses the two sets of admission margins alone. It does not recreate the patients, fit every table, exclude other interventions or establish a reversal in the actual cohort.

For a treatment choice, first identify a decision where both options are clinically available. Preserve the timing, reason, prior pressure, feasible alternatives and patient account of each event. The reported ECT group mean cannot establish how the same patient would have experienced an alternative.

[Where the two rankings travelled and what patients reported directly](COERCION_REUSE.md)
