# Did 68 people leave the WRAP trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FWRAP_EXIT.md). Please use public evidence only.

[Chien et al., Analysis 1.23](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=118) gives 68/276 versus 11/279 for leaving early, RR 6.25. The [same review's bias assessment](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=53) records 25 versus 11 lost. The [trial flowchart](https://www.center4healthandsdc.org/uploads/7/1/1/4/71142589/cook_et_al_results_of_rct_on_wrap.pdf#page=3) confirms 25 versus 11. No reconciliation to 68 was identified.

The trial separately reports 43 who did not receive the program. Adding 43 to 25 gives 68, but 68% of the 25 lost received no sessions. If zero sessions means nonreceipt, 17 belong to both groups and 51 distinct people met at least one condition. [Lean](WrapExit.lean) checks this allowing percentage rounding. The addition is a possible reconstruction, not evidence of how reviewers coded events. Nonreceipt and withdrawal answer different questions. A union on the intervention side alone is unsuitable as a symmetric withdrawal outcome.

At the [final assessment](https://www.center4healthandsdc.org/uploads/7/1/1/4/71142589/cook_et_al_results_of_rct_on_wrap.pdf#page=7), 220 and 228 completed interviews. Even using all randomized as denominators leaves only 56 and 51 absent. Final nonresponse can include skipped assessments and cannot identify permanent withdrawals.

## Long-term results with the other two rows held fixed

[Python](exit_rr.py) reproduces the random-effects risk ratios using Mantel–Haenszel centering for Q, DerSimonian–Laird variance and inverse-variance random weights. Other rows are Castelein (4/56 versus 5/50) and Mahlke (30/114 versus 52/102). RR below one means less attrition with peer support.

| Cook event counts | Pooled RR (95% CI) | Q | I² |
|---|---|---:|---:|
| Published 68 vs 11 | 1.34 (0.19–9.22) | 53.42 | 96.3% |
| Flowchart losses 25 vs 11 | 0.95 (0.32–2.83) | 14.73 | 86.4% |
| Absent at last visit 56 vs 51 | 0.75 (0.40–1.40) | 9.21 | 78.3% |
| Omit Cook | 0.53 (0.37–0.75) | 0.24 | 0% |

The [reviewers](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=32) already reported the omission analysis and suggested differences in attendance, facilitation and control exposure as possible sources of heterogeneity. Event coding alone strongly affects heterogeneity and moves the point estimate across one. Neither alternative retaining Cook establishes a clear difference. The other trials' definitions need harmonization before preferring a pooled estimate. This concerns retention, not relief of depression.

## Negative check on the earlier lead

The [hope and agency plots](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=103) use Cook Table 2 endpoint means and SDs. All four mean differences and intervals reproduce independently of the Table 3 inconsistencies. No propagation of the suspect hope odds ratio into these rows.

Review DOI 10.1002/14651858.CD010880.pub2, PDF SHA-256 7f9e5797be9b5186166df0ce5366f06372f56f4ef7725728f99e1356bdc865f6. Primary PDF hash in PEER.md.

[Do visit choice and outcome denominators change the conclusions?](PEER_SYNTHESIS.md)
