# How many people stayed well across three depression assessments?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNOVPATH.md). Please use public evidence only.

[Novick et al.](https://doi.org/10.2147/PPA.S138750) reported that 668 people met their recovery criteria at least once. Their published totals require **358 to 443** to have met the criteria at both weeks 16 and 24. They allow **zero to 206** to have met them at all three follow-ups. The study gives evidence for repeated improvement late in follow-up. It leaves the course of the earliest responders largely unresolved.

## What counted as recovery?

The investigators required both a self-reported symptom score (QIDS-SR16 ≤5) and a functional result. Each Sheehan Disability Scale domain had to be below 3, covering work or study, social life and family or home responsibilities. They also required no days of reduced productivity in the preceding week. Missing either assessment made the joint result unknown. Two favourable visits do not demonstrate uninterrupted wellness in between.

This was a post hoc analysis of an Eli Lilly-funded observational study originally examining sexual dysfunction. Participants were sexually active without sexual dysfunction at entry. The analysis included 1,297 people starting duloxetine or an SSRI as monotherapy, above the symptom threshold at baseline and with at least one later symptom assessment. These results cannot identify a drug effect.

## Reconstructing the published counts

[Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5673035/#f1-ppa-11-1859) uses all 1,297 people as the denominator, including those without an assessment. Each column below requires a recorded result on both measures. The last column counts either form of disagreement once.

| Week | Met both | Symptoms alone | Function alone | Disagreed |
|---|---:|---:|---:|---:|
| 8 | 206 | 291–303 | 44–47 | 335–350 |
| 16 | 443 | 233–243 | 39–46 | 272–289 |
| 24 | 583 | 176–178 | 34–38 | 210–216 |

A tempting reading is that functioning caught up with symptoms. Yet **zero to 303** of those meeting only the symptom criterion at week 8 could have met both at week 24. The improving group averages cannot tell us how many of those particular people caught up. Across follow-up, between 335 and 855 people could have had at least one recorded disagreement. These bounds concern the measured domains only.

## What the totals force

* The last two visits contribute 443 + 583 positive results among at most 668 distinct people. At least 358 must be shared.
* Exactly 85 people met both criteria earlier and had no documented joint success at week 24. Anywhere from zero to all 85 could have lacked a final joint assessment. Calling all 85 relapses would overstate the evidence.
* The 1,232 positive visits exceed the 668 distinct people by 564. Each person with two successes adds one extra visit, each with three adds two. Consequently the number with just one success equals 104 plus the number with three. Between 104 and 310 met the criteria just once.

The reported 52.1% uses the 1,282 people in Table 2 (668 plus 614). Using all 1,297 gives 51.5%. We assumed the other 15 lacked a joint classification throughout. Removing that constraint leaves the bounds for three successes, the last two, any disagreement and the week 8 to 24 transition unchanged.

## How to check the inference

The [calculation](novpath.py) verifies hashes of the manuscript and figure. It uses manually transcribed figure labels for all 27 percentages and permits rounding to the nearest tenth of a percentage point. Each visit has nine possible combinations of positive, negative or missing symptom and function status. An integer programme allocates 1,297 people among 729 three-visit histories. It also enforces visit attendance ceilings and the reported counts ever meeting symptom (916), function (719) and joint (668) criteria. Every extremum is checked against the constraints after rounding the solution to integer counts. Different extrema can come from different allocations. These are feasible ranges under the model, not sampling intervals.

[Lean](NovPath.lean) proves the final joint count from the rounded three-way split and the visit-count identities conditional on the totals. The optimisation establishes attainable endpoints separately. One additional cross-tabulation of week 8 status by week 24 status, keeping missing assessments separate, would answer the catch-up question without releasing a single individual record.
