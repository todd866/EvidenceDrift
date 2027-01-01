# When antidepressant use rose, did symptoms improve?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOVPAIRS.md). Please use public evidence only.

**Usually the two estimates pointed in the same direction.** Of 57 matched comparisons of collaborative care against usual care, 54 showed higher antidepressant use. In 49 of those 54, mean symptoms favoured collaborative care. Five pointed the other way, all with symptom intervals spanning zero. This check weakens the idea that increasing treatment generally disguises worse symptoms in these trials. It leaves open whether medication, follow-up, psychotherapy or other changes helped.

We joined the two forest plots of [Coventry and colleagues](https://doi.org/10.1371/journal.pone.0108114), who reviewed 74 trials. Each row is a comparison, sometimes sharing a control group. The review targeted six months or a nearby assessment. An arm average cannot tell us which individuals took medication and then improved.

| Selection by medication relative risk (RR) | Matched rows | Mean symptoms worse under collaborative care |
|---|---:|---:|
| RR above 1 | 54 | 5 |
| Printed lower 95% limit above 1 | 30 | 1 |
| Same lower-limit rule, omitting all letter-suffixed rows | 27 | 1 |
| RR at least 2 | 18 | 1 |

Rows overlap. The five opposite directions are Finley, Gjerdingen, Landis, McCusker and Smit arm a. The descriptive Spearman correlation of medication RR with symptom improvement is about 0.33. The authors' own meta-regression reported a slope of −0.13 (95% CI −0.27 to 0.004) for symptom severity. Our rank calculation ignores precision and shared controls and answers a different question. Selecting by the medication interval also selects for precision.

## The one comparison with a clear increase in use and a worse symptom estimate

The [postpartum trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC2791714/) assigned 19 mothers to stepped care and 20 to usual care. Its nine-month survey reports 16 and 18 respondents. The plots label the study Gjerdingen 2008 and the study table gives 2009. Both plotted effects match the follow-up numbers.

| Respondent outcome | Stepped care | Usual care | Two-sided Fisher p |
|---|---:|---:|---:|
| Reported antidepressant use | 15/16 | 10/18 | .019 |
| PHQ-9 at least 10 | 7/16 | 5/18 | .475 |
| Mean PHQ-9 (SD) | 9.0 (7.3) | 7.6 (6.5) | — |

The medication RR is 1.69. The standardised symptom difference is +0.20 (review interval −0.47 to +0.86). This small study supplies very little evidence about harm. Baseline mean PHQ-9 scores were 10.5 and 11.7 across all assigned participants. Different respondents at follow-up preclude reading mean changes as individual trajectories.

**Missingness and sampling uncertainty answer different questions.** Even assigning every missing stepped-care response a negative screen and both missing controls positive screens gives 7/19 versus 7/20. All binary completions leave the observed difference above zero, from +1.84 to +27.63 percentage points. The medication difference ranges from +18.95 to +44.74 points. Neither range is a confidence interval or a bound on the population treatment effect.

Among respondents, at least six stepped-care participants both reported medication and screened positive because 15 + 7 − 16 = 6. At most five controls did. The difference for this joint event is at least 9.72 points among respondents, assuming the same respondents answered both items. Across all assignments the lower bound drops to −3.42 points. Thus both marginal directions survive every completion while the joint direction can reverse. Treatment receipt at some point and symptoms at follow-up do not establish adherence, timing or a drug effect.

## Three different denominators in one review

| Source | Comparisons | Symptoms | Medication | Both |
|---|---:|---:|---:|---:|
| Results text | 85 | 84 | 59 | 58 implied if all have either |
| [Study table S1](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0108114.s003&type=supplementary) | 80 | 79 | 56 | 55 |
| [Symptom plot](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0108114.s001&type=supplementary) and [medication plot](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0108114.s002&type=supplementary) | 85 distinct matched labels | 84 | 58 | 57 |

We counted nonheader table rows and independently counted label bands in each image. S2's Wilkinson row has no S1 plot match. Using all 58 printed medication estimates and limits, a DerSimonian–Laird reconstruction gives **RR 1.530 (1.397–1.676), I² 81.13%**. That reproduces the plot's 81.1%. The text gives 80.8% and the same rounded pooled RR and limits. The difference between available and plotted data remains unresolved. We found no evidence here that it overturns the pooled result.

[Python](covpairs.py) checks three source hashes, the manually encoded author/year/suffix crosswalk, and agreement between printed medication values and image coordinates. It estimates symptom effects from horizontal interval midpoints at 132 pixels per standard deviation. The symptom pool reproduces −0.28 (−0.33 to −0.23). Chaney is within two pixels of zero, so the 49 favourable directions could become 48 under that tolerance. The 30-row subset has no point that close. [Lean](CovPairs.lean) checks the missing-response and joint-count arithmetic conditional on the trial counts. The trial data were manually transcribed. This audit covers one historical review and cannot estimate how frequently psychiatric care generally helps or harms patients.
