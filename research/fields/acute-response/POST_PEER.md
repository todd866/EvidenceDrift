# Did telephone support prevent new cases or help existing symptoms resolve?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPOST_PEER.md). Please use public evidence only.

[Dennis et al., BMJ 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2628301/) tested an offer of proactive mother-to-mother support soon after birth. The randomised comparison supports fewer positive screens at week 12. The published margins alone cannot even tell us the direction of the difference in **new** positive screens. This matters if a service intends to offer the programme specifically to mothers below threshold.

## Keep the starting state

Table 1 puts 131/349 in the intervention arm and 144/352 controls above the primary Edinburgh Postnatal Depression Scale threshold (>12) at baseline. That is 275/701 (39.2%). At 12 weeks, 40/297 versus 78/315 were above it. The 613 followed up in the abstract include one more person than the 612 contributing to this comparison. The [PMC text and tables](https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC2628301/unicode) agree on 315 controls for this outcome.

Here are two synthetic reconstructions. Fix 20 baseline positives missing per arm and 32 versus 17 baseline negatives missing. This choice illustrates feasibility. It is not an estimate of actual attrition by stratum.

| Reconstruction | Newly above threshold, peer vs usual | Still above threshold, peer vs usual |
|---|---|---|
| A | 10/186 vs 50/191 | 30/111 vs 28/124 |
| B | 30/186 vs 15/191 | 10/111 vs 63/124 |

Both recover every indicated baseline and week-12 count. [Lean](PostPeer.lean) verifies feasibility for every new-positive count from 0 to 40 and 0 to 78 respectively, and the opposite signs above. The result concerns those margins, without fitting individual trajectories, continuous scores or adjusted regressions. It implies neither harm nor absence of benefit. The missing table is baseline status by week-12 status including losses, separately by assignment. A threshold crossing cannot date onset of a clinical episode.

## Keep the endpoint

The [Cochrane abstract](https://pubmed.ncbi.nlm.nih.gov/23450532/) highlights one telephone trial with RR 0.54. [The full review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11936315/) separately reports a diagnostic comparison (analysis 10.11). [Recalculation](post_peer.py) from the trial with log-Wald intervals gives

| Week 12 | Peer | Usual | RR (95% CI) | Absolute difference favouring peer |
|---|---:|---:|---:|---:|
| EPDS >12 | 40/297 | 78/315 | 0.54 (0.38–0.77) | 11.29 points |
| Short interview diagnosis | 14/297 | 23/315 | 0.65 (0.34–1.23) | 2.59 points |

If the same participants completed both measures, at least 81 of 118 positive screens lacked a positive interview. Whatever the overlap, the rate of screen-positive/interview-negative results was 3.99 to 16.01 percentage points higher in controls. These are logical bounds on observed differences. The abbreviated telephone interview was unvalidated, as the authors explain. Neither measure adjudicates the other. The intervals alone do not test a difference between effects.

## Keep the relationship

The intervention section reports 219 activity logs among 328 documented starts in 349 assigned mothers. Of 1,921 recorded contacts, 641 were answering-machine messages and 151 were unsuccessful attempts without a message. At least 41.2% involved no live exchange. A message could still matter. The six counts listed sum to 1,920 if treated as disjoint, so retain the published denominator and avoid assuming a complete partition.

The programme requested at least four contacts and allowed adaptation thereafter. Distress could change how often a volunteer called. A service rewarding logged contacts would pay for attempts while remaining blind to whether a mother found someone she could confide in. For replication, distinguish attempted outreach, reciprocal conversation, participant-initiated contact and whether further contact was wanted. The trial cannot tell us which of these to optimise.

[What happened when another trial reported both starting groups?](PONDER_FLOW.md)
