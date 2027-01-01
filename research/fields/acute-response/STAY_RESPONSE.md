# How many responders stayed on treatment?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTAY_RESPONSE.md). Please use public evidence only.

In 93 head-to-head studies, one drug had both a higher recorded response rate and a lower withdrawal rate. **In 77 of those 93, either drug could lead on the share who both responded and stayed**, given only those counts. That is a limit on what we can infer from the [released workbook](https://data.mendeley.com/datasets/83rthbp8ys/2). It does not say 77 trial conclusions were wrong.

The missing quantity is how many responders were also counted as withdrawals. A last observation made before someone left can qualify as a response. A study that codes every withdrawal as nonresponse rules out that overlap by design.

## How much does the uncertainty matter?

For each two-arm study ID we labelled the arm with the higher response proportion A. We then asked whether B could have a strictly higher proportion of randomised participants who responded and did not withdraw. The table restricts attention to studies where A also had fewer withdrawals proportionally. In placebo comparisons either arm could be A.

| Assumptions added in sequence | Two active drugs | Drug and placebo |
|---|---:|---:|
| Shared roster and window, otherwise unrestricted | 77/93 | 34/54 |
| Response no more frequent among withdrawals than among completers within each arm | 65/93 | 11/54 |
| Also limit the arm difference in response among withdrawals to 20 percentage points | 27/92 | 3/54 |
| Limit to 10 points instead | 14/92 | 2/54 |
| Limit to 5 points instead | 4/92 | 0/54 |

One study (Kasper2005b) lacks withdrawals in at least one arm, making that conditional rate undefined. At the 10-point limit no reversal could exceed five percentage points on the joint outcome in either column. The limits are illustrative, chosen for sensitivity analysis. We do not know which restriction fits each study.

With N randomised, R responders and D withdrawals, the overlap X ranges from max(0, R+D−N) to min(R,D). The joint proportion is (R−X)/N. The within-arm restriction adds XN ≤ RD. We enumerate integer counts and independently cross-check the 10-point results by exhaustive search. This is a descriptive composite. It gives no credit for improvement followed by withdrawal and cannot distinguish a departure after recovery from one due to harm.

## A three-person tipping point

[Corruble et al.](https://academic.oup.com/ijnp/article/16/10/2219/652957) used the last available observation for the 12-week HAMD analysis. The paper reports 281 completers. Workbook ID CL3-20098-063 gives counts that reproduce the published response percentages on the analysis denominators.

| Arm | Randomised | Responders / analysis set | Withdrawals |
|---|---:|---:|---:|
| Agomelatine | 164 | 134/161 (83.2%) | 20 |
| Escitalopram | 160 | 128/160 (80.0%) | 23 |

With zero overlap in both arms, the joint rates are 134/164 and 128/160. Put three agomelatine responders among the 20 withdrawals and none among the 23 escitalopram withdrawals. The joint rates become 131/164 and 128/160. The lead changes by a very small margin, **0.12 points in favour of escitalopram**. Both arrangements preserve the table. [Lean](StayResponse.lean) proves that reversal requires at least a 15-point excess in the recorded response rate among agomelatine withdrawals under the stated restrictions, and that this example attains it. The overlap is hypothetical. This does not reverse the paper's continuous-score noninferiority analysis.

**Separate extraction issue.** The paper's efficacy results define remission as HAMD-17 ≤7. Both workbook rows say `HAMD=<6`. The workbook remission counts, 98/161 and 87/160, reproduce the paper's 60.9% and 54.4%. Matching rounded rates cannot establish which cutoff generated the workbook counts or whether anyone scored exactly seven. The mismatch concerns remission, separate from the response analysis above.

## Study selection

[Python](stayresponse.py) checks the workbook digest. Of 522 study IDs, 124 lacked exactly two rows and 170 more failed the numeric or imputation screen. We required positive integer randomised denominators, integer response and total withdrawal counts within range and a zero response imputation flag in each row. That flag does not exclude last-observation methods inside the original trial. Among all 128 active comparisons and 100 placebo comparisons, without requiring better retention, the margins allowed either ordering in 110 and 78 respectively. Of 744 individually eligible rows across all study designs, 26 force at least one overlapping participant if the counts refer to a shared roster and window.

The bounds use the workbook's binary classifications. They do not recover follow-up after withdrawal, treatment adherence or the outcomes participants valued. A useful addition to trial reports would be the response-by-withdrawal table with timing and an explicit rule for missing ratings.
