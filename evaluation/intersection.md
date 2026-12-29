# Two subgroup results cannot tell us what happened at their intersection

[EMPA-KIDNEY, Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7614055.1/EMS156034-f002.jpg) reports fewer primary events per participant on treatment in each of these comparisons. What about someone who has diabetes **and** an eGFR below 30?

| Primary events / participants | Empagliflozin | Placebo |
|---|---:|---:|
| Overall | 432 / 3,304 | 558 / 3,305 |
| Diabetes present | 218 / 1,525 | 306 / 1,515 |
| eGFR below 30 | 247 / 1,131 | 317 / 1,151 |

Here are two **constructed** completions of those six fractions. For this illustration fix the number with both characteristics at 500 per arm. This is an assumption, not a reported size. Every denominator is identical across the two completions.

| Arm and completion | Both | Diabetes only | eGFR below 30 only | Neither |
|---|---:|---:|---:|---:|
| Treatment A | 109 / 500 | 109 / 1,025 | 138 / 631 | 76 / 1,148 |
| Treatment B | 111 / 500 | 107 / 1,025 | 136 / 631 | 78 / 1,148 |
| Same placebo in both | 110 / 500 | 196 / 1,015 | 207 / 651 | 45 / 1,139 |

Add the first two columns to recover diabetes, the first and third to recover low eGFR, and all four to recover the total. The change **(+2, −2, −2, +2)** disappears from all three sums. Yet the subgroup difference goes from −0.2 to +0.2 percentage points. A system trained to predict the published totals can score perfectly in both worlds.

[Follow-up in eight datasets](profiles.md) uses the recorded subgroup sizes in both arms.

## How much room is left?

Among t people with an event, let a have diabetes and b have low eGFR. The number with both lies between max(0, a+b−t) and min(a,b). Apply the same calculation among people without events. If the subgroup has size k, the two overlap counts must sum to k. Each admissible pair constructs a full table, so these bounds are sharp relative to the stated inputs.

* At k = 500 the treated group admits 33–218 events and placebo admits 65–306. The full crude difference ranges from −54.6 to +30.6 percentage points. The extremes describe missing information. They are not plausible-effect estimates.
* Allow k to vary while keeping it equal in both arms. **Exactly 66 through 1,051**, inclusive, permit both strict directions. That is 986 integer sizes. There is no claim that those sizes are equally likely.
* Measuring only the overlap size still leaves the event split unresolved. Publishing the two event numerators and denominators at the intersection would settle this particular descriptive contrast.

This calculation deliberately uses only the six fractions above. Event times, censoring, hazard ratios, covariates and any further subgroup evidence are outside the calculation. A difference in crude proportions is neither a treatment rule nor evidence of an interaction. For the time-to-event question one would need the corresponding follow-up information or a suitable trial analysis. The [original trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614055/) estimated an overall treatment effect. This example concerns the limits of carrying that evidence into a narrower question.

[`exact500`](../lean/Appraisal.lean#L55) · [`exactlyWhen`](../lean/Appraisal.lean#L65) · [Witness tables](intersection.py) · [Exhaustive small-table tests](../tests/test_kidney_answers.py) · [Where an appraisal needed finer subgroups](appraisal.md)
