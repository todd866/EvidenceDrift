# How two unknown outcomes can change the highest ranked antidepressant

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVORT_DEN.md). Please use public evidence only.

Keep every recorded response in the [ranking tutorial](RANK_TRIAL.md) fixed. Suppose two of the 15 venlafaxine patients outside the trial's efficacy analysis responded, with the remaining unknowns counted as nonresponses. Escitalopram replaces vortioxetine in first place. **Neither of the two hypothetical patients received escitalopram.**

This is a tipping point in a teaching model. We have no evidence that those two responses occurred. The only vortioxetine comparison in this network connects it to venlafaxine. Its uncertainty travels through every indirect comparison involving vortioxetine.

## One trial, three denominators

[Study 13926A](https://clinicaltrials.gov/study/NCT01571453) corresponds to rows 1198–1199 in the [review workbook](https://doi.org/10.17632/83rthbp8ys.2) and study 516 in the example. The [sponsor report, pages 2 and 5](https://www.lundbeck.com/content/dam/lundbeck-com/masters/global-site/pdf/study-synopses/13926A%20-%20Integrated%20CSR%20-%20Synopsis_Redacted.pdf#page=2) gives 139 versus 132 responders at eight weeks, using last observation carried forward in its full analysis set. Those counts stay fixed throughout this table. The ranking threshold stays at 1.25.

| Denominator rule for this trial alone | Vortioxetine / venlafaxine N | Response odds ratio | Vortioxetine wins out of 17 | Model probability of first place |
|---|---:|---:|---:|---:|
| Randomised, as in tutorial | 213 / 230 | 1.395 | 12 | 87.32% |
| Treated, sensitivity only | 211 / 226 | 1.375 | 11 | 79.66% |
| Trial full analysis set | 209 / 215 | 1.249 | 5 | 12.27% |

The [review protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC4947714/) prespecified counting unknown binary outcomes as nonresponse initially. The four and fifteen extra denominators add nonresponders asymmetrically. These 19 people are distinct from the larger question of how to handle missing visits within the analysis set. Excluding them can introduce selection bias too. Changing one trial tests leverage, without establishing a preferred rule for the entire network.

The primary trial question concerned noninferiority on continuous MADRS change. The estimated difference was −1.20 points (95% interval −3.03 to 0.63) against a +2.5 margin. That supports noninferiority under the specified analysis. It does not establish superiority. The ranking uses a secondary binary outcome.

## All 80 ways to complete the two counts

For zero through four additional vortioxetine responders, respectively, the minimum numbers of additional venlafaxine responders needed to move escitalopram into first place are **2, 4, 5, 6 and 7**. The first row's two-response change lowers the vortioxetine probability to 30.95%. These are possible counts, with no probability assigned to them. The switch also occurs using the trial full analysis set after either [C-1763 deduplication](C1763.md).

## What a real appraisal did

[NICE TA367, tables 15a and 15b](https://www.nice.org.uk/guidance/ta367/resources/vortioxetine-for-treating-major-depressive-episodes-pdf-82602733813189#page=35) provides a separate example. In the company's third-line scenario 1a, assuming equal efficacy makes vortioxetine £1 cheaper with 0.017 more quality-adjusted life years than venlafaxine. Using Llorca efficacy estimates makes it £63 dearer with 0.004 fewer. At an illustrative £20,000 per QALY the incremental net benefit changes from +£341 to −£143 using rounded inputs.

The [committee recognised the instability](https://www.nice.org.uk/guidance/ta367/resources/vortioxetine-for-treating-major-depressive-episodes-pdf-82602733813189#page=51). It [recommended an option after inadequate response to two antidepressants](https://www.nice.org.uk/guidance/ta367/chapter/1-Recommendations). That 2015 appraisal predates the review and ranking tutorial. The economic reversal cannot be attributed to study 516 or the tutorial.

[Audit code](vortden.py) imports the adjacent [validated reconstruction](ranktrial.py), checks source hashes, refits all scenarios and checks the direct odds ratio and invariance of other contrasts. The first-place numbers are model outputs conditional on the preference rule. They do not measure a patient's chance of benefiting.
