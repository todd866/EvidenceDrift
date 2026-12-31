# What the first trigger leaves out

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcoordination.md). Please use public evidence only.

The [six-hospital Swedish study](https://doi.org/10.1186/s12873-022-00596-7) allowed a trauma response to be upgraded when a caution was present. Its registry extension recorded only the lowest numbered activating criterion when several were used. A separate field assessed correctness. A motorcycle crash (20) and the same crash accompanied by an age caution (25) can therefore produce the same code. [Lean](Coordination.lean) proves that decoding eligibility from that field alone is impossible. Age can still be recovered elsewhere, as the investigators demonstrated.

## How much does the missing relationship matter?

[Replaying Table 2](first_trigger.py) against 163 severely injured and 463 other patients gives 11 severe and 61 other code-20 cases. The authors identify seven over 60, five severely injured. Six of the eleven severe code-20 cases were undertriaged. The discussion highlights the combination of motorcycle crash and older age.

| Severe code-20 cases | Undertriaged | Alert | Total |
|---|---:|---:|---:|
| Over 60 | x | 5 − x | 5 |
| Remaining | 6 − x | x | 6 |
| Total | 6 | 5 | 11 |

Lean verifies that every integer x from zero through five satisfies those margins. The older group's undertriage rate could be **0% while the other group's is 100%**, or **100% while the other's is 16.7%**. The older group has a higher miss rate exactly when x ≥ 3. The observed 5/7 severe fraction in older riders describes severity. It does not establish which severe patients missed escalation.

One additional count resolves the direction. Ask how many of the five older severe cases were undertriaged. It would still take timing, all available cues, the requested and delivered response, and the team's reasons to distinguish deliberate discretion from missing information or a failed call. An upgrade was discretionary.

There is a separate consistency problem. Of 205 alerts, Table 3 and the reported undertriage count imply 116 severe alerts, leaving 89 other alerts at most. The reported 102 overtriaged alerts cannot fit that partition. A stricter threshold excluding score 15 cannot increase the ceiling. Clarify the distinction between assigned, delivered and retrospectively adjudicated alerts before joining those counts. Table 2's first 16 codes yield 184 positives, so this audit keeps them separate. The abstract also uses 37.6% in the comparison with all criteria. That matches codes 1–22. Table 2 gives 138/420 or 32.9% for all 29.

## Eight videos of team communication

A [later observational study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11629511/) cites the Swedish criteria to describe case eligibility. It uses four real and four simulated resuscitations. Its Table 8 reports 89/2,477 real and 133/1,728 simulated utterances associated with any part of a closed loop. The prose gives 2,476 real utterances. Table 5 appears to interchange the combined information and task totals. These minor inconsistencies do little to the pooled comparison of 3.6% versus 7.7%.

How sensitive is the comparison to giving each case the same weight? The paper identifies the same video material in a [companion network study, Table 6](https://liu.diva-portal.org/smash/get/diva2%3A1779388/FULLTEXT01#page=8). Manually transcribed utterance totals are 487, 531, 643 and 953 for real cases and 600, 284, 503 and 418 for simulations. They sum to 2,614 and 1,805. The later analysis excluded patient speech. We do not know whether the entire difference comes from deletions. Changes in segmentation would invalidate the following bound.

Assume each later transcript is a subset of its earlier counterpart. For equal case weights, the mean of the four fractions cannot exceed 89 divided by four times the shortest real length. The simulation mean cannot be below 133 divided by four times the longest simulation length. A reversal needs a real case of at most 401 utterances, hence at least 86 deletions from one recording.

[Exact search](teams.py) sharpens this. Limit the number of positive utterances per case and allocate them first to the shortest real and longest simulated cases. For fixed lengths this is optimal by exchanging a positive and negative utterance. For the real upper bound, moving exclusions from a longer case to the shortest increases the weighted reciprocal sum because the shortest already carries the most positives. For the simulation lower bound, all 77 exclusions fit in the shortest case and the other three can remain intact. No capacity binds because every retained case has more utterances than the entire setting's positive count.

| Later real total | Least possible maximum share of a setting's positives in one case permitting reversal |
|---|---:|
| 2,477 | 67/89 = 75.28% |
| 2,476 | 100/133 = 75.19% |

For example, real sizes (350,531,643,953) with positives (67,22,0,0) and simulated sizes (600,207,503,418) with positives (99,0,34,0) barely reverse the comparison. These are synthetic utterance allocations. Additional restrictions on how exchanges are grouped could preclude them. Releasing eight denominators and eight positive counts would settle the case-weighted comparison.

The reported chi-square test concerns utterance counts. A hypothetical two-sided absolute-difference permutation test on eight exchangeable cases has only 70 assignments and a minimum p of 2/70. These observational cases were not randomly assigned. Neither the permutation calculation nor the bounds measure whether the teams shared an accurate plan. A check-back can repeat a wrong instruction. Record the instruction, independent intended plan, interpretation, repair and subsequent action together.

## Citation coverage

Europe PMC returned 16 citations to the Swedish study. Of 13 MED records, ten supplied XML and nine had explicit body links. The communication study is a separate use of the criteria, with no evidence that the numerical discrepancy propagated. For the [earlier ICU investigation](deletion.md), two indexed citations surfaced. The available [critical appraisal](https://pmc.ncbi.nlm.nih.gov/articles/PMC12304943/) groups the study with references 1–4 on poorer outcomes. No pooled use of the disputed coefficients was established. Full text was unavailable in this search for the other record.
