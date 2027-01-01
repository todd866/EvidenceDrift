# Who can return a favour?

> **Working analysis · open for review.** AI-assisted counterfactual using public annual totals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Third-party%20reciprocity). The agreements, failures and payoffs are hypothetical.

Suppose a crew feeds relatives inland. Later those relatives help a third settlement, whose members in turn help the crew. Each place can depend on a wider range of skills even if no individual learns another trade. What would be lost if the crew had to collect from the original recipients?

**In one 17-year calendar, two agreements among three places each can support 18 potential transfers. One agreement among six can support 19.** Lose the largest agreement and the first arrangement keeps nine transfers while the second loses everything. The striking change comes from allowing a favour to come back through a third party. Making a larger group answer for breaches, while requiring each pair to exchange in both directions, yields only seven.

## What changes between these worlds?

Use the [seven-community series and source checks](CATCHTIMING.md) from [Table 1 of the 2018 bowhead sharing report](https://www.north-slope.org/wp-content/uploads/2022/03/Braund_AEWC16_Bowhead_Sharing_Report_5-23-18.pdf#page=9). Each year a place above its own median can match one below its own median. Ties sit out. A place can take part once per year. No distances, food quantities, preferences or storage enter. These are counts of possible matches. The calendar tells us neither actual need nor who helped whom.

Partition seven places into disjoint agreements, allowing places to sit out. Within each agreement everyone must give and receive at least once over the calendar. In one version every pair that exchanges must also reverse roles at least once. In the other, A can give to B and receive from C. There is no ledger, balance requirement or guarantee of later repayment.

| Largest group allowed | Each pair reverses | Third parties allowed | Retained after worst single failure in a maximum-total plan with third parties |
|---|---:|---:|---:|
| 2 | 7 | 7 | 0 |
| 3 | 7 | 18 | 9 |
| 4 or 5 | 7 | 18 | 9 |
| 6 or 7 | 7 | 19 | 0 |

All columns use the same public monitoring and discount of 0.75. The last column breaks ties in favour of retaining more. Failure removes an entire agreement without reassignment. This is a stress test applied after choosing a schedule. The probability of future failure does not enter the incentive calculation.

## Why these numbers are possible

Use the [landing game](LANDINGPACT.md) at net raid payoff two. Draw calendar years uniformly and independently forever. In assigned encounters the holder shares and the visitor leaves peacefully. A detected deviation ends cooperation across the agreement from the next draw onward. Everyone then withholds and raids in their scheduled roles. These fallback actions are mutual best responses. Payoffs add across encounters. Unassigned places have no choice that round.

For a member giving in a rows and receiving in b, cooperation gains four per giving row and two per receiving row relative to fallback. Withholding once gains two. Visiting peacefully already pays more than raiding a cooperative holder. Thus with discount d and probability h of a public signal after a breach, each member needs

    h d (2a + b) ≥ 17 (1 − d).

There are no false alarms. Undetected deviations have no effect on future play. Everyone still has to meet their own constraint. An especially well-connected member cannot simply donate its incentive to someone else.

At full detection six places can both give and receive. The seventh has no below-median year. Among the six, summing the smaller of the high and low counts each year gives an upper bound of 19. The [direct checks](test_sharedcredit.py) verify a schedule attaining 19 and two disjoint schedules attaining nine each against the original rows. Year zero means 2000 and place numbers follow [the extraction order](catchtiming.py).

Three active agreements would have to be three disjoint pairs. Only two possible pairs meet the incentive condition and they share a member. Thus at most two agreements operate. With at most 19 transfers, losing the larger leaves at most nine. These two bounds and the schedules establish the maximum total and maximum retained count independently of the optimiser.

If a single worst-case failure happens with probability p, the two illustrated plans retain 18 − 9p and 19 − 19p in expectation. The split plan wins above **10%**. This compares only those two plans at equal failure risk. The [Lean proof](SharedCredit.lean) checks the conditional bound and crossover for rational probabilities. It estimates no historical risk.

## What weakens the result?

* **Information.** If detection falls to 90%, three-place agreements support at most 16 and retain seven at that maximum. Six places together can still achieve 19. The program uses the equivalent full-detection discount 27/37 because its odds equal 0.9 times the original discount odds.
* **Definition of need.** With the local mean, the two reciprocity rules give identical maxima at each size tested. Groups up to four reach 39 and retain 13 at that maximum. Groups up to three can reach 35 and retain 22. Small deviations from a mean can dominate the comparison, as the [baseline audit](CATCHTIMING.md) shows.
* **Enforcement.** [Camera and Casari's experiment](https://doi.org/10.1257/aer.99.3.979) found selective punishment common among subjects. That challenges the assumption that everyone cuts ties after one breach. The experiment supplies no parameter estimates for these places. Overlapping kin groups, renegotiation and selective exclusion could all change the cost of failure.

For a reconstruction of coastal specialisation, the useful evidence would be a sequence linking who provisioned a crew, who later received help elsewhere, and whose access survived a dispute. A map of destinations alone cannot tell whether several routes depended on a single agreement. Nothing here identifies an institution in any of the named communities or in the Pleistocene.

## Reproduction

Run `sh research/fields/ecology/replay_sharedcredit.sh` from the repository root with curl, uv and elan. The [replay](replay_sharedcredit.sh) checks both source hashes, [results](sharedcredit.txt), tests and Lean. The [program](sharedcredit.py) enumerates all 877 partitions and uses binary optimisation within each group. It verifies feasible assignments with integer and rational checks. General optimality and infeasibility claims outside the direct bounds rely on the solver. Maximising each group's count separately is sufficient because adding a transfer cannot reduce the count left after removing any one group. Output pairs give total then retained when maximising total, followed by retained then total when maximising resilience.
