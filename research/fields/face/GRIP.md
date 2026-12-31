# Which brother grows stronger?

> **Working reconstruction · open for review.** AI-assisted analysis of published estimates and simulated twins. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Grip%20growth). A comparable cross-twin estimate would be especially useful.

[Which sailors would survive a requirement for dates?](WHALERS.md)

Imagine brothers in a settlement where families provide both boat crews and competitors for public contests. A reputation for toughness at eleven could precede years of specialised work. Perhaps the child with that reputation is recruited first. Perhaps families that encourage competition also put both sons to work early. Either history can produce strong adults who were considered tough as children. They make different predictions about the brother who was never singled out.

## What was already visible in childhood?

A [Minnesota longitudinal study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4398605/) measured grip around ages 11, 14 and 17. Its age-11 behaviour score combined teacher ratings with self-reports. The questions differed across some groups. The outcome was the strongest of four squeezes at each visit, adjusted for age, height and weight and modelled as a starting level and subsequent gain. Tables 3 and 4 report these standardised associations with the composite score, with 95% intervals.

| Recruitment cohort | Initial grip | Gain to 17 |
|---|---:|---:|
| Boys, original | .05 [−.05, .14] | .27 [.14, .41] |
| Boys, newer | .14 [.04, .23] | .28 [.16, .40] |
| Girls, original | .00 [−.10, .10] | .07 [−.10, .24] |
| Girls, newer | −.01 [−.13, .13] | .13 [−.02, .27] |

There is a repeated signal in boys, about 7–8% of variance in modelled gain in a single-predictor reading. The newer cohort also shows an initial association. Accounting jointly for reported pubertal development reduced that starting estimate to .10 (p = .06). A clean story in which behaviour always appears before any difference in strength goes too far. The girls' estimates allow positive associations too. Comparing which intervals exclude zero does not establish a sex difference.

The study accounted for twins when calculating uncertainty. That still leaves a question about families. **How well does one child's rating predict the other child's gain?**

## Three histories that fit the same summaries

A [companion analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4061497/) of the same Minnesota project reports a correlation of .80 [.65, .94] between identical twin boys' gains and .40 [.11, .69] between fraternal twin boys' gains (Table 4). Its twin model attributes .80 of male gain variance to additive genetic effects (Table 5). Neither number measures the genetic share of the association with behaviour.

For a sensitivity test, suppose the correlation in gain is .80 and the twins' ratings correlate .50. **The .50 is invented.** The .80 pools cohorts and uses age adjustment, whereas the .28 association above includes body size adjustment and both twin types in the newer cohort. Applying them jointly to identical twins is a scenario. The two papers are overlapping evidence, not independent replications.

The simulation gives each pair two shared influences and each brother two individual influences. It exhausts all 64 equally weighted combinations of high and low values. Each row keeps the same resemblance on both traits and the same .28 association in each boy. Only the allocation of covariance changes.

| Where the association comes from | Rating predicts brother's gain (r) | Correlation between within-pair differences |
|---|---:|---:|
| Entirely individual | .00 | .885 |
| Half shared | .14 | .443 |
| Entirely shared | .28 | .000 |

The individual explanation makes a demanding prediction. Among brothers who differ in their ratings, the difference would have to track the difference in gains very closely. Even a modest association across people can require a large one within families. A shared explanation could involve inherited development, work assigned to the whole household, or both. Individual differences could include measurement error and different maturation schedules. None of the rows assigns causation.

## When would a prediction for the brother be unavoidable?

Write r for the own association, c for the cross-twin association, t for rating resemblance and s for gain resemblance. Give both twins unit variances and exchangeable roles. Subtracting the brothers' scores gives covariance 2(r − c) and variances 2(1 − t) and 2(1 − s). The correlation cannot exceed one in magnitude. Adding the scores gives a second constraint.

- (r − c)² ≤ (1 − t)(1 − s)
- (r + c)² ≤ (1 + t)(1 + s)

With r = .28 and s = .80, **c = 0 requires t ≤ .608**. At t = .70 the minimum c is about .035. Lower s to .65 and zero fits again. The [full sensitivity grid](grip.txt) includes both cohorts and changes one input at a time as well as jointly. These are constraints on assumed correlations, not confidence bounds. The simulation imposes independent shared and individual components, a stronger assumption than the two inequalities.

## Back to the settlement

A community could restrict contests to a few young men yet rely on strenuous work by most households. It could also give brothers very different apprenticeships. The first arrangement could produce similar strength across brothers despite very different exposure to blows. The second could produce different strength even if neither brother fights. A shift in the organisation of labour could therefore change who looks formidable without changing how disputes are settled.

The Minnesota data do not measure entry into contests, blows or facial development. Even age 11 may follow years of competition. The participants were overwhelmingly of European-American background and some missed later visits. I would carry the timing question into the [brow reconstruction](GROWTH.md), leaving the numerical coefficients in Minnesota. The useful missing observations are the same boys' pre-recruitment anatomy, work, maturation and contact histories, plus cross-twin associations estimated with the same adjustments in each cohort. Training, shared development and recruitment could operate together.

Run `sh research/fields/face/replay_grip.sh` with Python 3.10+, curl, sha256sum and Lean 4.36.0. [Replay](replay_grip.sh) verifies two source hashes. [Code](grip.py) reads the published tables, computes bounds and generates synthetic families. [Tests](test_grip.py) check simulated correlations and compare the inequalities with covariance eigenvalues. [Lean](Grip.lean) checks the conditional .608 ceiling and the three variance budgets. No participant records enter the analysis.
