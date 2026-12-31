# Could a crew walk away from a powerful host?

> **Working reconstruction · open for review.** AI-assisted landscape analysis and hypothetical access rules. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20water%20access). The routes are modelled. No household, claim or water supply is inferred from a grid cell.

[What did a boat change for the crew?](OARS.md)

Imagine a family that has fallen out with the people who usually receive them near a landing. A relative offers another camp two kilometres away. The children can sleep there and the adults can still walk to the same stretch of shore. But both camps draw water from the same river. The value of that invitation depends on who can refuse access upstream, how far the family can carry water and whether the river still runs.

**Local dependence and widely dispersed power can coexist on the same coast.** In a reconstruction of the southern Cape around 100,000 years ago, almost nine tenths of the reachable shore work area depends on a single modelled drainage outlet at a five-kilometre walking limit. Different stretches depend on different outlets. Removing the most consequential one disconnects just 5.2% of the region's reachable area.

I would give more weight to a coast with many local hosts and overlapping reasons to keep relations open. A family could have considerable influence over a particular trip while depending on another family a few days later. A regional authority could still emerge through control of crews, safe passage, stored supplies or a coalition of hosts. Geographical scarcity alone leaves a lot of organising to explain.

## What counts as another option?

I used [the Cape map, walking rules and drainage reconstruction](REACHES.md). A possible base has a route to the sea within five kilometres at all eleven sampled dates from 105,000 to 95,000 years ago. It also has a route of at most one kilometre to a potential water source. The central rule requires at least 100 km² draining through the source and a minimum one-kilometre separation from the sea. At the 100,000-year snapshot I followed each source downstream to its first grid cell in connected seawater. Two sources share an outlet when they reach the same sea cell.

For each piece of work ground in the first kilometre of the shore, I kept every combination of qualifying base and source within the walking budget. The budget in the table applies to the walk between base and work ground. The water trip is separate. All percentages use the area reachable at that budget.

| Alternative available for the same work ground | 5 km walk | 10 km walk |
|---|---:|---:|
| Total area in reach | 191.6 km² | 313.8 km² |
| At least two candidate base cells | 96.5% | 98.6% |
| Two bases at least 2 km apart | 60.4% | 73.4% |
| Two water points at least 2 km apart | 44.0% | 60.3% |
| Two such water points but only one outlet | 33.0% | 28.0% |
| At least two outlets | 11.3% | 32.6% |
| Two outlets at least 2 km apart | 8.0% | 28.1% |

The first choice is easy to overcount. Adjacent grid cells can be parts of a single camp. Even after requiring two kilometres of separation, about three quarters of the ground with two widely spaced water points at five kilometres depends on a single outlet. Someone who could exclude visitors from one pool would have different leverage from a coalition able to exclude them from a river system.

The ten-kilometre column includes new work ground. Following just the ground that originally depended on a single outlet, **about 34% gained an alternative outlet** when the walking limit doubled (29.98 divided by 88.67). The rest still depended on the original one. This matters for households that could arrange a longer day away from children, stay overnight or recruit help carrying supplies. A boat could change the options again. No sailing routes enter these results.

## How wide a coalition would matter?

Suppose access to every water point draining to a chosen outlet is withdrawn. People can still cross that land. A work cell is lost only when every outlet supporting it is withdrawn. I searched for the combination that would remove the most area at each number of closures, allowing the combination to change with the number. The model puts no cost on organising distant closures.

In the central five-kilometre case, 25 outlets serve the region. The most consequential pair removes 10.31%. The best ten remove 47.30%. **Eleven can remove 51.67%.** These are counts of outlets. One household could control several. Many households could share one. The calculation measures how widely exclusion would have to extend under a particularly strong rule of control.

| Drainage cutoff and minimum distance from sea | Area in reach at 5 km | Outlets | Area with a second outlet | Fewest closures removing half |
|---|---:|---:|---:|---:|
| 25 km² and 1 km | 302.8 km² | 42 | 23.1% | 18 |
| 100 km² and 1 km | 191.6 km² | 25 | 11.3% | 11 |
| 500 km² and 1 km | 48.3 km² | 6 | 0% | 3 |
| 100 km² and 3 km | 73.8 km² | 12 | 0% | 6 |

The most restrictive cases concentrate influence over a much smaller territory. The strongest challenge to the local dependence account comes from combining small channels and longer journeys. With a 25 km² cutoff and a ten-kilometre walk, 54.9% of reachable ground has more than one outlet. On the coarser grid this falls to 47.1%. A majority claim would be fragile. On that same coarse grid the central five-kilometre case still takes eleven closures to disconnect half, while the share with an alternative falls to 6.4%.

## Who could help after a bad season?

Imagine each outlet has a one-half chance of becoming unavailable. This is a thought experiment about shared risks, with no estimate of drought frequency. Under independent failures, the central five-kilometre case loses 47.2% of its area on average, with a standard deviation of 10.3 percentage points. If every outlet fails together half the time, the corresponding figures are 50% and 50 points. **A modest difference in average access conceals an enormous difference in the usefulness of distant allies.**

A household can prepare for a local quarrel by maintaining [relationships with other hosts](HOSTS.md). A region-wide failure may require stores, a different food source or somewhere much farther away. [Recruiting crews across households](CREWS.md) could help in either setting. Who deserves prestige under these conditions? Someone who negotiates an invitation might save the trip. Someone who wins a fight might protect a claim or make future visits dangerous. This landscape permits both [histories of competition](../face/CONTESTS.md). It supplies no measurements of blows, protection or reproductive advantage.

## What the terrain misses

These are hypothetical drainage paths on fixed relief. A channel can be saline, seasonal or dry. Springs and containers could make a river unnecessary. Separate outlets can share a drought or political authority. Two tributaries of one river could have completely independent hosts. A grid cell and a true estuary can differ considerably in size. The outlet grouping is one way of making failures coincide. It gives no direct measure of defensibility. Area weights also treat a dangerous cliff and a productive collecting ground equally. If a few landings supplied most of the food, control of those places could matter much more than the regional percentages suggest.

The [comparison of fishing and storage](FISHSTORE.md) raises a question for the next field comparison. Could people actually move their work after a refusal? The most informative record would connect a dated change in access or channel reliability with shifts in the locations where people repaired equipment, prepared food and received visitors. An intact landing, abandoned despite continued productivity, would be especially interesting if the same work resumed beside a different source.

## Reproduce

Run `sh replay_bypass.sh` here with curl, sha256sum, g++, uv and elan. The [runner](replay_bypass.sh) checks the two [terrain inputs](shelfarea.py) or reuses a CAPE_DATA directory. [Drainage](drainage.cpp) optionally returns the downstream neighbour of each cell. [Python](bypass.py) retraces the [base model](reaches.py), enumerates local routes and groups work area by sets of outlets. [Output](bypass.txt) includes two grids and the central series' lowest and highest seas. The final three columns give the threshold number of outlets and the greatest percentages disconnected immediately below and at that threshold.

The optimisation sweeps eastward, crediting a group once its last outlet has been considered. It retains only decisions still relevant farther east and the best area at each closure count for those decisions. A separate mixed-integer solver checks the two values bracketing half. For independent fair failures the probability that two groups both lose access is 2 raised to minus the number of outlets in their union. Summing the resulting covariances gives the variance above.

[Tests](test_bypass.py) compare small cases with exhaustive searches, check path lengths against a separate graph implementation and verify the shared-risk calculation. [Lean](Bypass.lean) checks that adding routes cannot create dependence on a fixed set of closures, that irrelevant decisions can be forgotten, and that the stated bounds imply the eleven-outlet threshold given monotonicity. It does not verify hydrology, the numerical solver or past political arrangements.
