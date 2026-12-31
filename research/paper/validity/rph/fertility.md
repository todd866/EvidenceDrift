# Which way did the comparison run?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ffertility.md). Please use public evidence only.

The [2025 frozen embryo transfer review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12488206/) concludes that vaginal suppositories alone may be promising for live birth. Its Figure 3 caption says odds ratios below one favour the row. The vaginal-only row against intramuscular (IM) progesterone is 0.526 and against combined treatment is 0.474. The Results explicitly favour vaginal treatment alone.

The [three-arm trial, reference 33](https://pubmed.ncbi.nlm.nih.gov/33992421/) reports the opposite ordering for 1,060 completed transfers. Live birth was 27% with vaginal treatment alone, 44% with IM and 46% with both. The odds ratios calculated from these rounded rates are approximately 0.47 and 0.43 for vaginal relative to the alternatives. Those ratios below one favour the alternatives. A network can differ from a single trial, so this discrepancy alone cannot diagnose an inversion. The following checks narrow the possibilities.

## One connection, two endpoints

The IM plus hCG node connects only to IM in Figures 2b and 2c. [Trial 22, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801214/#T3) supplies the comparison. Both arms received additional background treatment, including dydrogesterone. For a two-arm leaf attached to an unconstrained consistency model with independent trial contrasts and fixed variances, the fitted contrast equals the input. Changing a positive weight alone cannot move its centre. [Lean](Fertility.lean) checks the discrete weighted-loss argument.

| Endpoint | With hCG | Control | Source odds ratio | Reciprocal | Review, lower triangle | With denominators exchanged |
|---|---:|---:|---:|---:|---:|---:|
| Live birth | 69/124 | 70/121 | 0.914 | 1.094 | 1.024 | 1.024 |
| Clinical pregnancy | 82/124 | 89/121 | 0.702 | 1.425 | 0.827 | 0.827 |

The last column divides the treatment event count by 121 and the control count by 124 before computing the treatment-to-control odds ratio. Lean verifies the matches and both failures with the published denominators, allowing three-decimal rounding. The reciprocal of the altered live-birth contrast also matches the upper triangle's 0.977. This is a diagnostic reconstruction. Exchanging numerators and reversing direction gives the same numbers. Original extraction records are needed to distinguish these and other explanations, including different analysis populations. Neither hCG comparison establishes a benefit.

A separate check uses [trial 47](https://pubmed.ncbi.nlm.nih.gov/27761732/). Clinical pregnancy was 17% with oral dydrogesterone plus hCG and 25% with oral dydrogesterone plus GnRH agonist. The row-to-column odds ratio from the percentages is 0.614. Figure 4 prints 0.614 but its caption favours the row, the lower-rate arm. This comparison was not statistically significant. It concerns clinical pregnancy, not live birth.

## From 107 contrasts back to the ranks

[Replay](fertility.py) checks the source PDF digest and extracts the two triangles from each of Figures 3 and 4 by text coordinates. The diagonal defines the protocol order. The review does not supply all trial-level event counts in its characteristics table. This reproduces the league tables' implications without refitting the ten trials.

For each endpoint use IM as the anchor. Infer contrast variances from the log confidence widths divided by 3.92, squared. Recover covariances by halving the sum of the two anchor variances minus the variance of their difference. Draw 262,144 scrambled Sobol normal samples with seed 17. Orient effects according to the captions. Estimate first-place frequency and compute SUCRA separately as mean pairwise win probability under the same normal approximation.

| Endpoint | Table 2 leader | Printed “SUCRA” | Replayed first | Replayed SUCRA for that protocol |
|---|---|---:|---:|---:|
| Ongoing pregnancy or live birth | Oral dydrogesterone + GnRH agonist | 97.3% | 97.16% | 99.19% |
| Live birth | Vaginal suppositories | 89.7% | 89.80% | 97.38% |
| Clinical pregnancy | Vaginal suppositories + hCG | 33.7% | 35.36% | 70.45% |
| Pregnancy loss | IM + vaginal suppositories | 51.4% | 55.95% | 91.02% |

The match is close for the first two endpoints and imperfect for the others. Reversing the live-birth orientation alone moves vaginal-only first-place frequency to about 0.002%. That stress test is not a corrected estimate. The original authors rate the evidence low or very low and ask for further trials.

The [earlier rank bounds](rank_frame.md) used only first-place probabilities. Restoring the contrasts narrows the ambiguity. For clinical pregnancy the IM-anchored average-rank leader is vaginal treatment alone at 71.97%, ahead of vaginal plus hCG. However, Figure 4 gives 0.992 × 0.739 ≠ 0.681 for the chain from vaginal plus hCG through oral dydrogesterone to IM. Even rounding cannot close the cycle. The 0.992 cell has interval 0.348–2.446 with geometric centre about 0.923. We retain the printed cell. Eight of nine possible anchor choices favour vaginal alone on average rank. Anchoring at vaginal plus hCG favours oral dydrogesterone. A coherent network should be invariant to that choice.

## Where the citation went

Europe PMC listed six citing records. Two had linked PMC full text in this check. The [insemination cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC13288532/) cites references 8 and 9 as strong support for its routine dydrogesterone regimen. Reference 8 studies frozen embryo transfer, a different procedure. [Reference 9](https://pubmed.ncbi.nlm.nih.gov/36000704/) concerns insemination but describes very low certainty for the oral comparison and no apparent improvement. The cohort says all patients received support, so it cannot itself compare support with its absence. The [other citing article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12500685/) discusses luteal support generally. Neither establishes that the ranking drove a clinical decision.

The automated check verifies the first citation group, trial abstract phrases, two event rows and league cells. Contrast orientation, intervention mappings and causal interpretation remain human audit judgements. These findings warrant checking the event coding, arm order, denominators and ranking command before treating the ranking as a recommendation.

[Independent five-trial live-birth reconstruction](birth.md) tests the direction against all 15 contrasts.
