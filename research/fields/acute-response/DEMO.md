# Does the strength-training result survive the shared control?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDEMO.md). Please use public evidence only.

Yes, as a sensitivity analysis of the reported absence scores. The estimated magnitude depends on the weight assigned to the most variable arm. A separate reporting error affects the direction printed for aerobic exercise and depressive symptoms.

## One result appears under two outcomes

[Review section 2.10.2](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=29) prints −0.06 [−0.36, +0.24] twice, once for absence and again for depression. [Analysis 16.1](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=181) and [Analysis 16.3](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=182) show different results. The [reconstruction](demo.py) from printed arm summaries gives the following standardised mean differences for aerobic exercise versus relaxation or stretching.

| Outcome | Refit | 95% interval |
|---|---:|---:|
| Sickness absence | −0.058 | −0.360 to +0.244 |
| Depressive symptoms | +0.179 | −0.124 to +0.481 |

Both intervals include zero. A narrative extraction would assign the wrong estimate and direction to symptoms. The qualitative statement of no statistically detectable difference survives.

## The shared control changes the standardiser

[DEMO Table 3 and footnotes](https://www.academia.edu/24098685/The_DEMO_Trial_A_Randomized_Parallel_Group_Observer_Blinded_Clinical_Trial_of_Strength_Versus_Aerobic_Versus_Relaxation_Training_for_Patients_With_Mild_to_Moderate_Depression) give 46 strength, 46 aerobic and 37 relaxation participants available at 12 months. The percentage of the last ten working days missed averaged 1.4 (SD 4.4) on strength and 14.5 (SD 20.7) on relaxation. The [trial's repeated-measures analysis](https://pubmed.ncbi.nlm.nih.gov/19573478/) estimated a difference in change of −12.1 percentage points [−21.1, −3.1]. The primary depression endpoint did not show a significant benefit. The authors explicitly caution about the secondary outcome.

Cochrane enters 19 relaxation participants in each comparison, consistent with an approximate split of the shared group. The [Cochrane Handbook, chapter 23](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) describes this approach. We have no extraction notes establishing the rationale. In an isolated strength-versus-relaxation analysis there is no second use of the controls.

| Control count | Pooled SD in percentage points | Hedges g | Conventional 95% interval |
|---|---:|---:|---:|
| 19 as in review | 11.67 | −1.109 | −1.678 to −0.539 |
| 37 available at follow-up | 14.18 | −0.915 | −1.371 to −0.459 |

The 19-control magnitude is 21.2% larger than the 37-control magnitude. The raw endpoint gap stays 13.1 percentage points. Halving the weight on the more variable group reduces the pooled SD. [Lean](Demo.lean) verifies that inequality for these weights whenever control variance exceeds treatment variance. The 37-person sensitivity assumes the available sample is the endpoint sample. Table 3 also lists unemployment in 15 strength and seven relaxation participants. Without individual records we cannot establish who supplied usable absence scores. Neither calculation replaces the original longitudinal analysis.

## A discrepancy with no impact on this contrast

[DEMO-II](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485141/) reports post-treatment attendance of 84.8% and 84.6% over ten working days. Their complements give 1.52 and 1.54 days, SDs 2.85 and 2.60. Review Analysis 16.1 gives 25.22 and 25.24 with those same SDs. Both means exceed the ten-day window by construction if read as literal missed days. The origin of the common 23.70-day offset is unresolved. Subtracting it leaves the standardised effect and its interval unchanged to numerical precision. Those absolute means should not be reused as actual sick days.

Pending independent review. [Exercise arm audit](KALDO.md).

[How often does the prose match the forest plots?](REVIEW_SCAN.md)
