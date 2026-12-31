# What continued after group therapy ended in Uganda?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FUGANDA_COURSE.md). Please use public evidence only.

A trial in 30 villages found a large advantage six months after formal group interpersonal psychotherapy ended. The advantage survives a stricter definition of improvement. But 14 of 15 groups kept meeting without their leaders. A service that copies the 16 sessions and disbands the groups would be testing a different policy.

## Which participants improved?

The [acute trial](https://doi.org/10.1001/jama.289.23.3117) included people with subthreshold depression. The [six-month report](https://www.cambridge.org/core/journals/the-british-journal-of-psychiatry/article/group-interpersonal-psychotherapy-for-depression-in-rural-uganda-6month-outcomes/34A03947B7B1F12CD5E364AD54B45626) used a modified DSM-IV algorithm. The [network review](https://doi.org/10.1002/wps.20906) records absence of major depression at week 44 in [appendix D.1](https://osf.io/download/gtezd/). Its event counts check out.

| Population or outcome | Group therapy | Control |
|---|---:|---:|
| Invited, used as review denominator | 139 | 145 |
| Assessed two weeks after therapy | 107 | 117 |
| Met criteria then | 7 | 64 |
| Reassessed six months later | 103 | 113 |
| Met criteria at baseline among those reassessed | 88 | 106 |
| Below threshold at six months | 91 | 51 |
| Met criteria at baseline and below threshold at both later visits, bounded | 69–88 | 0–51 |

Of 284 invited, 248 consented. The final contrast is 88.3% versus 45.1% of those reassessed, or 65.5% versus 35.2% using the review denominators. Those denominators include people who never enrolled. The final counts follow from the abstract's 11.7% and 54.9%. We use Table 1's baseline count of 88 rather than the narrative’s 86% (88/103 is 85.4%).

Of the 91 below threshold, at most 15 started below it and at most seven met criteria at the acute visit. That leaves at least 69. Controls can contribute at most 51. Among reassessed baseline cases the smallest possible difference is **69/88 − 51/106 = 30.3 percentage points**. Reading the rounded two-week rates in the follow-up as applying to its exact cohort tightens the control ceiling to 49. The main result allows all four losses per arm to have come from either acute category.

These are arithmetic limits for observed participants. They give neither continuous remission between visits nor a confidence interval for a causal effect. Villages were randomized, recruitment and retention could select different people, and two people died between visits.

## What would a clinic have to reproduce?

The follow-up also reports a **4.97-point advantage in improvement in functioning** (95% CI 3.56–6.38, Table 3, cluster-adjusted). Participants rated difficulty with nine locally identified tasks on a total scale of 0–36. Function also enters the diagnostic algorithm, so these outcomes share information.

Of 103 reassessed in the therapy arm, 88 reported attending further meetings. At least 76 of the 91 final noncases attended. Among the stricter two-visit successes, at most 15 missed every meeting. Thus at least 54 attended, and the minimum fraction is **54/69 = 78.3%**. The most frequently reported topic was developing income-generating projects. The report does not establish that incomes rose.

The investigators explicitly discuss this ambiguity. Continued contact could mediate benefit, or people already doing better could find it easier to attend. The trial supports offering the programme in conditions where groups could continue. It cannot isolate the durability of a finite course in their absence. A replication could randomize access to meeting space after the course, track spontaneous meetings in both arms and measure activity, income and functioning separately. That would estimate the effect of offering space, leaving attendance voluntary.

[Python](uganda_course.py) checks the pinned appendix PDF supplied as its argument and enumerates possible overlaps from manually transcribed trial margins. [Lean](UgandaCourse.lean) proves the conservative inequalities conditional on the counts and partition. Neither reconstructs individual records.
