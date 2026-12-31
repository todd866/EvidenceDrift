# Which clinic would the model pick?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fclinic_learning.md). Please use public evidence only.

Two ridge regressions saw the same four numbers for each clinic. One learned to predict live births per transfer. The other learned the proportion of new patients having a live birth after one intended retrieval. Their choices differed in **757 of 2,987** same-state comparisons for patients under 35. Each model predicted its own target more accurately and picked clinics with higher observed rates on that target.

| 2023 outcome | Transfer model RMSE | New-patient model RMSE | New-patient choice minus transfer choice, all pairs | Where choices differed |
|---|---:|---:|---:|---:|
| Per transfer | 8.15 | 10.34 | −1.05 (−1.59 to −0.82) | −4.16 |
| New patients, one intended retrieval | 11.52 | 8.50 | +1.93 (+1.26 to +2.17) | +7.62 |
| New patients, all intended retrievals | 13.79 | 10.25 | +1.44 (+0.91 to +1.66) | +5.66 |

All values are percentage points. Root mean squared error (RMSE) weights each of 338 test clinics equally. The choice analysis weights each eligible pair equally, including agreement as zero difference and splitting tied choices equally. Parentheses show 95% percentile limits from 10,000 resamples of the 39 state blocks containing pairs, conditional on the fitted scores. They do not cover retraining or all sources of uncertainty.

The same comparison with extremely randomised trees gave −0.95, +1.92 and +1.49 points respectively. Simply carrying the corresponding past rate forward gave −1.25, +2.10 and +1.47. Much of the contrast already exists in the measures. It does not require sophisticated learning.

## Hold the outcome fixed

In an [exploratory benchmark](clinic_benchmark.py), evaluate the new-patient ridge model against the prior new-patient rate, using the same first-retrieval outcome for both scoring and selection. Prediction error fell from 9.07 to 8.50 points. The ridge picks averaged **0.089 points lower** across all pairs (state resampling limits −0.222 to −0.003), and 1.13 points lower in 237 strict disagreements. This small difference appeared after examining the main results. The same comparison had positive point estimates at ages 38–40 and over 40. It does not establish a general penalty for better prediction.

## Design and scope

The [analysis plan](clinic_learning_plan.md) preceded collection of the training features and model fitting. The [earlier comparison](new_patient.md) had already used the evaluation outcomes. This is retrospective validation in later releases and held-out states, not a blinded prospective evaluation.

* Fit from [2020](https://data.cdc.gov/d/3x54-3thk) to [2021](https://data.cdc.gov/d/ey8b-ejrf). Predict [2023](https://data.cdc.gov/d/cchw-gdwa) from [2022](https://data.cdc.gov/d/6b72-bttu). For every test state exclude that state and matching test clinic IDs from the 318 eligible under-35 training clinics. Standardise on each training fold. Fit ridge with penalty 10 and separately 100 extremely randomised trees with minimum leaf size eight.
* Require four positive public decimal rates in both releases of each transition. Inputs are own-egg, unfiltered Q011, Q019, Q025 and Q027, within age band. No location or identity features. Outcomes Q019 and Q025 are training labels. Q027 is a secondary evaluation outcome. Model fitting never sees the test outcomes, but eligibility requires complete outcomes.
* Other ages do not show a uniform advantage. At ages 38–40, the ridge difference on new patients after one retrieval was +0.30 points (−0.37 to +0.90), and after all retrievals it was −1.02 (−1.80 to +0.53). See all 36 aggregate rows.
* The [CDC cautions against interpreting clinic comparisons as quality differences](https://www.cdc.gov/art/success-rates/interpret.html). Case mix, prior selection, access and repeat transfers matter. Neither model estimates an individual's outcome under referral to another clinic. The release sequence does not establish what information was available when a patient picked a clinic.

[Collector](new_patient_fetch.py) · [analysis](clinic_learning.py) · [tests](test_clinic_learning.py) · [Lean](ClinicLearning.lean)

The proof verifies the pairwise scoring identity and the possibility of opposite preferences. The observed frequencies and fitted scores are empirical results. The analysis used scikit-learn 1.10.0 and NumPy 2.5.5. Only aggregate summaries are stored here.

[Fixed-target comparison across two releases](rank_loss.md) separates changes in rate accuracy from changes in decisions.
