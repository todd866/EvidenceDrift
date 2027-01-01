# How one trial went from 5% to 24% of a pooled estimate

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNICE_FULL.md). Please use public evidence only.

The [earlier six-trial check](NICE_PAIRS.md) found that substituting three response counts from the Lancet workbook took a NICE secondary-care subtotal from p = 0.057 to 0.030. **Expanding to all matched rows brings it back to 0.059.** One additional trial, Laakmann 1988, accounts for the return across the threshold. The test NICE actually wanted, whether treatment effects differed by care setting, stayed above 0.05 throughout.

## What changed in Laakmann?

[NICE Figure 58](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=236) has 31/63 responses on fluoxetine and 37/65 on amitriptyline. [Workbook rows 413–414](https://doi.org/10.17632/83rthbp8ys.2) use improvement on the Clinical Global Impression scale and give 55/63 and 57/65. The trial sizes are identical. The response risk ratio rises from 0.864 to 0.996. **Update.** [The NICE extraction table](NICE_BRIDGE.md) identifies CGI-I scores 1–2. The two sources describe the same broad category. The origin of the count discrepancy is unresolved. The weight change follows from substituting counts, and cannot be attributed to changing scales.

Changing just this row alters its share of the secondary-care subtotal as follows.

| Weighting convention | NICE counts | Workbook counts |
|---|---:|---:|
| Inverse variance of log risk ratio, as reconstructed | 4.81% | 24.08% |
| Mantel–Haenszel risk ratio, fixed effect | 4.97% | 7.46% |
| Inverse variance of log odds ratio, fixed effect | 4.56% | 2.07% |

For a responses in n and b in m, the estimated log risk ratio variance is 1/a − 1/n + 1/b − 1/m. As both response rates approach one, this variance falls. Log odds instead depend on the inverse counts of nonresponders too. Thus even the direction of the weight change depends on the effect scale. The last two rows are sensitivity checks and estimate different quantities or use different estimators. A narrower interval on one definition does not show that the definition better describes recovery.

## Coverage and results

We screened the union of [Figure 58](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=236) and [Figure 76](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=246), counting shared rows once. Of 31 distinct entries, 17 matched a workbook comparison by study citation or protocol, drugs and both denominators. Ten agreed and seven differed. These are differences in extracted counts, not seven established errors.

| Trial | NICE responders, SSRI / tricyclic | Workbook responders | Workbook rows |
|---|---:|---:|---|
| Hutchinson 1992 | 35 / 18 | 34 / 15 | 769, 768 |
| Moon 1994 | 27 / 27 | 28 / 29 | 905–906 |
| Demyttenaere 1998 | 22 / 17 | 22 / 18 | 450, 449 |
| Fawcett 1989 | 9 / 7 | 8 / 7 | 420, 419 |
| Geretsegger 1995 | 18 / 18 | 21 / 24 | 750–751 |
| Laakmann 1988 | 31 / 37 | 55 / 57 | 413–414 |
| Marchesi 1998 | 40 / 51 | 45 / 59 | 451–452 |

Eleven unmatched comparisons used a comparator outside the workbook drug list (imipramine, lofepramine or nortriptyline). Beasley 1993b, Peters 1990 and Moller 1993 lacked matching drug and denominator pairs. The 14 unmatched entries retain NICE counts throughout. Laakmann was outside the earlier analysis because withdrawal fields were missing. Its response counts matter here.

The [script](nicefull.py) imports the adjacent [plot transcription](nicepairs.py). It applies each substitution consistently across both plots and tests all 128 subsets. The reported zero heterogeneity variance is retained. The largest inverse-variance Q divided by degrees of freedom stays below 0.79 across all fits.

* Secondary-care response risk ratios were 0.932 with NICE counts, 0.923 after all changes except Laakmann, and 0.941 after all seven. In 52 scenarios the subtotal p-value fell below 0.05.
* Primary versus secondary interaction p-values ranged from 0.072 to 0.221. Inpatient versus outpatient ranged from 0.184 to 0.351. The [NICE subgroup finding](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=171) survives. The scenarios are dependent and have no assigned probabilities.

## A shared citation can mislead a trial matcher

The Lancet appendix links [Geretsegger](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=26) and [Moller](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=43) to GSK 29060/073. The [geriatric MY-060 report](https://www.gsk-studyregister.com/trials/MY-060%2FBRL-029060%2F1.) matches the Geretsegger workbook denominators 44/47 and six-week Hamilton response counts 21/24. Its criterion includes exactly 50% improvement, while the workbook uses a strict greater-than label. The threshold alone cannot resolve the NICE counts.

The [adult 073 report](https://www.gsk-studyregister.com/trials/29060%2F073) lists Geretsegger in its bibliography but matches Moller's workbook denominators 78/75 and carried-forward counts 43/46. Its visit-wise analysis instead gives 40/46 in each arm. It reports 32 paroxetine withdrawals, although 78 randomised minus 44 completed gives 34, the workbook value. NICE has 112/110 for Moller. We cannot reconcile those populations from the summaries. A shared link would be insufficient grounds to merge these records.
