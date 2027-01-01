# Could unmet need fall while depression rises?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPICNEED.md). Please use public evidence only.

Yes. In Partners in Care, a person who still screened positive could leave the unmet-need category by crossing a treatment threshold. This is useful for assessing access to care. It creates a problem if a reader treats the resulting count as a measure of recovery.

## What the nine-year team measured

The [nine-year follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC2614007/) did repeat a depression screen, with a six-month window and dysthymia items removed. This adds an important detail to our [follow-up audit](PICWAVES.md). The investigators used the screen inside an outcome in Table 2. They counted probable disorder as unmet need when the respondent had neither four or more specialty visits nor at least two months of antidepressant use during the prior six months.

The [original trial](https://doi.org/10.1001/jama.283.2.212) defined appropriate care using absence of probable disorder, specialist counselling or medication meeting dosage criteria. Taking the complement of that early measure does not reproduce the later rule. Treatment duration and dose can classify the same history differently.

## The missing quantity

Let U be the proportion screening positive without qualifying care and X the proportion screening positive with it. The total proportion screening positive is U + X. Even knowing the total proportion receiving qualifying care C gives only the interval from U through U + C. Every value in that interval is feasible if U + C ≤ 1. The four cell proportions are U, X, C − X and 1 − U − C.

| Nine-year group | Reported adjusted U | Gap from usual care | Extra X in usual care needed to reverse the ordering |
|---|---:|---:|---:|
| Usual care | 17.90% | — | — |
| Medication support | 21.04% | +3.14 points | More than 3.14 points |
| Therapy support | 20.22% | +2.32 points | More than 2.32 points |

The overall test for U gave p = .71. The thresholds describe the printed point estimates. They ignore sampling uncertainty and assume coherent standardisation over the same target population. Adjusted predictions should not be multiplied by enrolment counts to infer patient records.

Here are three possible worlds with **the same U values and the same hypothetical 25% qualifying care rate in every arm**. Only the overlap between probable disorder and care changes.

| X in usual, medication, therapy arms (%) | Usual care positive | Medication support positive | Therapy support positive |
|---|---:|---:|---:|
| 10, 10, 10 | 27.90% | 31.04% | 30.22% |
| 15, 10, 10 | 32.90% | 31.04% | 30.22% |
| 12.10, 8.96, 9.78 | 30.00% | 30.00% | 30.00% |

These are mathematical examples constrained by the unmet-need row alone. They do not reconstruct the cohort. To settle the direction, report the marginal positive screen by arm or supply the joint screen-by-care table with common weighting and imputation. Individual recovery also requires linking outcomes over time.

## A separate reporting error in the original article

The [JAMA Results](https://jamanetwork.com/journals/jama/fullarticle/192281) report an eight-percentage-point advantage in appropriate care for therapy support versus usual care at six months. The accompanying **t = 2.37 and p = .002 are incompatible** under an ordinary Student t test. Allowing for rounding, even the limiting normal tail at 2.375 is 0.00877 one-sided or 0.01755 two-sided. Finite degrees of freedom give larger tails. A p-value rounded to .002 would have to be below .0025.

Of seven distinct equality pairs checked in that paragraph only this pair fails that lower-bound test. Passing it does not verify the others. The [June 2000 correction](https://doi.org/10.1001/jama.283.24.3204) addresses an academic degree and two missing citations. It does not resolve this discrepancy. We cannot tell which number is wrong. A conventional two-sided test at 100 degrees of freedom would give p ≈ .020, still below .05. This comparison concerns care delivery and does not enter the [remission reconstruction](SCREENBRIDGE.md).

[Lean](PicNeed.lean) proves the feasible interval and exact reversal condition for integer masses on a common scale. [Python](picneed.py) checks each hypothetical table and the rounding bounds from manually transcribed results. Neither establishes harm, misconduct or a change in the guideline recommendation.
