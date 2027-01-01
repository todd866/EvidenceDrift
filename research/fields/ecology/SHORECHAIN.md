# Could a craft reach several inland communities while all its shore sites went underwater?

> **Working reconstruction · open for review.** AI-assisted terrain analysis with invented social histories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20shore%20traditions).

Imagine a family that teaches visitors how to repair a net. A marriage opens another stretch of coast to a pupil. Much later the same practice reaches a third community through its neighbours. People inland could hold the knowledge even if every shore workplace in our sample now lies under water.

**Where successive groups could work changes the chance of losing the entire shore record, even when the average number of sites left on land stays exactly the same.** In a southern Cape reconstruction around 100,000 years ago, that chance is 39% for a tradition tied to one district and 16% for one free to move across the region. Both leave an average of 1.62 of eleven sampled workplaces on land.

This is a reason to take local chains of teaching seriously alongside long journeys. A chain could grow through repeated access to neighbouring communities and leave few accessible workplaces. It could also transmit a practice without a large movement of people. [Family histories](../diversity/LINEAGES.md), [work and status](../face/SHORESTATUS.md) and [inherited skeletal variation](../face/VAULTHEEL.md) could each change on a different timetable.

## What moved?

I divided the [Cape terrain model](SHELFAREA.md) from 20° to 26° E into 24 equal longitude strips, about 23 km across at 35° S. At each of eleven snapshots from 105,000 to 95,000 years ago, I sampled one workplace within a kilometre of the modelled sea. Start in a random district. Within each district choose independently by eligible land area at each date. The tradition persists by assumption. A thousand years separates snapshots, so a change of district can represent many short transfers.

Each district has one hypothetical inland host community. At each snapshot it has a 50% chance of receiving the practice if the workplace is in that district. Transfers are independent given the itinerary. Count distinct recipients ever reached, even if a practice is later lost. This deliberately simple rule makes access important. It omits secondary spread inland and any chance of reaching several hosts directly from one beach.

| Access across snapshots | All workplaces underwater today | At least three recipients | Both events | At least three given all underwater |
|---|---:|---:|---:|---:|
| Stay in one district | 39.1% | 0% | 0% | 0% |
| Step to a neighbour | 29.3% | 82.2% | **21.9%** | 74.8% |
| Redraw district with 25% probability | 28.2% | 49.5% | 12.3% | 43.7% |
| Redraw every time | 16.2% | 95.5% | 15.4% | 95.5% |

A step goes east or west with equal probability. An outward step at an edge stays put. Redraws are uniform and can return to the same district. All rules give identical district probabilities at each date. Nearby districts often share exposure to drowning. Staying within such a stretch can hide many successive workplaces. A free redraw more often reaches at least one place still on land.

For the local and fully mobile extremes, the histories that leave **any** dry workplace average 2.66 and 1.93 dry observations respectively. A survey counting distinct traditions could overrepresent mobile ones. Counting repeated appearances of the traditions it finds could make local ones look more persistent. Both histories lasted the same length of time.

## When the result changes

* With a **10% transfer chance** per snapshot, the joint chance falls to 1.23% for steps and 1.30% for free redraws. Multiple recipients become rare. At 50%, changing district widths to about 11 or 46 km, shifting boundaries half a district or doubling grid spacing keeps the central advantage for steps.
* At the **lower water endpoints**, the joint chance is 70.8% for steps and 81.6% for free redraws. Almost every shore is difficult to observe, so reaching more communities matters more. At the higher endpoints it is 1.43% versus 0.13%. These are stress tests using all eleven endpoints together. They are not probabilities for the ancient sea level.
* Allow work within **two kilometres** and the central joint chances become 3.14% and 0.60%. What people carried to [inland bases](NEIGHBOURS.md) matters enormously.
* If only 10% of dry observations are independently detected and submerged sites are inaccessible, the chance of finding nothing becomes 85.9% for fixed and 84.9% for freely moving traditions. Poor recovery can nearly erase the contrast. Submerged archaeology, sediment movement and repeated deposits in one shelter could change it again.

The percentages describe the imposed histories. They give no estimate of the prevalence of net repair, swimming or seafaring. The same geometry could hide shore gathering on foot. A host receiving instruction is also different from a host raising children with a newcomer. To infer descent would require evidence about family formation and survival across generations.

## Calculation and checks

I used [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) with the [Spratt and Lisiecki sea-level stack](https://cp.copernicus.org/articles/12/1079/2016/) and the [existing fixed relief assumptions](CORRIDORS.md). Once the area fractions are calculated, probabilities are summed exactly over itineraries up to floating point error. At each step, move probability between districts and multiply by the local fraction now under connected seawater. To count recipients, repeat while forbidding successful transfers outside each possible set of zero, one or two recipients. Subtract the repeated counts of smaller sets before taking the complement.

Run `sh research/fields/ecology/replay_shorechain.sh` with curl, sha256sum, uv and Lean via elan. The [runner](replay_shorechain.sh) verifies both source hashes. [Code](shorechain.py) and [output](shorechain.txt) use level columns 0, 1 and 2 for central, lower and upper. Joint rows give grid spacing, level column, radius, width, offset and transfer chance followed by probabilities for steps, 25% redraw and full redraw. [Tests](test_shorechain.py) compare the calculation with exhaustive enumeration on three districts and four dates. [Lean](ShoreChain.lean) checks the counting identity for 24 recipients and a sampling inequality. Neither check validates the historical assumptions.
