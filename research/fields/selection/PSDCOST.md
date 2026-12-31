# When would the higher-AUC model miss more patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPSDCOST.md). Please use public evidence only.

The [post-stroke review](https://doi.org/10.3389/fpsyt.2025.1629023) assigns neural networks a pooled AUC of .88, with two reports and a wide interval. The reports ask different questions.

* [Hama et al.](https://doi.org/10.1038/s41598-020-76429-z) classify HADS depression scores above 9. The authors report 274 inpatients overall, 40 depression cases and 80 controls in Table 1, balanced analyses and ten-fold cross-validation. They excluded people unable to undertake the cognitive testing. Perceived stress contributed most to classification in Table 3. The pooled review's 274 cannot be read as 274 independent depression test predictions.
* [Qiu et al.](https://pubmed.ncbi.nlm.nih.gov/34624525/) restrict the cohort to BMI ≥24 and describe DSM-5 and HAMD-17 criteria at three months. The review's Figure 2 gives .73 for the network and .77 for a decision tree in this report. The accessible primary abstract does not verify these AUCs. No patient-level comparison across the two reports is warranted.

## Hold the task and evaluation population fixed

[Table 2 XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7658360.1/PMC7658360.1.xml) and [extraction](psdcost.py). Hama's neural model achieved AUC .949. At the reported operating points, multiply each sensitivity and specificity by 40 to express performance per 40 scale-positive and 40 scale-negative people. All four implied PPVs and NPVs reproduce the printed values to four decimals. These are equivalent counts, not recovered individual predictions.

| Rule | Detected | Missed | Correct negatives | False alarms |
|---|---:|---:|---:|---:|
| Neural network | 33 | 7 | 37 | 3 |
| Stepwise linear regression | 38 | 2 | 27 | 13 |
| Logistic regression | 36 | 4 | 28 | 12 |
| Partial least squares | 34 | 6 | 29 | 11 |

At equal class weights the stepwise rule trades ten additional false alarms for five fewer misses. Even on a common set of 80 people, the marginal totals cannot say which individuals change. Switching could recover 5–7 missed cases while newly missing 0–2, depending on overlap.

## Which action does a score trigger?

Let a flag trigger further assessment. Assume each missed scale-positive costs M, each false alarm costs F, and prevalence is p. Set x = pM and y = (1−p)F. Expected loss times 40 is misses × x + false alarms × y. The [Lean result](Real.lean), namespace MoodScreen, checks the exact minimum for every nonnegative rational weighting by scaling to integers.

| Lowest loss among six fixed policies | Range for x/y with y positive |
|---|---|
| Flag nobody | 0 to 1/11 |
| Neural | 1/11 to 2 |
| Stepwise | 2 to 13.5 |
| Flag everybody | Above or at 13.5 |

Adjacent policies tie at boundaries. At 50% prevalence the neural and stepwise rules tie when a miss costs twice a false alarm. At a hypothetical 10% prevalence the tie moves to 18 times. At that prevalence the neural PPV would fall from 91.7% to 55%, assuming unchanged conditional performance. Neither prevalence nor costs here are recommendations. Sensitivity and specificity can also change with case mix.

This comparison fixes the published thresholds. Retuning could alter the ranking. It does not include sampling uncertainty, test burden, capacity constraints, treatment effects or evidence that flagging improves outcomes. An assessment delay, a compulsory intervention and a brief voluntary interview would have different consequences. The discrimination score alone specifies none of them.
