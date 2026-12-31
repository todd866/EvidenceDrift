# Seven trials, 393 fewer people and two fewer births

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fsbu_pairs.md). Please use public evidence only.

Sweden's [SBU assessment 393, sections 5 and 7](https://www.sbu.se/pubreader/pdfview/display/111302?browserprint=1&lang=sv) reports both ways of counting the first transfer. Its figures give an external check on the [four-trial reconstruction](strategy.md). All four planned-transfer rows match the scenario that includes STAR's two extra events and assumes zero additional births among six excluded Turkish couples. SBU explicitly documents that assumption. The three additional trials extend the comparison. This is a separate extraction of overlapping evidence, not seven new independent trials.

| Analysis | PGT-A | Control | Random-effects odds ratio (95% CI) | p |
|---|---:|---:|---:|---:|
| [First planned transfer, all randomised](https://www.sbu.se/contentassets/f0e1176fbc944edb8b3e76441de4463e/figur-5_1.svg) | 828/1,742 | 774/1,700 | 1.16 (0.94–1.45) | .173 |
| [Completed transfer](https://www.sbu.se/contentassets/f0e1176fbc944edb8b3e76441de4463e/figur-5_4.svg) | 827/1,466 | 773/1,583 | 1.49 (1.13–1.96) | .005 |

The counts are totals. The odds ratios pool study-specific estimates. Moving to the selected population removes 15.8% of the testing denominator and 6.9% of control. Each numerator falls by one. Exclusions include protocol deviations, so the 393 cannot all be described as patients denied a transfer. In one trial SBU excluded natural pregnancies from both analyses. Neither panel measures cumulative success across all transfers.

## How the difference arises

Within each trial the selected risk ratio equals the planned risk ratio multiplied by two factors.

1. Divide the proportion retained in control by the proportion retained with testing.
2. Divide the proportion of tested-arm births retained by the proportion of control births retained.

[Lean](PairedTransfer.lean) checks the direction of the first effect for positive unchanged event counts and positive denominators, expressed as cross products. The [calculator](sbu_pairs.py) checks the full identity using exact fractions. Six of seven trials retain a smaller share of the testing group. In all six the risk ratio rises, including one where it remains below one. The seventh retains everyone. Only STAR has a change in event totals. The largest retention multiplier is 1.377, from 68/138 versus 95/140 reaching the selected analysis.

These two analyses share participants. Comparing their p-values is not a test of a difference between effects. The restriction changes who is counted after allocation, and the selected estimate cannot establish a causal benefit among people who would transfer under either strategy.

## What survives sensitivity checks?

The paired rows were transcribed visually from the two SBU plots. Source hashes, totals and pooled results are checked in code. The replay uses log odds ratios, inverse-variance random effects and a between-study variance based on Q around the Mantel–Haenszel common odds ratio. Omitting each trial in turn gives p=.076–.355 for planned transfer and .001–.022 for completed transfer. Fixed-effect Mantel–Haenszel risk ratios also show the separation, 1.058 (0.989–1.132) versus 1.146 (1.074–1.223).

Restricting instead to the **two trials SBU rated low risk of bias**, the corresponding random-effects odds ratios are 1.034 (0.859–1.244) and 1.196 (0.987–1.451). Both intervals include one. This matters even though deleting any one trial leaves the original significance pattern intact.

## The policy boundary

[SBU](https://www.sbu.se/393) presents both results and estimates roughly SEK 38,000 in additional costs for a treatment including one retrieval and the first transfer. A budget model charging for testing before selection needs outcomes among everyone entering that decision. Applying the higher conditional success rate to everyone who paid would ignore attrition. We found no evidence SBU made that mistake.

[Ontario Health's draft recommendation](https://www.ontariohealth.ca/system/health-innovation-pathway/reviews/preimplantation-genetic-testing-for-aneuploidy-monogenic-disorders-and-structural-rearrangements) advises against public funding for PGT-A. This is evidence of a policy proposal. It does not establish implementation or that the denominator distinction determined the proposal. Different assessment teams need not use the same trials, prices or policy objectives.

[US clinic comparisons](clinic_order.md) test whether the same clinics change position under two cumulative measures.
