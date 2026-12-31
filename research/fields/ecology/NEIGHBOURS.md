# Could people keep the same inland neighbours as the shore moved?

> **Working reconstruction · open for review.** AI-assisted landscape analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20inland%20neighbours). The map measures access. People, rights and obligations are historical possibilities.

Imagine a family that leaves the children and some equipment with relatives near a stream. The collectors know a route to the shore. Over generations the collecting ground moves. One history ends with a different beach, different hosts and a new bargain about who may work there. In another the old route still gets people close enough to find the new ground by walking a little farther. The first history could change the politics of the community. The second could reinforce the value of knowing the same small stretch of country.

**On the southern Cape around 100,000 years ago, quite large changes in which sites survive could accompany modest changes in where people worked.** In a terrain reconstruction, two thirds of the inland area with persistent access needed different shore work sites over time. Yet more than half of that two thirds could keep the work within a kilometre of one high-water site. The entire inland area with persistent access in this scenario lies outside today's ocean to the precision reported here. Most of it sometimes depended on work sites now underwater.

## Start inland and look out to sea

I followed eleven snapshots from 105,000 to 95,000 years ago, one per millennium. I held each candidate inland base in place. It had to be at least five kilometres from the sea even at its closest and within a kilometre's walk of a possible watercourse. At each date I looked for dry work ground within one straight-line kilometre of connected sea. I then measured the shortest walk over dry ground from the base to any such cell. Here are the areas of **inland base land** that qualify, in square kilometres. The walking allowance is one way.

| Walk | Access at least once | Access at every date | Same work cell possible throughout | Access throughout using only work cells outside today's ocean |
|---|---:|---:|---:|---:|
| 10 km | 354 | 141 | 54 | 6 |
| 15 km | 694 | 526 | 179 | 55 |
| 20 km | 1,037 | 900 | 436 | 190 |

The last two columns ask separate questions about the third. A fixed work site could now be submerged. A succession of different sites could all survive. At 15 km, 75.8% of the area with access at least once had access at all dates. Of the area eligible at all eleven dates, 89.5% had at least one date when **every** reachable work cell was on ground now underwater. A search confined to present dry land would break many potential connections between inland and maritime activity.

Increasing the allowance also changes which bases enter the comparison. A 15 km trip each way with a load could be expensive enough to require an overnight stay. [A shorter trip from a near-shore base](REACHES.md) and [water transport](OARS.md) present different opportunities. These areas weight locations by their size. They say nothing about how many people walked each route.

## How far would the work have to shift?

At the 15 km limit I let each inland base choose the most favourable work cell at the highest sampled sea level. I then asked how far from that point people would ever have to go in a straight line to find work ground still reachable within the walking budget. The denominator is 525.60 km² throughout.

| Required displacement from high-water work cell | Lower bound | Upper bound |
|---|---:|---:|
| More than zero | 66.0% | 66.0% |
| More than 500 m | 33.4% | 37.4% |
| More than 1 km | 25.1% | 29.2% |
| More than 2 km | 17.6% | 20.2% |
| More than 3 km | 2.7% | 11.9% |
| More than 5 km | 0.0% | 2.4% |

The bounds describe the search on one map. They exclude geological uncertainty. For the lower bound I give the family every nearby target at other dates, even those it cannot reach. If every reachable high-water point still fails, a larger move is necessary. For the upper bound I require a route via that high-water point on every trip. I reserve 0, 0.5, 1, 2, 3 or 5 km of the walking budget for the last leg, up to the stated radius. If any split works, a larger move is avoidable. A direct route might succeed when every such detour fails.

At zero radius both searches agree. Even at the upper bound for one kilometre, at least 36.7 percentage points of the total could switch cells and stay local. A cell is roughly 380 by 460 metres. Adjacent cells could be part of the same beach. Two nearby coves could also be separated by a cliff or controlled by different families. The distances describe the best available choices across the whole period. They give no speed of movement, frequency of relocation or size of a social territory.

## Which conclusions travel?

- **The scale of work matters.** Widen the work strip to two kilometres and only 24.8% of the all-date area requires a switch. Reliance on now submerged ground falls to 47.9%. Staging a trip farther back and working at the tide line could leave very different records.
- **The geography is uneven.** From 23° to 24° E, just 11.8% of the qualifying inland area requires a switch. From 25° to 26° E all of it does. Leaving out each one-degree strip in turn gives regional shares of 58.5–72.6%. Strips classify bases, not destinations.
- **The shoreline is uncertain.** Following the low and high columns of the sea-level series separately gives 58.0% and 82.8% with access at every date among those ever in reach. The corresponding switch shares are 69.6% and 57.6%. Averaging four relief cells into one gives 68.4% switching under the central series. The [local Blombos comparison](TRANSECT.md) shows why even agreement between grid sizes can miss the true distance.

## What kind of coast does that suggest?

I would put a history of families repeatedly working familiar localities alongside neighbours farther inland ahead of one in which every lost landing forced a social rupture. The strongest reason to keep displacement in the picture is the regional variation. Where an old route became expensive, a family with rights elsewhere could move its work. A family without those ties might have to spend nights away, offer labour to a host or rely more on inland food. Falling sea level could also expose productive hunting country and draw households voluntarily.

There are independent reasons to take organised work at the coast seriously. At [Blombos around 100 ka](https://doi.org/10.1126/science.1211535) people prepared an ochre mixture with equipment including abalone shells. [At Klasies](ESTUARY.md) the balance of shell and stone changed considerably within a shelter. Neither observation locates the households that taught the work. [A documented resettlement in Alaska](CHENEGA.md) shows how teachers and suppliers can have different histories. It also shows how much assistance can matter when a community has to move.

The distinction matters for reconstructing competition. A family controlling a familiar route might have influence through hospitality or the capacity to exclude. A skilled visitor might negotiate a place on several crews. The map cannot tell us whether physical contests, inherited claims or obligations to relatives mattered most. An inland burial could belong to someone deeply involved in any of these arrangements. Geography alone would be a weak reason to give that person an inland diet, a particular facial shape or a particular ancestry.

## Reconstruction and checks

I used [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) and [Spratt and Lisiecki's global stack](https://cp.copernicus.org/articles/12/1079/2016/) with the [existing terrain reader](shelfarea.py). Central levels range from −34.36 to −17.26 m. The two other series follow published endpoints and are sensitivity cases. Base areas use latitude weights in 20–26° E, 33–37° S with a half-degree search buffer. The [drainage calculation](drainage.cpp) uses modern relief. A potential channel drains at least 100 km² and stays at least one kilometre from the sea. It could be dry or salty. Sea enters from the south. The [walk](reaches.py) uses four directions with longitude scaled at 35° S. At peak sea level the dry network is smallest, so a route then to a target eligible at all eleven dates works at all sampled levels. The map omits slope costs, sediment movement, tides, predation, carrying loads and restrictions on passage.

Run [replay_neighbours.sh](replay_neighbours.sh) with sh, curl, sha256sum, g++, uv and Lean via elan. The script checks two data digests and can reuse a CAPE_DATA directory. [Analysis](neighbours.py) · [all scenarios](neighbours.txt) · [tests](test_neighbours.py) · [Lean](Neighbours.lean). Tests compare the route search with all-pairs paths on small terrains and check both bounds against exhaustive choices. Lean checks the zero-radius equivalence and majority arithmetic conditional on the supplied bounds.
