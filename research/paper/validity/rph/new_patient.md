# A ranking that predicts transfers can mislead about new patients

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fnew_patient.md). Please use public evidence only.

Among 851 same-state clinic pairs where the 2022 measures disagreed, the clinic with the higher live-birth rate per transfer went on to lead on that measure 567 times. But for patients with no prior ART after one intended egg retrieval, the other clinic led 603 times. The apparent winner depends on what outcome the ranking system is asked to predict.

This is a retrospective test of published clinic rates for patients under 35 using their own eggs. It does not estimate what would happen if a patient switched clinics. [CDC](https://www.cdc.gov/art/success-rates/interpret.html) cautions that patient populations and treatment methods differ. Rates can reflect access, referral, multiple attempts, case mix, sampling variation and selection. Releases are labelled by year, with cumulative reporting including transfers within a year of retrieval. The earlier data may not have been available when patients chose clinics.

## Keep the pairs fixed and change the target

Compare the 2023 rates of the clinic favoured by 2022 live births per intended retrieval minus the clinic favoured by 2022 live births per transfer. Positive values favour the first ordering. The same 273 clinics in 31 state blocks contribute to all three rows. Counts are pairs, not patients.

| 2023 target | First ahead | Tied | Second ahead | Mean gap in points | State bootstrap 95% limits |
|---|---:|---:|---:|---:|---:|
| New patients after one intended retrieval | 603 | 3 | 245 | +6.90 | +3.78 to +8.09 |
| New patients after all intended retrievals | 554 | 1 | 296 | +4.34 | +2.06 to +5.38 |
| Per transfer, all patients | 281 | 3 | 567 | −5.45 | −7.49 to −4.28 |

The [plan](new_patient_plan.md) designated the first row as primary before fetching outcomes. The common-pair comparison was added afterwards. Without requiring all targets, the first two rows are unchanged and the third has 876 pairs and a −5.70 point gap. The last row changes the patient population as well as the denominator.

Of the 974 initially discordant pairs across 295 clinics, 123 lacked a usable primary comparison. Omitting one contributing state at a time leaves the observed primary gap between +5.76 and +7.26 points. Requiring at least five points of disagreement on both prior measures leaves 223 observed pairs and a +12.29 point gap. Across states as well as within them, the primary gap is +7.74 points across 17,321 observed pairs. Using 2021 to order the clinics instead gives +6.04 points over 722 same-state pairs for the same 2023 target. This last check reuses the outcome year.

## What can the missing comparisons change?

Assign a single unknown rate between 0% and 100% to each clinic with a missing target, shared across every pair in which it appears. In the sum of gaps the coefficient of each clinic is its number of appearances on the first side minus its appearances on the second side. For the minimum set unknown rates with positive coefficients to zero and those with negative coefficients to 100%. Reverse this for the maximum. This yields sharp bounds for each displayed-rate contrast under that completion model.

| Target | Possible mean gap over all 974 pairs |
|---|---:|
| One intended retrieval | +1.00 to +12.09 points |
| All intended retrievals | −1.57 to +9.52 points |
| Per transfer | −9.65 to −1.03 points |

Bounds use all available observations for each target. Only the middle contrast can change sign. These are arithmetic limits, not sampling intervals. Some missing clinics may no longer operate or have no eligible patients, in which case a completed rate is hypothetical. Neither this calculation nor the bootstrap covers selection into the original reporting sample.

## What survives into an automated decision?

Store the target population, starting point, unit and follow-up with the prediction. Evaluate a ranking against the outcome the decision is meant to improve. On this selected set of disagreements, validation against the next transfer rate would favour the opposite ranking from validation against first-retrieval success for new patients. Neither comparison identifies a causal referral policy.

[CDC 2021](https://data.cdc.gov/d/ey8b-ejrf) · [2022](https://data.cdc.gov/d/6b72-bttu) · [2023](https://data.cdc.gov/d/cchw-gdwa) · [prior data rules](clinic_order.md) · [collector](new_patient_fetch.py) · [analysis](new_patient.py) · 192 aggregate comparisons · [completion bounds](patient_bounds.py) · [tests](test_new_patient.py)

Q025 and Q027 are the new-patient measures, Q019 is per transfer and Q011 per intended retrieval. Local=1 requires a common state. Gap is in tenths of a point. Zero=1 admits displayed decimal zeros. The primary comparison requires positive decimals. Pairs receive equal weight, so frequently discordant clinics have more influence. Percentile limits resample entire contributing states 10,000 times with replacement, retaining all their observed pairs. This is a stability check under state resampling, not a patient-level trial. [Lean](NewPatient.lean) checks the additive tipping criterion. The tighter clinic-level bounds are implemented in Python and tested against enumeration.

[Training on the two outcomes](clinic_learning.md) compares fitted models in held-out states and later releases.
