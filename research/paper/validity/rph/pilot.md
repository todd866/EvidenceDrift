# One reproducible p-value and two unresolved ones

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fpilot.md). Please use public evidence only.

The [original report](https://oaji.net/pdf.html?n=2016%2F3578-1481509806.pdf#page=3) of [Rashidi et al.](https://doi.org/10.1016/j.apjr.2016.10.002) resolves a question about the [frozen transfer network](birth.md). Table 3 confirms the live-birth arm labels. It also raises a separate question about the statistical tests.

Diagram 1 allocates 60 women per arm. The Results give 59, 60 and 58 analysed, in intramuscular, oral and vaginal order. Section 2.3 lists chi-square and Fisher tests without specifying the test by row. Using each printed percentage to infer its denominator, allowing either truncation or rounding to two decimals and at most 60 people per arm, gives one solution per cell. Treat the printed 30% as 30.00% for this check. The pregnancy and live-birth rows use the allocated counts. The abortion row uses pregnancies.

| Table 3 | Events | Implied denominators | Printed p | Pearson | Conditional exact |
|---|---|---|---:|---:|---:|
| Pregnancy | 23, 22, 17 | 60, 60, 60 | .466 | .466400 | .484829 |
| Abortion | 2, 2, 1 | 23, 22, 17 | .487 | .926445 | 1 |
| Live birth | 18, 17, 16 | 60, 60, 60 | .367 | .921199 | .977700 |

The [checker](pilot.py) enumerates three-arm tables conditional on the margins, sums integer weights no greater than the observed weight, and checks the total against the binomial coefficient. Under the [plan](pilot_plan.md) it also tries all six arm-size combinations between analysed and allocated counts and, for both secondary rows, a pregnancy denominator. Only the pregnancy Pearson test with 60 per arm matches to three decimals. The paper gives no basis for attributing the differences to a particular cause. All listed tests remain above .05. Failure to detect a difference does not establish equivalence.

Six pregnancies are unaccounted for by subtraction if abortion and live birth are disjoint, exhaustive categories with the same unit. The residuals are 3, 3 and 0. Table 3 reports zero ectopic pregnancies. Other outcomes, definitions or follow-up could explain this. Do not recode the residuals as losses.

## What survives downstream?

* The [route review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10293378/) kept the event counts and allocated denominators. Its oral percentage of 26.66% beside 17/60 disagrees with the original 28.33%. The [2025 oral comparison](https://www.mdpi.com/2077-0383/14/9/3238) lists 60 per included arm in Table 1. This establishes its study-size entry only.
* In the independent [network reconstruction](birth.md), substituting analysed denominators while retaining events moves vaginal suppositories versus injection from OR 0.529 (95% interval 0.386–0.724) to 0.531 (0.388–0.728). Oral versus injection moves from 0.861 to 0.847. All four possible combination counts give these results at printed precision. The intervention ordering issue persists. The model uses event counts directly, so the trial's reported p-values do not enter it.
* The [Canadian guideline, Figure 5a](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=9) names Devine, Pabuccu and Wang. Trial 37 supplies no row. The [scope of its recommendation](cfas.md) is a separate issue. We found no evidence that either unexplained p-value changed guidance.

Source transcription and treatment coding are manual. No patient records or original analysis syntax were available. The original protocol confirms 50 mg IM twice daily, 20 mg oral twice daily and 400 mg vaginal twice daily. The [regimen audit](regimens.md) compares total daily dose and the intermittent injection schedule. It does not establish equivalence of within-day timing or embryo stage across trials.

An independent replay in R with chisq.test and fisher.test on the three displayed tables matched all six values. The abortion counts are sparse and the chi-square approximation is unreliable there.

[Oral versus vaginal synthesis](oral.md) checks four forest plots including three with this trial and checks the loss denominator.
