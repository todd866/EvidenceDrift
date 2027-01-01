# One variable was enough to reverse the colon cancer result

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOLONCLOCK.md). Please use public evidence only.

Our [two-clock analysis](COLONTIME.md) left an important question open. Did a second dimension make the reversal possible? **Recurrence day alone suffices.** The decisive freedom here is how differently the scoring rule can treat neighbouring histories.

We used the [public colon dataset](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html) associated with this [historical trial](https://pubmed.ncbi.nlm.nih.gov/7847642/). We reconstructed 929 histories and compared combination therapy (304) with observation (315). These are deliberately adversarial scores we constructed to audit robustness. The authors did not use them.

## What the rule is allowed to do

Within 1,825 days, count each observed day alive before recorded recurrence as one, and days after death as zero. Count each observed day alive after recurrence with a weight between zero and one determined solely by the day recurrence began. The same rule applies to both groups. We credited every unobserved day to observation and none to combination therapy. This is the most adverse missing-time convention from the previous audit.

For each of 249 distinct recurrence days with positive subsequent observed time, the model gets one weight. We minimised combination minus observation under two different restrictions.

| Maximum switches between zero and one | Lowest difference in weighted days per person |
|---|---:|
| 0 | +105.99 |
| 1 | +100.17 |
| 10 | +51.26 |
| 20 | +26.64 |
| 37 | +0.47 |
| 38 | −0.53 |
| Unrestricted | −33.05 |

The first reversal requires 38 switches. A dynamic program tracking the last weight and a separate calculation partitioning the ordered days into constant intervals agree at 37 and 38. Allowing arbitrary constant weights inside each interval cannot improve the minimum because the score is linear.

## How abrupt must the change be?

Now allow any weight in the unit interval but bound the absolute change by L times the difference in recurrence days. This restriction permits as many changes of direction as desired. At L = 1/30 the worst difference is +56.27 days. At 1/6 it is +0.54 and at 1/5 it is −5.54.

The exact break-even L for these data is **2,964,575 / 17,474,754**, approximately 0.169649 per day. A negative result requires permitting a jump of more than 16.96 percentage points between adjacent recurrence days. This is a property of our score, horizon and sample. It is not a clinical threshold.

To check the minimum, multiply the difference by 304 × 315. Write it as a constant plus a weighted sum over recurrence days. The [checker](colonclock.py) splits that sum into residual coefficients times weights and edge coefficients times successive weight differences. Each residual contributes at least the lesser of zero and its coefficient. Each edge contributes at least minus its absolute coefficient times the day gap times L. At the critical rate these give the lower bound

    2,964,575 − 17,474,754 × L.

A feasible sequence attains zero there. Mixing it with the negative-scoring 1/5 sequence gives negative scores at any larger allowed rate, using a sufficiently small positive share of the latter. The bound covers real weights, even though the witnesses are rational. [Lean](ColonClock.lean) checks the two local inequalities for scaled integers and the implication of the numerical bound. It does not check the trial extraction or optimiser. Python verifies feasibility and equality of the lower bound and attained score using exact integer arithmetic.

## Does the fitted reversal travel?

In each of 20 seeded five-fold splits we learned a 38-switch rule on four fifths of each arm. We placed switches halfway between consecutive training days where the fitted weight changed, assigning exact midpoint ties to the later interval. Applying each rule to held-out participants gave **+115.56 to +162.73 days**, averaging +138.73. These are partition sensitivities within one dataset, not independent replications or confidence limits.

A single input can support an elaborate rule that effectively distinguishes small groups of people. Here, counting the input variables would miss the flexibility that produced the reversal. No preferences or toxicity measurements were available to justify that rule.
