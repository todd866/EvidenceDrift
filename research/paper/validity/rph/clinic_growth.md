# Which IVF clinics benefit from counting births per transfer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fclinic_growth.md). Please use public evidence only.

Changing the denominator systematically changes which clinics look better. In the 2023 CDC tables for ages 38–40, 218 same-state pairs ranked in opposite directions by at least five percentage points on both measures. **In 169 of 218 pairs the clinic ahead per transfer had more intended retrievals in that age band.** We found little evidence that this advantage in reported performance translated into faster subsequent growth among patients under 35.

## Growth, specified before fetching volumes

The [plan](clinic_growth_plan.md) compares clinics within a state where one has a higher live birth rate per transfer (T) and the other per intended retrieval (R). Both own-egg rates must be positive. The [CDC guide](https://www.cdc.gov/art/success-rates/interpret.html) explains how one retrieval can lead to multiple transfers and why clinic populations matter. Counts measure activity, including repeat attempts, and cannot identify individual patients.

For under-35s, 936 pairs qualified in 2020. Follow-up volume was unavailable or nonpositive for R in 74 pairs and T in 55, including six missing both. The 813 complete pairs covered 276 clinics in 30 states. The geometric mean T/R volume ratio fell from 1.183 to 1.086. The mean absolute change was 14.9 fewer intended retrievals on the T side relative to R.

| Rankings | Volume window | Starting volumes | Pairs | Relative growth factor T/R | State bootstrap 95% interval |
|---|---|---|---:|---:|---:|
| 2020 | 2020–23 | All | 813 | 0.918 | 0.794–1.002 |
| 2020 | 2020–23 | Within factor 1.25 | 111 | 1.040 | 0.824–1.171 |
| 2020 | 2021–23 | All | 813 | 1.005 | 0.914–1.058 |
| 2021 | 2021–23 | All | 847 | 0.958 | 0.899–1.062 |

Each pair contributes one log ratio change. Exponentiating the mean gives 1 for equal proportional growth. The delayed start removes nearly all the observed difference. The older groups include some negative contrasts, particularly over 40, where only 5 of 82 complete primary-window pairs met the size restriction. See all 24 comparisons. These overlapping checks have no multiplicity correction.

## Existing size, explored after seeing growth

Dropping the follow-up requirement avoids selecting clinics that persist. Each cell gives the fraction where T had more intended retrievals, excluding equal volumes, among pairs with opposite rankings.

| Age | 2020 | 2021 | 2023 |
|---|---:|---:|---:|
| Under 35 | 57.0% | 57.2% | 52.5% |
| 35–37 | 68.6% | 68.1% | 63.7% |
| 38–40 | 69.7% | 68.6% | 69.6% |
| Over 40 | 79.5% | 69.0% | 69.1% |

At ages 38–40 with both gaps at least five points, T was larger in 99/116, 115/138 and 169/218 pairs respectively. The 2023 estimate was 77.5% (state bootstrap 66.0–85.4%). Full counts and sensitivity include ties and leave-one-state-out ranges. Comparisons reuse clinics and years. Large states contribute more pairs. Both scripts resample whole states 10,000 times and omit intervals below ten contributing states.

This comparison conditions on disagreement. Smaller denominators can yield more extreme observed rates. Case mix, patient selection before transfer and different numbers of transfers per retrieval could also generate the pattern. We cannot infer deliberate manipulation or a financial reward. Report labels lag treatment, and the growth comparison does not establish exposure to published rankings. A direct incentive test needs dated clinic advertising, referral or reimbursement rules and subsequent patient starts.

[Rank inputs](new_patient.py) use Q011 and Q019. [Count retrieval](clinic_growth_fetch.py) uses Q301 from CDC [2020](https://data.cdc.gov/d/4yy2-qa9v), [2021](https://data.cdc.gov/d/24w5-nppr) and [2023](https://data.cdc.gov/d/9tjt-seye). [Growth](clinic_growth.py) and [size](clinic_size.py) use pinned snapshots, state and clinic ID. Suppression and missing IDs never count as observed zero activity.

[How much of the ranking gap can be traced to reaching transfer?](clinic_path.md)
