# Which IVF clinics look successful depends on what gets counted

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fclinic_order.md). Please use public evidence only.

In the CDC's 2023 release, 95 clinics were above the 75th percentile for live births per transfer among patients under 35 using their own eggs. Only **45 of those 95** also cleared the 75th percentile per intended retrieval. A hypothetical purchaser selecting the top quarter would change about half its list without changing a single outcome.

The [CDC interpretation guide](https://www.cdc.gov/art/success-rates/interpret.html) cautions against inferring clinic quality from such comparisons. These are cumulative measures that include transfers within one year after retrieval. Unlike the [Swedish first-transfer comparison](sbu_pairs.md), multiple transfers can contribute to a single intended retrieval. Reporting years are data release labels here, not necessarily treatment years.

## How often does a pair switch order?

For each age band, compare every pair with positive published percentages on both axes. A reversal means one clinic is ahead per transfer and the other per intended retrieval. Exclude ties on either axis. For the last column require at least five percentage points of separation on **both** axes before counting eligible and reversed pairs.

| Age | 2023 clinics with both rates / listed | 2023 reversals / ordered pairs | 2022 reversal rate | 2023 large reversals / eligible |
|---|---:|---:|---:|---:|
| Under 35 | 379/461 | 22,095/71,234 (31.0%) | 27.6% | 8,040/39,940 |
| 35–37 | 325/461 | 15,835/52,195 (30.3%) | 29.8% | 5,258/28,497 |
| 38–40 | 282/461 | 11,608/39,308 (29.5%) | 26.4% | 3,300/19,805 |
| Over 40 | 148/461 | 2,782/10,751 (25.9%) | 23.8% | 305/3,696 |

Within the under-35 male-factor filter, the corresponding 2023 count was 9,277/30,193 (30.7%). For diminished ovarian reserve it was 993/3,116 (31.9%). Diagnosis filters can overlap and do not balance patient complexity. Rates are rounded and small cells often masked. Coverage is especially limited over 40. Counting displayed zeros as rates changes the over-40 2023 fraction to 2,782/11,047. The other three 2023 fractions stay unchanged.

## Do the same large reversals recur?

Match clinic IDs within state across the two releases. Require the same clinic to lead on the same measure both years and gaps of at least five points on both measures in both years.

| Age | Matched clinics | Persistent large reversals | Expected with identities shuffled within states |
|---|---:|---:|---:|
| Under 35 | 347 | 1,767 | 565 |
| 35–37 | 297 | 1,171 | 403 |
| 38–40 | 243 | 477 | 160 |
| Over 40 | 119 | 47 | 15 |

The [shuffle comparison](clinic_shuffle.py) was added after the initial counts. It preserves each year's joint distribution of the two rates within each state. For every ordered state pair multiply the two years' directed reversal counts and divide by the number of possible directed clinic pairs, excluding self-pairs. Sum to obtain the exact expectation. [Tests](test_clinic_order.py) check this against explicit permutations. This is a descriptive benchmark. Pairs share clinics and cannot be treated as independent observations. Clinic IDs may persist through reorganisations.

## What can explain a reversal?

When the birth count is shared, the rate per intended retrieval equals the rate per transfer times transfers per intended retrieval. [Lean](ClinicOrder.lean) proves that in this case the clinic leading only per intended retrieval must have more transfers per intended retrieval. That quantity combines failure to reach transfer with repeated attempts. Across 5,569 eligible clinic-age-filter-year cells with all three measures, none ruled out the identity allowing rounding to tenths. This is compatibility, not proof of matched individuals or counts.

A funding rule based on one rate could reward a different set of providers from a rule based on the other. The calculation does not establish any actual payment rule, intentional selection, differences in care quality or effects on patients. To test incentives, link dated changes in payment or reporting rules to changes in intake, cancellations, transfer multiplicity and cumulative outcomes, with unaffected clinics as controls.

[Plan](clinic_order_plan.md) · [CDC 2023](https://data.cdc.gov/d/cchw-gdwa) · [CDC 2022](https://data.cdc.gov/d/6b72-bttu) · [collector](clinic_order_fetch.py) · [analysis](clinic_order.py) · aggregate results

The collector requests Q011, Q019 and Q023. The analysis excludes national row 9999 and uses displayed decimals because the 2022 numeric field also assigns zeros to masked cells. No masked counts are reconstructed. In the aggregate file F009 is unfiltered, F001–F008 are tubal, uterine, ovulatory, diminished reserve, endometriosis, male, recurrent loss and unexplained factors respectively. Gap is in tenths of a point. Zero=1 includes displayed zeros. Top counts use strict exceedance of the interpolated 75th percentile. Persistence fields on 2022 rows are unused.

[Which ranking predicts outcomes for new patients?](new_patient.md) follows disagreements into the next release.
