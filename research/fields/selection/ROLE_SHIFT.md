# Can the score improve when the available roles change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FROLE_SHIFT.md). Please use public evidence only.

A [companion report on the same five trials](https://pmc.ncbi.nlm.nih.gov/articles/PMC4578909/) averaged the Sheehan Disability Scale domains available separately at baseline and at the end of treatment. The report says patients outside work and school for reasons unrelated to the disorder did not receive baseline work scores. This qualifies the [earlier report's unemployment description](WORK_ROLE.md). Inferring that the missing work scores were caused by depression would be unwarranted.

## Who is represented?

Figure 1 gives the following completer counts. These differ from the earlier analysis carrying the last observation forward.

| Arm | Work/school | Social | Family | Average |
|---|---:|---:|---:|---:|
| Placebo | 744 | 832 | 832 | 806 |
| Levomilnacipran | 1,055 | 1,178 | 1,178 | 1,129 |

The social analysis must contain at least 211 people outside the work analysis, and the average at least 136 outside work. Membership of the earlier group of 403 cannot be recovered. Equal social and family counts also do not establish identical people.

At least 26 placebo and 49 drug participants in the social analysis are missing from the average analysis. An average over any available domain with identical visit requirements would include them. The subscale footnote allows a postbaseline observation, while the methods describe an average at treatment end. Visit availability could explain the gap. The paper does not supply the individual cross-tabulation needed to resolve it.

## A check on what each threshold guarantees

[Figure 2D and associated results](https://www.psychiatrist.com/pcc/levomilnacipran-extended-release-treatment-patients/) report shifts in the average. Higher scores indicate more impairment. Assume integer ratings from 0 to 10, both social and family observed twice, and the exact mean compared to the stated thresholds. Work can be present or absent independently at each visit.

| Average impairment | Drug vs placebo, reported | Could losing a work score alone produce this? |
|---|---:|---|
| ≥4 to ≤3 | 48% vs 37% | Yes. Social and family each stay at 3, work at 6 disappears. |
| ≥7 to ≤6 | 74% vs 63% | Yes. Both stay at 6, work at 9 disappears. |
| ≥7 to ≤3 | 42% vs 31% | No. Social plus family must improve by at least two points. |

For the largest change the starting social and family sum must be at least 11, since even the worst work score contributes only 10 of the required 21. Without work the minimum is 14. At the end the sum can be at most 9. The bound is sharp. A sum of 11 with work at 10 can become 9 with work at zero. Improvement in the sum does not imply both domains improved.

[Lean](Real.lean) checks the bound and examples. [Enumeration](role_shift.py) checks all 252 score configurations at each visit. As a sensitivity test, rounding to the nearest integer first lets an unchanged sum of 10 pass the largest shift when work improves from 10 to zero. I could not verify how fractional scores were classified. If either social or family can be absent the guarantee also need not hold.

These are logical properties of endpoint definitions. The reported percentages concern different eligible baseline groups. The examples do not estimate how many people changed roles, explain the drug-placebo difference, or establish a benefit among unemployed patients. A decisive reanalysis would cross-tabulate domain availability at both visits by arm and recompute the shifts using only the same domains for each person.
