# Who gets taught when the boats move?

[Who could still get advice when the crew sailed?](ADVICE.md)

[How could a fisherman value independence and take orders at sea?](TEACHERS.md)

> **Working model · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Coastal%20apprentices). Every demographic and fitness parameter below is hypothetical.

A crew teaches a few young people each year. Some come from families that spend most days on the water. Others grew up with the people who defend access to the landing. Inland relatives take in children when the shore shifts. Imagine that an alliance changes who gets taught, while the numbers who move inland and back stay the same.

**Two such histories can give exactly the same population change in the first generation, then move in opposite directions.** In this example even a perfect count of the parental contributions from each occupation, pooled across destinations, would miss the difference.

## Two landings with the same traffic

Give three roles equal numbers of places. The table shows where ten units of parental contribution to each new role come from. Columns within each triple are water crew, coastal watch and inland households, in that order. Fractions describe the origins of inherited copies. A child can have parents from different roles.

| Next generation | Shared recruitment | Stronger inheritance of roles |
|---|---:|---:|
| Water crew | 5, 4, 1 | 8, 1, 1 |
| Coastal watch | 5, 4, 1 | 2, 7, 1 |
| Inland | 2, 2, 6 | 2, 2, 6 |
| Total from each origin | 12, 10, 8 | 12, 10, 8 |

In both cases four units flow inland and two back to the coast. The coast supplies a net surplus. What changes is the link between a parent's exposure and the child's. An exclusive apprenticeship rule could produce such a link. Residence, marriage or different survival to adulthood could produce it too. We model the link directly. We do not observe how anyone learned.

Suppose an inherited variant that adds facial reinforcement is costly on the water, valuable in recurrent contests at the landing and mildly valuable inland. Within each parental pool multiply the odds of the variant by exp(s), with s equal to −0.020, +0.026 and +0.004 respectively. Then mix the resulting frequencies by the table. Role sizes stay fixed. These are net reproductive effects per generation, deliberately large enough to see the dynamics. No gene, skeletal measurement or injury rate was used to set them.

| Generations from an initial frequency of 50% | Shared recruitment | Stronger inheritance |
|---|---:|---:|
| 1 | 50.043% | 50.043% |
| 20 | 50.70% | 49.52% |
| 100 | 53.40% | 46.79% |
| 200 | 56.71% | 43.52% |

With stronger inheritance, the water crew repeatedly supply most of their own successors. The cost on the water matters more to distant descendants. Following a random inherited copy back through the neutral recruitment table gives long-run origins of 44%, 36%, 20% under shared recruitment and 50%, 30%, 20% under stronger inheritance. The watch benefits most from protection but has less influence on future cohorts in the second history.

## Give the inland alternative its strongest benefit

Moving the largest benefit inland by swapping the two positive effects preserves their sum. After 200 generations the variant falls to **39.66% and 33.38%**. The inland population has too little influence here to offset the cost on the water. Conversely, keeping the original effects but letting the coast receive four units while sending two raises the endpoints to 61.43% and 53.09%. In this alternative each coastal row gets two inland units, the inland row gets one from each coastal role and the crew-origin difference between coastal rows remains zero or six.

* The counterexample needs opposing effects. With the crew cost removed and both benefits retained, all 21 positive whole-unit tables with the original margins and one inland unit in each coastal row give increases. At cost 0.020 only three give declines. At 0.030 all decline. These are counts of schedules, with no probability attached.
* The timing of political change matters. Spend 100 generations under each rule. Alternating every generation starting with shared recruitment gives 54.01%. Changing once halfway gives 50.03%. Reversing the starting order gives 53.99% and 50.11%. Even the total time under each institution misses something.
* Scaling all original effects to a tenth leaves the two fixed histories on opposite sides of 50% at 200 generations, now only 50.68% and 49.32%. Finite populations, drift, changing family sizes, mating structure and correlated traits could overwhelm differences this small.

## The arithmetic behind the change

For a fixed set of current frequencies the population mean after one step depends only on the column totals. The next step uses three separate frequencies. To see the feedback, multiply the three log effects in thousandths (−20, 26, 4) by a small common parameter. Differentiate frequencies at zero and divide by the initial frequency times its complement. Call the resulting responses c, g and i. Their initial values are zero.

Let d = c − g and V = (2c + 2g + i)/5. The 40/40/20 weights keep geography stationary when tracing ancestry backwards. V is an analytical aid, distinct from the equal-role mean reported above. Each step adds (68 + 2d)/50 to V. Shared recruitment resets d to zero. Strong inheritance sends d to 0.6(d − 46), which tends to −69. The long-run increments are therefore +1.36 and −1.40. Alternation from equal roles gives a two-step gain of 1.616. These are first-order results near neutrality. The table uses the full nonlinear recurrence.

## What might survive on a drowned coast?

At [Blombos](TRANSECT.md) a change in travel distance could have separated a shore camp from inland households. [Lamalera](CREWS.md) illustrates how crews can cross descent lines while retaining strong family clustering. [Brittany](BRITTANY.md) illustrates how much further dietary coverage can extend than genetic coverage. None supplies the ancient transmission table.

A productive coast could export descendants, recruit apprentices and reserve prestige contests for a few families at the same time. A population moving inland could carry a legacy of contests fought at a landing. The opposite history, inland conflict alongside coastal recruitment, deserves equal attention. To choose between them, the valuable evidence would connect childhood residence, kin in both habitats and injury by age within the same sequence of occupations.

The physical assumptions remain open. [Swimming and trim](../face/TRIM.md) give no established selection cost for a brow. [Contact simulations](../face/TAILS.md) find little protection in some severe trajectories. [Public contests](../face/CONTESTS.md) could persist after weapons change. The example extends the [two-role model](../face/ROLES.md) and cannot identify a person's politics, ancestry or fighting history from their face.

## Reproduce

Run `sh replay_apprentices.sh` with Python 3.11+ and Lean 4.36.0 via elan. The [runner](replay_apprentices.sh) compares [simulation](apprentices.py) with [output](apprentices.txt) and runs [five tests](test_apprentices.py), including finite differences under changing rules. [Lean](Apprentices.lean) checks the linear update identities, fixed gap and cycle arithmetic given the scaled recurrence. It does not certify the historical assumptions or floating-point simulation.
