# What could a meeting place transmit across different political economies?

> **Working model · open for review.** A constructed example of coordination and recovery. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Exchange%20calendars).

**A shared institution could preserve a relationship among schedules while leaving each community's internal calendar intact.** A fishing crew waits for a tide. A household releases grain after meeting its own obligations. Carriers need labour from several families. Hosts can convene a gathering only when their own members agree. In the example below, changing the timing of a single commitment can more than double the chance that all four are ready together.

This develops an idea from the workshop's [collective phase transmission](https://github.com/todd866/workshop/blob/bcbe4f47ce39b5a9291aa03b385054b29b44d186/checks/shared-clocks/CLOCK_RAY_IMPRINT.md) and [competition for one opportunity](https://github.com/todd866/workshop/blob/bcbe4f47ce39b5a9291aa03b385054b29b44d186/checks/shared-clocks/CLOCK_RAY_BEAT.md). Here a messenger or host deliberately corrects errors. We assume a remembered target, a shared unit of time and transferable reports. This does not derive spontaneous attraction in the spring model or demonstrate prebiotic inheritance.

## An example where every three-group comparison misses the organisation

Each group's timing is an offset from 0 to 10 on a repeating eleven-slot calendar. The groups are ready when their respective offsets fall in the first **one, two, three and four** slots. These windows represent constraints on participation. They do not model full political systems. Assume the exchange needs simultaneous contributions with no storage or substitute suppliers.

Let the first two groups report the sum of their offsets modulo 11. The other two do likewise. Let R be the first report minus the second modulo 11. Hold R fixed and sample uniformly among compatible states. Any three offsets determine the fourth uniquely. Every triple therefore occurs exactly once among 1,331 states, whatever R is. Every single and pair distribution also stays the same across choices of R. The four groups retain their different individual availability rates.

| Organisation | Simultaneous opening |
|---|---:|
| Independent uniform timing | 24 / 14,641 |
| R = 2, 3, 4 or 5 | 0 / 1,331 |
| R = 9 | 6 / 1,331 |

The best relationship gives **2.75 times** the independent rate. We selected it after enumerating the eleven possibilities. Relative to a uniformly random target, enforcing an arbitrary relationship has no average benefit. The result concerns simultaneous snapshots. A record of messages, adjustments, time series or completed four-way events could reveal the difference.

![Joint availability by residual and robustness under repeated shocks](gulfphase.png)

## Recovery requires information before everyone arrives

Suppose a host remembers R = 9. On receiving both reports, request one group to advance or delay its commitment by one slot, whichever shortens the circular error. It takes at most five successful adjustments to reach the target without further disturbances. If reports can be exchanged **only at a successful four-way meeting**, the four blocked relationships cannot initiate that correction unaided.

There is a political choice hidden in the arithmetic. One group could always be asked to move, or the obligation might rotate by agreement. Either choice gives the same recovery rate if compliance is costless and the choice ignores private offsets. A fixed payer bears every disruption. An evenly random choice spreads expected adjustments four ways. Unequal power can therefore disappear from the aggregate record of successful exchanges.

In the noisy illustration each round offers a correction with probability one half. Afterwards a disruption with probability one tenth redraws one group's offset uniformly. The stationary target probability is 60.9%. Joint availability rises from 1.64 to 3.47 per thousand, **2.11 times** independence. This assumes a uniform starting distribution conditional on R. For fixed R a correction translates one coordinate by a common amount, a bijection onto the next class. A uniform redraw also preserves uniformity within each resulting class. A single trajectory with no disruptions need not sample those classes uniformly.

## Implication for the archaeological record

In a [network with alternative meeting places](GULFRELAY.md), families might move to a new landing and take the rule with them. If reports instead depended on relationships with specific hosts, a physically adequate landing might remain unusable. A copied convention could persist even when boats, cargo and participants changed. Recovering a collection of bilateral exchanges, even perfectly, would leave this particular coordination rule unidentified. The [coastal loss calculation](GULFTRACE.md) considers the further difficulty of recovering those exchanges.

Run `sh replay_gulfphase.sh` here with uv and elan. [Code](gulfphase.py) enumerates 14,641 states and solves an eleven-state Markov chain. [Tests](test_gulfphase.py) check all targets and payers, bijections within classes, and a long-run distribution against the stationary solution. [Output](gulfphase.txt) includes disruption sensitivities. [Lean](GulfPhase.lean) checks unique completion for the last coordinate and the one-step contraction. No archaeological parameters were fitted.

[Who changes their plans when a market fails?](GULFLEARN.md) examines learning without a prescribed target, participation costs and succession.
