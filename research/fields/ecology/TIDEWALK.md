# Who could wait out the tide?

> **Working landscape model · open for review.** AI-assisted simulation of hypothetical past water levels. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Tidal%20travel%20times). Unsuitable for navigation or planning any crossing.

A family carrying stone to a freshwater stop could have known exactly where to walk at low tide and still needed somewhere to wait when the water returned. If flooded ground now hides the best stopping places, the surviving landscape could give us a misleading picture of who had access to the route.

**In one model of the Murujuga plain, every place that allows a one-hour stop around high tide for a slower party lies at or below today's mean sea level.** A modest increase in travel speed opens many higher alternatives. This is a result about changing access under particular assumptions. We have no evidence that a specific family made this journey or camped along it.

## A land connection can be brief

The [earlier reconstruction](ISLANDCUT.md) found a dry connection on the regional grid at a water level of −12.75 m. Here the water rises 3.7 m from that low to a high of −9.05 m. I chose this example to put high water just below the published basin sill of roughly −9 m. The five-centimetre difference is much smaller than the uncertainty in reconstructing the landscape. The range comes from a modern comparison at King Bay in [Benjamin and colleagues](https://doi.org/10.1016/j.quascirev.2026.110307). The ancient tides are unknown.

I start the clock at high water on the Rosemary Island upland and ask how soon a party could reach an upland west of Flying Foam Passage. The [mapped stone sources and finds](OFFSHORE.md) motivate the general direction. The two endpoints are landscape proxies. The calculation excludes the final descent to a spring.

| Low water relative to present mean | At 3 km/h | At 4.5 km/h |
|---|---:|---:|
| −14 m | 12.6 hours | 9.2 hours |
| −13 m | 19.3 hours | 13.9 hours |
| −12.75 m | 19.9 hours | 14.4 hours |
| −12.5 m | 20.5 hours | 15.0 hours |
| −12.3 m | 21.0 hours | 15.5 hours |

All rows use the same 3.7 m range and 12-hour cycle. Elapsed time includes any waiting. A trip taking more than 12 hours from this start crosses another high water. It need not involve a long stop. In the central example a party moving at 1.5 km/h fails to arrive within three cycles. A 12.42-hour cycle instead gives an arrival at 36.7 hours within three longer cycles. These are scenario speeds, with no attempt to infer actual travel rates from the finds.

## Where could a party take a break?

Give the party two full cycles and require it to stay on one cell for the half hour before and after the middle high water. For every cell that stays exposed, calculate the earliest arrival from each end during a single cycle. Time reversal works here because the tide is symmetric and walking costs are identical in both directions. If both journeys take at most 11.5 hours, a party can spend the intervening hour there and still finish within 24 hours.

| Speed | Cells allowing the hour | Of those, cells above today's mean sea level | Longest possible stop centred on high water |
|---|---:|---:|---:|
| 2 km/h | 0 | 0 | No two-cycle path |
| 2.5 km/h | 1,090 | 0 | 92 minutes |
| 3 km/h | 63,171 | 17,861 | 301 minutes |

The contrast depends on the stop. At 2.5 km/h, if the party only needs to pass through at high water, 671 of 10,758 possible cells are above today's mean. Cut the tidal range to 2 m while keeping the same low, and even with the one-hour stop there are 3,341 such cells. The 30 m cells often touch one another. They cannot be counted as independent camps. Modern elevation also cannot tell us whether any archaeological deposit survives.

## What might change before the last path vanished?

Two groups using the same stones could face different costs if one could move quickly and the other needed time for children, loads or a longer rest. Reliable knowledge of a waiting place, permission to use it or access to a boat could matter well before an uninterrupted water barrier formed. Another possibility is that people carried the [stone](OFFSHORE.md) earlier, when the plain was easier to cross. The published finds do not date the journey closely enough to choose between these histories.

## How the calculation works

Water follows a cosine curve everywhere at once. Each cell has one interval of exposure per cycle. A step takes the full centre-to-centre distance divided by speed. Both cells must be available for that whole time. Diagonal steps also require the two side cells to be available. The search keeps the earliest arrival per cell because anyone arriving earlier can wait until the same departure time within that interval. At the next high water the search continues from every reachable cell still exposed. The [output](tidewalk.txt) also gives the other two endpoints, a no-diagonal comparison and buffers in minutes **on each side** of high water.

All exposed terrain is treated as traversable, with perfect foresight, no fatigue and no darkness constraint. The calculation excludes wading and vessels. Sediment, vegetation, freshwater pools, slopes, currents, changing local tides and past seabed relief could alter the paths. The apparent precision of the travel times describes the numerical model.

Run `sh replay_tidewalk.sh` here with curl, uv, g++ and Lean via elan. The [script](replay_tidewalk.sh) requests the same [hash-checked grid](islandcut.py) or reads grid.tif from ISLAND_DATA. [Python](tidewalk.py) sets up the scenarios. [C++](tidewalk.cpp) searches each cycle. [Tests](test_tidewalk.py) compare against explicit time steps on 150 small grids and check reversal on 50 others. [Lean](TideWalk.lean) checks the interval and stop inequalities for integer ticks. The terrain solver uses floating point and is tested separately.

Elevation data via Geoscience Australia and AusSeabed, [Lebrec, Paumard, O’Leary and Lang](https://doi.org/10.26186/144600), [methods](https://doi.org/10.5194/essd-13-5191-2021), CC BY 4.0. New aggregate model results.
