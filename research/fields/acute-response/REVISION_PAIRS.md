# Do people later agree that hospitalisation was necessary?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREVISION_PAIRS.md). Please use public evidence only.

Two papers publish the joint answers. The time windows and admission groups differ. Neither estimates the effect of imposing admission versus a feasible alternative.

## From admission to weeks after discharge

[Gardner et al.](https://doi.org/10.1176/ajp.156.9.1385), [Tables 3 and 4](https://psychiatryonline.org/doi/pdf/10.1176/ajp.156.9.1385#page=5), started with 433 people, saw 270 again according to Table 2’s footnote, had 267 initial answers in that group and obtained 261 paired answers. Of 63 initially saying admission was unnecessary, 33 later said it was necessary. Nine of 198 went the other way. The continuity-corrected McNemar statistic is 12.595 and the exact two-sided p is 0.00027. The abstract uses 64 as the first denominator. Table 3 explains one missing follow-up answer.

Among initially negative respondents with known legal status, 19/26 voluntary and 14/36 involuntary patients later said necessary. One additional persistent negative lacked legal status. The 52% pooled proportion therefore overstates the observed proportion among involuntarily admitted initial dissenters (39%). The authors themselves distinguish necessity from attitudes toward the process. The shift does not establish gratitude or endorsement of compulsory powers.

## From discharge to one year later

[O'Donoghue et al.](https://pubmed.ncbi.nlm.nih.gov/21574790/), [Table II](https://www.academia.edu/15636817/Perceptions_of_involuntary_admission_and_risk_of_subsequent_readmission_at_one_year_follow_up_The_influence_of_insight_and_recovery_style), followed 68 of 81 people after involuntary admission. Rows below are the earlier judgement.

| Prior to discharge | Necessary later | Unnecessary later | Unsure later |
|---|---:|---:|---:|
| Necessary |35|12|3|
| Unnecessary |6|11|1|

The necessary count fell from 50 to 41. Eighteen respondents reversed direction and four moved to uncertainty. Thus 22/68 (32.4%, printed as 34%) changed category. The 65 ever necessary and 34 ever unnecessary among 81 overlap by at least 18, exactly the reversals shown. At one year 43 judged admission justified and 44 reported benefit. The paper supplies distinct questions. Even without their cross-tabulation, at least three reporting benefit did not affirm necessity.

[Lean](RevisionPairs.lean) verifies that the same margins allow 9–45 people to change a binary necessary versus other answer. Table II identifies 21. The observed net loss of nine alone hides both direction and turnover.

## What happens to the reported significance?

The Irish paper reports a Wilcoxon signed-rank result of |Z| = 2.05, p = .04. [Python](revision_pairs.py) uses the six transcribed cells, omits zero differences, assigns average absolute ranks and uses the tied-rank variance without continuity correction. Exact values enumerate independent sign flips conditional on the observed absolute ranks. These are sensitivity analyses. Uncertainty has no self-evident numerical distance from disagreement.

| Treatment of unsure | Normal approximation p | Exact two-sided p |
|---|---:|---:|
| Midpoint |.135|.141|
| Same as unnecessary |.0495|.078|
| Same as necessary |.251|.359|
| Omit uncertain pairs, exact McNemar on 12 vs 6 |—|.238|

The code also checks all orderings of the three scores with distinct yes and no, allowing ties with unsure and either adjacent gap to be larger. There are 11 rank patterns. None reproduces |Z| = 2.05 to two places. Treating unsure as an extreme beyond unnecessary can give significance. The published categories alone do not explain the analysis. Original coding, finer responses, exclusions and software output could resolve this discrepancy. These checks do not test whether people were right about admission.

[How later papers changed the denominator or outcome](NEED_CITATION.md)
