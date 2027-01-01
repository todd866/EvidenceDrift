# NICE doubled the dropout counts in a depression trial

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMORAD13.md). Please use public evidence only.

[Moradveisi et al. (2013), Results](https://doi.org/10.1192/bjp.bp.112.113696) report 5 dropouts from individual behavioural activation and 15 from sertraline. Each arm started with 50 people. The corresponding percentages were 10% and 30%. [NICE NG222 workbook B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) records **10 and 30 people**. [B3, figure 21](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=28) carries those numbers into the only study in this comparison.

| Discontinuation | Behavioural activation | Sertraline | Absolute gap | Risk ratio (95% CI) |
|---|---:|---:|---:|---:|
| Trial | 5/50 | 15/50 | 20 points | 0.33 (0.13–0.85) |
| NICE plot | 10/50 | 30/50 | 40 points | 0.33 (0.18–0.61) |

A reviewer checking only the risk ratio would miss this. Doubling both numerators preserves the ratio, doubles the absolute gap and makes the estimate look more precise. The direction and exclusion of 1 survive correction. The entries match a percentage-to-count error exactly. The extraction history is unknown.

## What happened to the completers?

In B1, Primary endpoint outcomes row 443, J and AR contain discontinuations. AN and BV give 40 and 20 completers. Yet Q and AY record 44 and 33 responders. Both counts exceed the workbook's completers. The trial explicitly reports response among **45 and 35** completers at 13 weeks. It required at least 50% improvement on both the clinician-rated Hamilton scale and the self-reported Beck inventory.

[Review B, pages 483–485](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=485) singles out this study for poor fit in the completer response network, describing one arm with as many responders as completers. Neither the trial nor B1 gives that equality. The model input and any reconciliation step remain unverified. We cannot attribute the poor fit to this error or infer a change to recommendations.

## How much does counting dropouts as treatment failures matter?

The same trial supplies all the events in figures 19 and 20. Holding those events fixed gives two different questions.

| Endpoint | Among completers | Among all randomised with missing counted as failures |
|---|---:|---:|
| Response | 44/45 vs 33/35 (+3.5 points) | 44/50 vs 33/50 (+22 points) |
| Remission | 41/45 vs 24/35 (+22.5 points) | 41/50 vs 24/50 (+34 points) |

Response risk ratios are 1.04 (0.95–1.14) and 1.33 (1.07–1.67), respectively. Remission favours behavioural activation under both calculations. Selection into completion can bias the first comparison. The second captures retention as well as improvement and reproduces the NICE plots even after fixing figure 21. Neither supplies the missing symptom outcomes. If all 15 sertraline dropouts responded and none of the five behavioural activation dropouts did, the response gap would be −8 points. Under the opposite extreme it would be +32. Remission stays positive even at the adverse extreme (+4 points). These are logical limits, not predictions.

[Workbook B4](https://www.nice.org.uk/guidance/ng222/evidence/b4-pairwise-and-nma-comparisons-for-review-questions-2.12.2-excel-400716158874), More severe rows 5–6, reports class-level pairwise values matching the reciprocal odds ratios and intervals from the all-randomised counts. This numerical agreement does not identify the network inputs. The original paper also reports continuous symptom analyses with baseline severity interactions. This audit concerns the binary endpoints.

[Checker](morad13.py) pins four NICE files, checks workbook cells and the network discussion, and recalculates log-scale Wald intervals. The paper counts and raster plot numbers were read manually. The trial reports a different statistical test for dropout. This finding arose during the [severity audit](FINITEB1.md) and does not estimate an error rate.
