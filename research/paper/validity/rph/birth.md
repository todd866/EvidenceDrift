# A first-place ranking for the lowest live-birth estimate

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fbirth.md). Please use public evidence only.

The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12488206/) prints 0.526 (0.331–0.836) for vaginal suppositories alone versus intramuscular progesterone in Figure 3. It favours suppositories. Reconstructing the live-birth network from arm counts gives **0.529 (0.386–0.724)** for the odds of a live birth with suppositories divided by those with injections. The lower odds are on the suppository side. The near agreement on magnitude with opposite interpretations is the reason to audit direction.

## Inputs

Reference numbers and treatment categories follow the review. IM means intramuscular, VS vaginal suppositories, VG vaginal gel and DYD oral dydrogesterone. These are coarse categories. Doses, schedules and accompanying therapies differ, including background dydrogesterone in trials 22 and 44.

| Source | IM | Other groups | Basis |
|---|---|---|---|
| [22](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801214/) | 70/121 | IM+hCG 69/124 | Table 3 |
| [33](https://pubmed.ncbi.nlm.nih.gov/33992421/) | 186/421 | VS 63/231, IM+VS 186–189/408 | First two counts from [independent review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10293378/). Assume the remaining 408 of 1,060 transfers give the denominator for the rounded 46%. |
| [36](https://pubmed.ncbi.nlm.nih.gov/36153226/) | 19/44 | DYD 21/52, VG 21/55 | Infer integer counts from 43.2%, 40.4%, 38.2% using the 151 analysed participants (see [population audit](cfas.md)). |
| [37](https://oaji.net/articles/2016/3578-1481509806.pdf) | 18/60 | DYD 17/60, VS 16/60 | Mapping confirmed in [original Table 3](pilot.md). The earlier permutation exercise below stress-tests label swaps. |
| [44](https://pmc.ncbi.nlm.nih.gov/articles/PMC4519178/) | 230/726 | VG 235/721 | Table 2 analysis denominators |

[Code](birth.py) checks the review PDF hash, extracts the live-birth triangle and checks selected count strings for 22, 33, 37 and 44. Group mapping requires reading the sources. This is a reconstruction from aggregate data. The authors' analysis file was unavailable.

## Test both orientations

Fit study log odds contrasts by generalised least squares with common reference IM. Within a study the covariance of two contrasts is the reference log odds variance. Add common heterogeneity variance on the diagonal and half that off diagonal within studies. The network moment estimate truncates (Q − df)/trace(PH) at zero, with P the residual precision and H the added covariance per unit variance. Q = 2.495 on 3 residual degrees of freedom. REML gives variance 0.00013 and OR 0.529. Wald intervals condition on fitted heterogeneity.

| Relative to IM | Printed | Reconstructed |
|---|---:|---:|
| IM+hCG | 1.024 | 0.914 |
| IM+VS | 1.110 | 1.095–1.128 |
| DYD | 0.858 | 0.861 |
| VG | 1.010 | 1.016 |
| VS | 0.526 | 0.529 |

Across all four possible combination counts, 13 of 15 directions agree if larger ratios favour the row. Two agree under the caption. These cells share data and are dependent. Median absolute log discrepancy is 0.005–0.017 versus 0.303. Excluding the [previously flagged hCG branch](fertility.md), all ten contrasts agree in direction under the first reading and maximum absolute log discrepancy is 0.022 or less. The interval widths differ from the paper. The fit cannot tell us which software command, event definition or labelling decision produced the discrepancy.

## How fragile is the result?

* Across 240 scenarios (four combination counts × six assignments in 37 × two denominators in 44 × heterogeneity variances 0, 0.01, 0.04, 0.25, 1), VS had the lowest fitted odds every time. Its OR versus IM ranged from 0.529 to 0.738. Only 144 intervals excluded one. These scenarios have no probability weights. The alternate denominator counts all excluded participants in 44 as having no live birth.
* With 188 combination births and the base mappings, dropping each trial in turn leaves VS last among connected arms. Dropping 33 gives 0.870 (0.415–1.825). The apparent precision depends heavily on this trial. The combination arm disappears when 33 is removed.
* [Lean](Birth.lean) checks the direct cross-product inequality under any nonzero nonnegative integer weights for the base mapping, the rounding range, and the direction implied by the upper rounding bound for 0.526 given row-to-column live-birth odds. The statistical fit and clinical comparability remain outside the proof.

This is evidence of a likely direction error in the review's live-birth interpretation. It does not establish misconduct, a superior protocol for every patient, or a change in practice. The next discriminating evidence would be the study-by-arm extraction, the favourable-event setting and the ranking command.

[Protocol connectivity](regimens.md) checks which comparisons survive restoring doses and accompanying therapy.
