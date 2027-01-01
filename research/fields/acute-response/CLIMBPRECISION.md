# Can 143 people yield that much precision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCLIMBPRECISION.md). Please use public evidence only.

**Follow-up.** [The full row replay](CLIMBROWS.md) reproduces the estimates and identifies opposite scoring directions. Figure 3 reports p = .30.

[Gassner et al.](https://doi.org/10.1002/pmrj.12891) report random-effects meta-analyses of standardized change scores using RevMan 5.4. Two of the three intervals in the Results text are too narrow for one conventional independent two-arm standardized mean difference per study at the reported sample sizes. The mental health paragraph also pairs a confidence interval crossing zero with p = .03 while calling the result nonsignificant.

## Did the same pilot patients enter twice?

The mental health synthesis cites references 4, 6, 20 and 23. [Table 1](https://www.researchgate.net/publication/363062649_The_therapeutic_effects_of_climbing_A_systematic_review_and_meta-analysis) gives 47, 133, 28 and 47 analyzed participants respectively, totaling 255. The two 47-person reports concern different pilot waves according to [Schwarz et al.](https://doi.org/10.1016/j.heliyon.2019.e02929). The combined follow-up is absent from this list. The [overlap found in a later review](BOULDERREVIEW.md) does not explain these intervals. One of the four studies concerned back pain, so the aggregate is also broader than depression.

## A check that needs no individual records

The [Cochrane technical supplement](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/technical-supplement-chapter-10-statistical-algorithms) gives the RevMan variance for Hedges' g as 1/a + 1/b + g²/[2(a+b−3.94)] for arm sizes a and b. With a+b ≥ 4 this is at least 4/(a+b). Adding nonnegative between-study variance cannot raise inverse-variance weights. With N independent participants counted once, total weight is at most N/4. The full normal 95% interval must therefore span at least 4 × 1.95996 / √N.

| Results text | N | Published 95% CI | Full width allowing rounding, at most | Minimum width under model | Minimum N for that width |
|---|---:|---|---:|---:|---:|
| Physical, Fig. 2 | 143 | 0.23 to 0.52 | 0.30 | 0.656 | 683 |
| Mental, Fig. 3 | 255 | −0.31 to 0.09 | 0.41 | 0.491 | 366 |
| Social, Fig. 4 | 255 | −0.49 to 0.11 | 0.61 | 0.491 | 166 |

The last column is a necessary sample size under these assumptions. It does not estimate how many records the authors entered. The social result passes this screen.

* Physical health. At N = 143 even a rounded effect of 0.37 taken as 0.375 gives a two-sided normal p of at least 0.0249 under the model. The reported p < .001 cannot be reproduced this way. Significance at .05 remains possible.
* Mental health. Even setting N aside, the most generous rounding bounds give |z| ≤ 1.96 × 2 × 0.115 / 0.39, so p exceeds .247 for the same two-sided normal test. A transcribed p or a different test could explain this discrepancy.

The [checker](climbprecision.py) uses manually transcribed Results values. Multiple outcomes per participant can carry more information than one score. How much depends on their covariance. Treating repeated outcomes as independent, using a different variance model or reporting incorrect numbers could each produce a mismatch. We have not reconstructed the forest plot rows or inspected a RevMan project. The next discriminating check is to map each row to its participant group and outcome, then recompute with their dependence accounted for. These bounds alone give no corrected effect or inference about intent.
