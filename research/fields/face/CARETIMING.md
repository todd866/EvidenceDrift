# Do children respond to better care on one timetable?

> **Working reanalysis · open for review.** Published group summaries only. AI-assisted, with a second Gemini calculation of the 42-month uncertainty range. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**The largest reported gaps in height, weight and head circumference occur at three different visits. Yet one common time profile, scaled separately for each outcome, comes within 0.097 standardised units of every gap.** We can determine exactly how closely that model fits the table. The table cannot establish whether the same children changed on different schedules.

## Start with the possible histories

Moving to stable family care could improve nutrition, reduce infection and change social stimulation together. Some children might gain weight first and catch up in height later. Others might change on a common schedule but by different amounts. If children move between care settings at different times, averages by original assignment can smooth over quite different individual histories. This is relevant to [how growth and facial shape are interpreted](GROWTHMIX.md). A community's food security and protection from interpersonal danger could also change on different schedules.

[Johnson et al., Bucharest Early Intervention Project](https://pmc.ncbi.nlm.nih.gov/articles/PMC6271564/) describe random assignment of 136 initially institutionalised children to foster care or care as usual. Many children in usual care later left institutions. The growth table reports fewer observations, including 55 per group at 42 months. We use its repeated-measures means by original assignment. Each entry below is the foster group mean minus the usual-care group mean on the outcome's reference z scale.

| Outcome | Baseline | 30 months | 42 months | 8 years | 12 years |
|---|---:|---:|---:|---:|---:|
| Length or height | +0.06 | +0.29 | +0.81 | +0.57 | +0.54 |
| Weight | −0.06 | +0.49 | +0.63 | +0.72 | +0.41 |
| Head circumference | +0.06 | +0.21 | +0.26 | +0.26 | +0.31 |

![The three reported time profiles and a shared approximation](caretiming.svg)

The largest gap is a difference between groups at a visit. It does not date a child's growth spurt. The authors report greater growth rates in height, weight and BMI following foster assignment and no significant group difference in head circumference growth rates. We omit the combined weight-for-length/BMI row because its measure changes with age.

## Exact distance from one common profile

Allow an arbitrary nonnegative height gap at each follow-up. Multiply all four by one constant for weight and by another for head circumference. This model permits changing gaps and different amplitudes. It requires proportional timing. Minimise the largest absolute deviation across the twelve cells, weighting each equally.

At 30 months weight exceeds height. At 42 months the order reverses. To approximate both visits within error e, the common weight multiplier must lie between (0.49 − e)/(0.29 + e) and (0.63 + e)/(0.81 − e) for small errors. The bounds first meet at **357/3700 ≈ 0.09649**, with multiplier 56/55. Errors this large suffice for the entire table.

- Choose height values 0.29 + e, 0.81 − e, 0.64 and 0.46.
- Multiply by 56/55 for weight and 0.47 for head circumference. The last multiplier is one feasible choice.
- Subtracting each outcome's baseline gap first changes the minimum error to **423/3700 ≈ 0.11432**. This sensitivity calculation uses changes in means and does not adjust individual outcomes for baseline.

If each arm mean was rounded to the nearest 0.01, the printed gap differs from the underlying estimate by at most 0.01. The triangle inequality therefore puts the unrounded minimum within 0.01 of 0.09649. Printing alone cannot restore exact proportionality. Sampling variation could be much larger.

## What extra information would settle the question?

At 42 months the height contrast exceeds the head circumference contrast by 0.55 z units. We approximated each arm's marginal uncertainty by half the width of its reported 95% interval. Assuming independent arms, common normal critical values and a common correlation ρ between height and head **mean estimates** within each arm, add h² + c² − 2ρhc over arms and take the square root to obtain a 95% half-width.

| Assumed ρ | Approximate interval for the contrast difference |
|---|---:|
| −1 | −0.136 to +1.236 |
| 0 | +0.065 to +1.035 |
| +0.5 | +0.207 to +0.893 |

These are sensitivity examples for a selected visit. A difference in magnitude is allowed by the shared profile. Testing the whole profile needs joint uncertainty across outcomes and visits. A useful release would be the covariance matrix of the twelve estimated gaps or matched bootstrap replicates. The published marginal intervals cannot provide this matrix.

The trial also reports lower self-assessed pubertal development scores for usual-care boys at 12 and no detectable difference at 14. Later caregiving disruptions were associated with different patterns among boys and girls in some comparisons. Disruptions were not randomised, the comparisons differ by age and care group, and two surveys do not separate onset from pace. The trial does not isolate childhood safety, measure facial development or establish an evolved response.

## Reproduce

Run `sh replay_caretiming.sh` here with Python 3, curl, sha256sum and elan. [Replay](replay_caretiming.sh) verifies the XML hash, [report](caretiming.txt), chart, [tests](test_caretiming.py) and [Lean](CareTiming.lean). [Python](caretiming.py) verifies both complete fits with exact fractions. Lean proves the lower bounds for scaled nonnegative rational fits and the common-loading disjunction. The statistical interpretation remains separate.
