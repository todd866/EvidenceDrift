# Did the better forecast pick the better therapy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERCHOICE.md). Please use public evidence only.

**Follow-up.** [Shuffling therapy labels](BOULDERNULL.md) produced a count at least as high as 66 in about one-third of replays.

In an exploratory replay of a [randomized depression trial](https://doi.org/10.1111/bjc.12347), the model with the lowest average prediction error picked therapies with a worse estimated average depression score than the model with the highest error. **Whether either rule improved on assigning everyone to bouldering psychotherapy depended on how we evaluated it.** The data do not establish a benefit from personalizing treatment.

## Separate two questions

* Forecasting asks how accurately we predicted the ten-week interviewer-rated depression score (MADRS) under the treatment actually assigned.
* Choosing asks what the average score might have been if people received the therapy the model predicted would give them the lower score. We observe only one outcome per person. The second question requires an estimator.

Using the [public trial file](https://doi.org/10.5281/zenodo.5645184), we compared group CBT with bouldering psychotherapy (BPT). Each model used only pretreatment inputs to choose. Separate regressions in each arm used baseline MADRS and PHQ-9 totals. Three extensions also used the 19 baseline items divided by their scale maxima, after removing linear associations with the totals in training. The penalty shrinks these extra coefficients toward zero. Smaller penalties give symptom profiles more influence.

## Results on held-out participants

Lower is better in all three numeric columns. Prediction error is in squared points. Both estimates of the choice rule are in MADRS points.

| Rule | Mean squared prediction error | Adjusted estimate | Mean among matches |
|---|---:|---:|---:|
| Totals alone | 88.41 | 15.51 | 15.76 |
| Items, penalty 1 | 96.20 | 14.86 | 15.39 |
| Items, penalty 10 | 88.04 | 15.12 | 15.54 |
| Items, penalty 100 | 88.08 | 15.39 | 15.65 |
| Everyone BPT | — | 15.21 | 15.17 |
| Everyone CBT | — | 18.00 | 17.99 |

Across 100 five-fold partitions, penalty 10 had lower prediction error yet a higher adjusted outcome than penalty 1 in 66 partitions. These partitions reuse the same trial. They quantify sensitivity to splitting the data, not 100 independent experiments. The penalty 1 rule chose CBT in 20 to 80 of the 100 partitions for **48 of 156 people**. Their recommendation depended heavily on who else trained the model.

The apparent 0.34-point advantage of penalty 1 over always BPT becomes a 0.22-point disadvantage using the mean among matches. The rule selected for forecast accuracy would also depend on the sample. The observed error difference between penalties 10 and 100 is just 0.05 squared points before rounding the entries.

## How we scored the rules

All 156 participants had baseline data and 140 had complete outcomes. For seeds 0–99 we partitioned the full cohort, fit on observed outcomes outside each fold and scored the held-out records. For a recommendation r, the adjusted score starts with the totals-only prediction for r. When the random assignment matches r, add twice the difference between the observed outcome and the totals-only prediction for that assignment. All rules use the same adjustment model. The simpler estimate just averages outcomes among matches.

The factor two assumes equal odds between the two arms. The actual three-arm trial balanced by site, wave, sex and severity using minimization. We cannot replay the exact allocation probabilities from this file. Missing outcomes, unequal match counts, shared therapy groups and small training sets can all affect these estimates. Individual-level splits do not isolate sites or groups. Neither method observes each person's alternative outcome.

## What the missing outcomes can change

Keep the fitted recommendations fixed and give each missing participant one possible MADRS value from 0 to 60, shared across all rules and all partitions. For each paired comparison, average that person's score coefficient over partitions before choosing its most favourable or adverse endpoint. The resulting full-cohort adjusted differences versus always BPT range from **−1.43 to +1.34** points for penalty 1 and **−0.95 to +0.83** for penalty 10. These are bounds on the estimator with fixed fits. They omit sampling uncertainty.

The [earlier forecast](BOULDERFORECAST.md) used treatment-end information to predict one-year symptoms. This analysis moves the decision back to baseline and changes the target to the ten-week total. The two analyses cannot be read as a test of the same model. The [replay code](boulderchoice.py) checks the source hash and fixed-arm estimates and emits aggregates only.
