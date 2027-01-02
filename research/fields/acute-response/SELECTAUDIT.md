# Four missed cancers or six?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSELECTAUDIT.md). Please use public evidence only.

[Maggi et al.](https://doi.org/10.3390/cancers13092047) simulated seven prostate biopsy strategies in 310 men. Table 3 gives strategy 7 **58 significant cancers detected and six missed out of 62**. The results and discussion also give six missed and 6.5%. A [2025 review](https://doi.org/10.1016/j.euros.2025.03.006) repeats the incompatible fraction and percentage in Table 2, reference 57, and in the prose.

Six out of 62 is 9.7%. Four out of 62 is 6.5%. There is enough joint information to check which count fits.

## Reconstruct the missing cell

Strategy 7 selects men if either SelectMDx is positive or MRI is PI-RADS 4–5. Among the 62 significant cancers, the urine test selects 54, MRI selects 38, and requiring both selects 34. These are strategies 1, 3 and 5 in the same table.

| Among significant cancers | MRI 4–5 | MRI 1–3 | Total |
|---|---:|---:|---:|
| SelectMDx positive | 34 | 20 | 54 |
| SelectMDx negative | 4 | **4** | 8 |
| Total | 38 | 24 | 62 |

The union contains 54 + 38 − 34 = 58. Four missed is forced if these counts and rule definitions hold. Patient records were unavailable. Another cell in the same table reports 116 missed cancers out of 104 for strategy 5. Its 48 detected imply 56 missed. The printed 53.9% is close to 56/104, which rounds to 53.8% at one decimal.

## What happens when a downstream system trusts the numerator?

Compare all seven strategies with biopsy-all and biopsy-none. At decision threshold p, rank by significant cancers selected minus p times biopsies performed. This is standard net benefit multiplied by the common positive factor 310 × (1 − p). The comparison ignores differences in testing costs and uses the study’s observed diagnoses. It is our sensitivity analysis, not a claim about decisions made by the review authors.

| Reading of strategy 7 | Significant cancers selected | Biopsies | Best strategy at 15% |
|---|---:|---:|---|
| Reconstructed from overlapping tests | 58 | 168 | 7, either positive at MRI 4–5 |
| Take six missed literally | 56 | 168 | 4, both positive at MRI 3–5 |

At 15% the first row gives strategy 7 a scaled score of 32.8 versus 32.5 for strategy 4. The difference is small. The second row is deliberately inconsistent with the other results. It tests the effect of extracting the fraction in isolation.

[Lean](SelectAudit.lean) verifies that 58 detections make strategy 7 the unique winner for rational thresholds strictly between 1/9 and 2/13. With 56 detections it is always beaten by strategy 4 or 6. The proof takes the published inputs as premises. It does not rank policies for other cohorts.

## Checks that passed

In [Hendriks et al.](https://doi.org/10.1038/s41391-021-00367-8), 165 + 174 − 159 = 180 significant cancers detected by either test. The review correctly reports 24 and three missed out of 183 for the corresponding intersection and union. Its Rajendran row also correctly converts the missed counts to fractions of recorded significant cancers, 33/623 and 61/623. The [Rajendran audit](DECISIONCURVE.md) concerns a different calculation.

[Replay](selectaudit.py) checks three archived articles and reconstructs the test overlaps and rankings. Lean version 4.36.0 checked the three theorems. The public evidence establishes a reporting inconsistency that travelled into a review. It does not establish clinical harm or intent.
