# Which cancer patients were behind the advice on perioperative anxiety?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FONCOLOGY.md). Please use public evidence only.

[Recommendation 15](https://pmc.ncbi.nlm.nih.gov/articles/PMC13613263/) in a guideline for older patients with lung cancer grades CBT for anxiety 1B and describes a possible benefit for depression (2C). Its rationale cites seven sources together, references 179–185. **Reference 179 enrolled adults aged 18–50. Its cancer counts cover all 58 analysed participants without a single lung cancer listed.**

That [randomised trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8452833/) compared eight weekly sessions of cognitive behavioural therapy (CBT), mindfulness-based cognitive therapy (MBCT) and a waiting list. Its Table 3 lists 39 breast, five colon and 14 other cases under the label “Lanphom”. The paper does not describe a perioperative intervention. The guideline groups the citations under a statement about systematic reviews and meta-analyses. Reference 179 is itself a trial. Other sources, including 180 and 181, concern older patients having lung surgery. We found no individual contribution weight or regrading without 179. This documents citation and indirectness, not a change in care.

The [SIO–ASCO evidence supplement](https://ascopubs.org/doi/suppl/10.1200/JCO.23.00857/suppl_file/DS_JCO.23.00857.pdf#page=48) also records this trial (study 2405), including the age range. Inclusion in an evidence table does not tell us how much it mattered to a panel.

## Can the reported group tests come from Table 4?

Under ordinary unweighted ANCOVA of post-test score on baseline and three groups with a common slope, the group F test has 2 and 54 degrees of freedom. Assume the same 19, 19 and 20 observations underlie the sample SDs, means and test. No choice of pre–post correlations reconciles the first two rows under these assumptions.

| Outcome | Printed F | Conservative lower bound, rounded down |
|---|---:|---:|
| Depression | 3.39 | 9.29 |
| Anxiety | 16.74 | 32.02 |
| Fatigue | 8.69 | 0.32 |

The bound leaves fatigue unresolved. Different observations, covariates, weighting, a different test or a table error could change the comparison. The incompatible F values are **smaller** than the bounds. This finding offers no evidence that the authors exaggerated significance.

## Why the missing correlations cannot rescue this model

Let x and y denote baseline and post-test scores. Let b be the slope when predicting y from x alone. Cauchy–Schwarz bounds its absolute value by the square root of total y sum of squares divided by total x sum of squares, both centred. Replacing the denominator by within-group x sum of squares gives a looser bound. For all three outcomes this still gives |b| < 1.5.

At that slope, fitting separate group intercepts saves the between-group sum of squares of y − bx. Optimising the slope again can only save more. For each group pair the adjusted mean gap is at least the positive part of the absolute post-test gap minus 1.5 times the absolute baseline gap. Square each lower bound, multiply by the product of the two group sizes, sum over pairs and divide by 58. This bounds the extra sum of squares from below. The full model residual sum of squares cannot exceed the within-group y sum of squares since slope zero is available. Multiply the ratio by 54/2.

[Python](oncology.py) reads both hash-pinned public XML files and propagates half a last printed unit in each mean and SD, including ±0.5 for the printed 14. [Lean 4.36.0](Oncology.lean) checks the integer inequalities certifying the slope and F bounds given those inputs. The regression argument and XML extraction are outside the proof. Two AI systems independently found the incompatibility. The second used 55 residual degrees of freedom in error. We used 58 minus four fitted coefficients. No human verification recorded.

## Which therapy?

The group test includes the waiting list. A large F can arise even if both active treatments perform identically. Table 5 reports p = 0.84 for CBT versus MBCT on depression. In a [separate diabetes trial](https://doi.org/10.2337/dc13-2918), the direct comparison gave p = 0.34 despite both arms outperforming waiting list. Neither trial establishes equivalence. The diabetes trial is reference 127 in the [indirect review we checked](STRATIFIED.md). We located the cancer trial separately.
