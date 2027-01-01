# Does rounding explain progression-free survival past death in NHL-005?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNHLTIME.md). Please use public evidence only.

**Six records have a progression-free survival time longer than the recorded time to death. All six discrepancies fit rounding to the nearest tenth.** In the [public NHL-005 workbooks](https://doi.org/10.17632/3789kn3wds.2), the two-year survival comparison is insensitive to several timing checks. The more consequential uncertainty comes from two people whose follow-up ended early.

## Two clocks in one workbook

Under the [usual PFS definition](https://www.fda.gov/media/71195/download), progression or death ends progression-free survival, whichever occurs first. With a common start, a death therefore sets an upper limit. We interpret status 1 as an event and 0 as censoring. All 34 deaths have a PFS event. The six positive discrepancies are at most 0.035 workbook units.

* 88 of 89 PFS event times are exact multiples of 0.1. Only 6 of 385 censored PFS times are.
* 471 of 474 overall survival times are integer multiples of 1/356 within numerical tolerance. We searched integer denominators from 300 through 380. This pattern warrants checking the conversion against source dates. It cannot establish which formula was used.
* The [registry](https://clinicaltrials.gov/study/NCT03213977) specifies months from enrolment and a two-year endpoint. The workbook headings give no unit. Both time columns end below 8.2. Literal months would leave nobody observed at 24 months. We use years as an explicit working assumption, with the arm names as deposited. The registry brief title says EDOCH while its intervention field says EPOCH.

## What changes the comparison?

With 237 people per arm the two-year Kaplan–Meier estimates are **84.37% for R-CEOP90 and 82.28% for R-DA-EDOCH**. The difference is +2.10 percentage points (approximate 95% interval −4.61 to +8.81). Estimates use independent arms, Greenwood variances, a normal interval on the difference and non-informative censoring within arm.

Capping PFS at overall survival, moving PFS events earlier or later by 0.05 with that cap, or rescaling both arms from a hypothetical 356-day year to 365.25 days leaves the estimates unchanged to two decimal places. These are separate stress tests. No dates were recovered.

Two R-CEOP90 participants and no comparison participants were censored before two years. Assigning their unknown two-year statuses gives the following sensitivity analysis. Each row treats that completion as known, so the intervals do not include uncertainty over which completion is correct.

| Of the two, still progression-free | Difference in percentage points | Lower end of 95% interval |
|---|---:|---:|
| Neither | +1.27 | −5.51 |
| One | +1.69 | −5.05 |
| Both | +2.11 | −4.60 |

A five-point non-inferiority margin would separate these scenarios. We chose that illustration after seeing the interval. **We could not verify a prespecified margin or analysis plan from the registry and deposit.** The deposit’s non-inferiority claim remains unverified here. A positive point estimate cannot establish equivalence.

## Put the toxicity records back

Of the 237 people per arm, **79–80 versus 41** were progression-free at two years with no listed grade 3–4 toxicity, allowing either outcome for the one early censor meeting that toxicity condition. The separate totals alone allow 51–90 versus 12–54 by intersection bounds. Linking the records resolves the ordering. The range covers missing status only, without sampling uncertainty. Like our [complete response analysis](NHL005.md), this is an exploratory joint outcome with no time stamps for toxicity. It cannot establish a two-year toxicity-free trajectory.

[Aggregate checker](nhltime.py) using the [shared reader](nhl005.py), clinical workbook first, adverse events second. Source credit to Ji and Zhao, NHL-005 Trial Data v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We linked and transformed the data for this analysis. No participant records are included.
