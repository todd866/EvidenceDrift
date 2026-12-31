# What does a rising remission rate reward?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Frecorded%2FREADME.md). Please use public evidence only.

A patient may recover and stop attending, deteriorate and lose access, or return because the service actively seeks them out. Each history generates different records. A service can influence both the patient's condition and which measurements become available. A performance label combines those processes before an AI ever sees it.

## What the executable measure rewards

The [2026 CMS159v14 logic](https://ecqi.healthit.gov/sites/default/files/ecqm/measures/CMS159-v14.0.000-QDM.html) selects the latest eligible assessment in a window of 60 days either side of the first index anniversary and tests its result against 5. Hold eligibility and exclusions fixed. Consider a patient scoring 4 just before the anniversary who would score 8 a month later. Recording both loses numerator credit. Recording only the first earns it. For 8 then 4, the direction reverses. Follow-up can reveal deterioration or recovery.

[Window.lean](Window.lean) checks the first contrast for every pair across the cutoff, the arithmetic for a subgroup initially below threshold, and conditions for opposite full-cohort rankings under missing observations. This models two distinct in-window dates with valid scores. It is no implementation of the full CMS specification. The mechanism requires no misreporting. It establishes neither strategic scheduling nor financial effects. The measure rewards documented attainment and does not instruct clinicians to stop care.

## A separate empirical check in Minnesota

[MN Community Measurement, 2023 summary, Rates Over Time pp. 9–10](https://mncmsecure.org/website/Reports/Community%20Reports/Summary%20Report/2023MY_Summary%20Report_QDC.pdf#page=9) reports both follow-up F and documented remission R. The [earlier Minnesota methods, p. 59](https://mncmsecure.org/website/Reports/Community%20Reports/Disparities%20by%20Insurance%20Type/2021-MY-Disparities-by-Insurance-Type.pdf#page=59) describe the common eligibility process. R/F estimates the fraction below threshold among those measured only if denominators and weights match and remission requires follow-up. Exact 2022–23 linked counts and matching weights were not verified. The ratio of printed rates remains calculable. Do not assume Minnesota used the later federal specification.

| 2022 to 2023 | F (%) | R (%) | 100 R/F (%) | Ratio change, percentage points allowing for rounding |
|---|---|---|---|---|
| Adult 12 months | 44.4 → 49.7 | 10.1 → 11.0 | 22.75 → 22.13 | −0.876 to −0.354 |
| Youth 12 months | 38.9 → 41.9 | 6.9 → 7.3 | 17.74 → 17.42 | −0.607 to −0.024 |
| Adult 6 months | 47.3 → 51.1 | 10.1 → 10.3 | 21.35 → 20.16 | −1.442 to −0.951 |
| Youth 6 months | 45.4 → 45.7 | 7.0 → 7.5 | 15.42 → 16.41 | +0.747 to +1.247 |

The report also uses 49.8 in later adult comparisons. Substituting 49.8 for 49.7 lowers the final adult ratio further. [Exact arithmetic](rates.py) uses the time series throughout. Among 16 adjacent annual comparisons across both ages and intervals in 2019–23, five give opposite signs, seven concordant and four unresolved allowing ±0.05 percentage points per printed rate. These are related comparisons, including pandemic years. Rounding bounds are not confidence intervals.

The six-month youth result shows why a reversal cannot simply be presumed. Nor does a falling ratio establish worse care. A service that reaches previously unobserved patients with persistent symptoms could improve care and produce precisely that pattern. Both statistics leave function, agency and sustained recovery unresolved.

## Audit before delegation

A reporting tool can reproduce numerator credit. A system evaluated on that credit alone could benefit from learning who will be measured or when to cease measurement. Test this with identical symptom histories under different schedules. Keep missing outcomes distinct from observed scores above threshold. For comparisons of care, obtain independently scheduled follow-up including people who leave, preserve the reasons for departure, and assess function and patient goals separately. Compare changes under a fixed schedule with changes under usual recording. These checks would address ascertainment. They still require a separate argument for what a person regards as recovery.

[Check the conflicting statewide comparisons in the 2022 disparities report](COLUMNS.md).
