# How many extra people can two fewer sessions reach?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FUGANDA_CAPACITY.md). Please use public evidence only.

The [2025 trial discussion](https://doi.org/10.1001/jamanetworkopen.2025.5242) projects over 35,000 additional clients with existing staff and about 300,000 fewer visits. These are different units. Twelve clients skipping a 90-minute group meeting save twelve visits but only 90 minutes of one facilitator's time.

## A staffing test

Use 150,000 clients as a scenario, consistent with the rounded visit estimate divided by two. The paper says more than 150,000. This is not an exact census. The [provider's 2023 Q4 report](https://strongminds.org/wp-content/uploads/2024/05/2023-Q4-report-8.5x11-03-28-24-FINAL.pdf) reports nearly 240,000 across five countries and describes an initial rollout already under way. We cannot assume everyone was on eight sessions.

The [2026 funding assessment](https://www.happierlivesinstitute.org/report/strongminds-2026-update) gives rough workload estimates in Appendix A and footnote 25. A group of 12 takes six hours to mobilise, twelve hours of individual meetings and nine hours of group sessions. Apply the same outside work and 90-minute sessions to an eight-week comparison. Hold group size and total facilitator hours fixed. Assume all freed time can be used and no other constraint binds.

| Hours outside sessions per group | Hours for eight → six | Extra client capacity, rounded |
|---:|---:|---:|
| 0 | 12 → 9 | 50,000 |
| 3 | 15 → 12 | 37,500 |
| 6 | 18 → 15 | 30,000 |
| 18 | 30 → 27 | 16,667 |

The gain is 150,000 × 3 / (9 + outside hours). At 18 hours, 12,500 groups free 37,500 facilitator hours, enough for 1,388 complete new groups or **16,656 places**. Reaching 35,000 would require another 41,250 hours on a proportional basis. If outside work is identical in both arms, it must be at most 3.86 hours per group to reach that target.

Alternatively, if the old programme took 30 hours, the new one must save another 161 whole minutes outside sessions per group. The assessment mentions possible cuts to individual meetings. The [trial's grouping method](UGANDA_POLICY.md) used interviews to identify shared problems. Measure whether those cuts change matching, attendance or outcomes before assuming benefit per person is preserved.

This sensitivity test does not reconstruct historical staffing. A different workforce doing intake, parallel work, group size changes or a different starting population could materially change the answer. The trial used employed facilitators. The later estimates cover a different delivery system. A decisive audit needs hours by worker and task, group occupancy and completed courses in each model.

## What actually changed?

The [January 2024 rollout announcement](https://strongminds.org/new-research-six-week-therapy-yields-improved-results/) explicitly describes grouping by shared problems and cites trial results before journal publication. We found no basis here to say the provider simply cut sessions. Its broad claim of better wellbeing needs qualification. All four end-of-treatment quality-of-life estimates favoured the shorter package, but none passed the published multiplicity adjustment. Disability did at treatment end and did not at three months (Table 2).

A [separate evaluation across 100 villages](https://www.idinsight.org/publication/evaluation-of-the-strongminds-program-in-uganda-two-week-results/) compared a six-week offer plus enhanced usual care against enhanced usual care alone. Of 1,214 participants, 1,153 were reassessed two weeks after treatment. Estimated effects included −4.30 PHQ-9 points, −6.20 disability points and +2.03 life satisfaction points. This is evidence of broader early benefit. It cannot attribute that benefit to shortening. The primary six-month outcome remains pending in this report.

## Why the funding estimate improved

The same funding assessment lowers estimated wellbeing per client including family effects from 1.80 to 1.14 wellbeing-adjusted life years (WELLBYs). It raises its estimate per $1,000 from about 40 to 70. Holding benefit at 1.14, the older $40.84 cost yields 27.9 per $1,000. The new $16.29 cost yields 70.0. Table 5 adjusts $10.99 for government funding and displaced work. At $16.29, a benefit of 0.652 would match the old headline rate of 40. These are model inputs and thresholds. The trial did not measure lifetime benefit or attribute the cost decrease to session count.

[Lean](UgandaCapacity.lean) proves the whole-minute thresholds and capacity ceiling. [Python](uganda_capacity.py) checks complete groups and funding arithmetic. The source values are manually transcribed. Independent estimates of staff time would directly test the assumptions.
