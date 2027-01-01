# Can every visit favor therapy while persistent improvement favors control?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCARE_PATHS.md). Please use public evidence only.

Yes, even if we know which scores went together at any five of six visits. We constructed two synthetic versions of a caregiver trial. They agree on every reported arm mean and SD in Table 1 to the printed precision. They also agree on far more than the paper reports. In both versions a larger fraction of the treatment group halved their symptom score at every visit considered separately. The comparison reverses when we ask who did so at **all six visits**.

This is an identification result. We did not recover anyone’s records or establish a reversal in real participants.

## What actually happened in the trial?

The [eight-year paper](https://research.vu.nl/ws/portalfiles/portal/123467998/problem_solving_intervention_to_prevent_depression_in_non_professional_caregivers_a_randomized_controlled_trial_with_8_years_of_follow_up.pdf) followed a [depression prevention trial](https://pubmed.ncbi.nlm.nih.gov/25331992/) of 173 women caring for relatives. At eight years, 151 responded. Of those, 109 reported the death of the relative they had cared for. The study used multiple imputation, including one-year diagnostic status as a predictor. It reported lower current symptom scores after problem-solving training, including after adjustment for the relative’s death. It found no significant difference in diagnoses since year one. The authors themselves raised delayed onset and suggested survival analysis.

The report does not give joint episode counts for the two periods in our [previous audit](DURATION_RR.md). Its printed negative lower limits for the unadjusted, adjusted and death-adjusted odds ratios on p. 1006 also merit correction. For instance, exp(0.22 ± 1.96 × 0.39) gives approximately 0.58 to 2.68. The printed adjusted interval starts at −0.58. A sign error would leave the null inside that interval.

The [later review](https://doi.org/10.1002/wps.70065) estimated 50% symptom response from group summaries. We extend that question across visits. Neither paper claims to have measured this all-visit outcome. A lower score at six assessments also says nothing definite about intervening days.

## Two experiments with the same published constraints

Each example has 89 treatment and 84 control histories. The visits are immediately after treatment, months 1, 3 and 6, then years 1 and 8. A visit counts if twice its CES-D score is at most the individual baseline. The two versions within each row below preserve the full joint score distribution for baseline plus **any** indicated subset, separately in each arm.

| Information held fixed | Version A, all six | Version B, all six |
|---|---|---|
| Baseline plus any two visits | 15/89 vs 2/84 (+14.47 points) | 3/89 vs 10/84 (−8.53 points) |
| Baseline plus any five visits | 5/89 vs 3/84 (+2.05 points) | 3/89 vs 4/84 (−1.39 points) |

In the second row, the treatment response counts at individual visits are 43, 45, 46, 46, 48 and 50. Control counts are 19, 22, 24, 26, 21 and 44. All six differences favor treatment by at least 3.8 percentage points. Even knowing the full five-visit distributions would leave a possible swing of **3.44 percentage points** in the all-visit comparison.

The examples deliberately arrange extreme dependencies. We assume complete integer scores from 0 to 60, baseline at least 16, ordinary sample SDs and rounding to tenths. The real trial screened at 16 and used imputation. Its summaries need not arise from complete integer records. We do not fit its covariates, diagnostic histories, imputation model or attrition. These are possibility bounds, not estimates of plausibility or treatment recommendations.

## Why the second swing is sharp

Code each visit as success or failure. At fixed baseline, two six-bit histograms agreeing after deletion of any one visit have differences summing to zero across each neighboring pair of cells. Thus flipping one bit negates the difference. Starting at all-success, the same magnitude propagates to all 64 cells with alternating signs. Each unit of difference needs 32 people in each version, including 16 first-visit successes. Conversely, swapping the 32 even patterns for the 32 odd ones preserves every five-visit margin. Mapping each bit to a fixed low or high score per visit preserves the score margins too. The two-visit example uses three bits, each twice.

The arm sizes alone cap the change at two people per arm. For two units in control, take two blocks of 32 at baseline scores x and y, possibly equal. The other 20 must complete the published baseline mean 22.9 and SD 6.6. For each candidate total, the smallest residual sum of squares comes from equal scores and the largest from concentrating excess above 16 up to 60. Sixty candidate pairs survive these necessary bounds.

At least 16 people per block must then score at most floor(x/2) or floor(y/2) at the first visit. Relative to the lowest compatible mean 21.15, call the two positive deficits a and b. The remaining 52 must offset at least 16(a+b). By Cauchy–Schwarz, the sum of squared deviations is at least 16(a²+b²) + [16(a+b)]²/52. Across the candidate pairs the SD must be at least 7.3269, incompatible with the reported 7.2. One control and two treatment changes are attained above. Sharpness refers to the difference between compatible versions under these constraints, not to the first row or any fixed observed patient cohort.

[Python check](care_paths.py) uses Python 3.12, curl and PyMuPDF. It pins the public paper, constructs synthetic witnesses, tests every requested score margin and uses rational arithmetic for the control bound. [Lean check](CarePaths.lean) proves the mass bounds for alternating binary histograms. The reduction from equal margins to alternating differences and the moment argument are explained above, outside the Lean proof.

For this question a useful release would give all-visit responder counts by randomized arm, together with missing-visit patterns and the assumptions used for missing scores. No public patient histories are needed to report the counts.
