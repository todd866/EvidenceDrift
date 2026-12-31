# Where could a family stay while the shore moved?

> **Working reconstruction · open for review.** AI-assisted terrain analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20drainage%20and%20shore%20routes). Dated river deposits and evidence of salinity would change this reconstruction most.

[Could people keep the same inland neighbours?](NEIGHBOURS.md)

[Could a crew walk away from a powerful host?](BYPASS.md)

Imagine a family that knows where to find water behind the dunes. The children learn to mend equipment there. A few adults go out early to gather food. They bring back what travels well. They may leave heavy waste and damaged gear beside the sea. Thousands of years later the water rises over the working ground. A researcher finds the camp and asks why people who seem to have spent so much time inland knew so much about the shore.

**On the southern Cape around 100,000 years ago, a substantial part of a coastal economy could have operated from ground we can still walk on.** In one terrain model, about 113 square kilometres of potential shore work ground now under water lay within a five-kilometre walk of possible bases on surviving land. We have no measure of how much of that area anyone actually used.

This makes two histories worth taking seriously together. People could repeatedly return to the same places for water, company and instruction. They could also move the work itself among beaches, estuaries and points of departure as the shore changed. A society could lose its landing places several times while retaining the people who knew how to organise a trip.

## What counts as a possible base?

I followed the [earlier shoreline reconstruction](CORRIDORS.md) between 20° and 26° E at eleven dates from 105,000 to 95,000 years ago. For this exercise, a base must stay above water, with a path of at most five kilometres to the sea at each date. It must also have a dry route of at most one kilometre to a fixed potential channel. The path to the sea may change. The path to the channel must work even at the highest modelled water level.

I traced where water would drain on today's relief, including the seabed. The central scenario requires at least 100 km² draining through the channel cell. That cell must remain at least one kilometre from connected seawater in a straight line. Both choices are assumptions. An estuary can carry salt much farther upstream. A large catchment can be dry, and a small spring can support a camp.

Of 1,811 km² with persistent walking access to the sea, **97 km² also meet the channel rule**. Roughly 74 km² of that remains outside today's ocean. A straight-line calculation instead gives 164 km² with both forms of access. The grid walk forbids diagonals, making oblique paths expensive. Neither calculation knows where a cliff, ford or safe landing was.

## How much work could disappear from sight?

At the 100,000-year snapshot, I took all dry cells within one straight-line kilometre of connected sea as possible work ground. The band covers 619.5 km². For each cell I asked whether at least one qualifying base could reach it over land. I repeated the search using only bases outside today's ocean. Distances below are one way.

| Maximum walk from base | Work ground in reach | Share of whole band | Share of reached ground now submerged | Of that submerged ground, share reachable from a surviving base |
|---|---:|---:|---:|---:|
| 5 km | 191.6 km² | 30.9% | 75.6% | 78.3% |
| 10 km | 313.8 km² | 50.7% | 75.7% | 81.2% |

![Two sections of Cape coast showing submerged work ground and adjacent candidate bases](reaches.svg)

The [map](reaches.svg) shows the central five-kilometre scenario in two windows, 21–23° and 23–25° E. Orange marks submerged work ground reachable from at least one dark green base. Each panel starts at the latitude printed at top left. The totals cover the wider region.

The first row gives 191.6 × 0.756 × 0.783 ≈ 113 km². This is roughly **18% of the entire work band**. Each cell counts once even if many bases can reach it. A base can have a beach within five kilometres and a different work site ten kilometres away. The model requires no boats. It also leaves 69% of the band beyond a five-kilometre walk from these bases. Temporary camps, drinking water carried in containers, springs and travel by water could all matter there.

## Which conclusion depends on the water supply?

| Minimum drainage area | Minimum channel distance from sea | Possible base area | Work band in reach at 5 km | Of reachable submerged ground, share linked to land bases |
|---:|---:|---:|---:|---:|
| 25 km² | 1 km | 217.8 km² | 48.9% | 85.1% |
| 100 km² | 1 km | 97.3 km² | 30.9% | 78.3% |
| 500 km² | 1 km | 17.0 km² | 7.8% | 75.9% |
| 100 km² | 3 km | 13.9 km² | 11.9% | 100% |

Whether families could cover much of the shore from enduring bases is highly sensitive to water availability. Across all four cases and two grid resolutions, most work ground within five kilometres of a base is now submerged. Most of that submerged area has a route to at least one base on surviving land. With the three-kilometre setback on the fine grid, every candidate base survives by construction of the resulting map. That row offers little independent evidence for continuity.

The [geological reconstruction for the Last Glacial Maximum](https://doi.org/10.1016/j.quascirev.2019.07.040) describes shallow river channels, wetlands and broad floodplains on the exposed shelf. It concerns a much later landscape. For the earlier period, allowing drainage to continue onto the modern seabed matters. Requiring the source itself to be above modern zero elevation reduces the straight-line central estimate from 164 to 137 km². Applying the lower and upper published sea-level series separately gives 102 and 190 km² respectively when offshore sources are allowed. The share of these candidate bases now submerged changes from 66% to 12%. The output separates those straight-line checks from the walking results, which use only the central sea levels.

## Who could promise access?

I would give greater weight to the households able to offer water, a safe place for children and somewhere to return after a bad trip. If usable channels were scarce, an inland host could have considerable influence over a crew with better marine skills. If small water sources were common, crews could bypass an unwelcoming host. In both histories the most visible surviving archaeology could be at a place where people shared meals and equipment. The same distribution could also come from inland families visiting the shore seasonally. A path cannot identify who invited whom.

What would help distinguish these worlds is a paired record of a water source and the work it supported. At a surviving base I would look for repeated provisioning, repair and evidence that learners were present. In the corresponding drowned area I would look for dated channels, processing waste and the early stages of the same production sequence. [Reuse and cleaning at a shelter](HEARTHS.md) and [loss of teaching opportunities during environmental change](REFUGE.md) both affect what could survive that comparison.

## How reliable are the paths?

I used [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) and the [Spratt and Lisiecki sea-level stack](https://cp.copernicus.org/articles/12/1079/2016/). The 15 arc-second cells span about 0.38 by 0.46 km here. I repeated the calculation after averaging blocks of four cells. The central five-kilometre share changes from 30.9% to 30.4%. This checks scale sensitivity while retaining the same relief errors.

The [drainage code](drainage.cpp) uses a [priority flood](https://www.sciencedirect.com/science/article/pii/S0098300413001337) from open grid edges, then routes each cell to its steepest lower neighbour among eight directions on the filled surface. Flats drain toward the cell that first reached them. Upstream areas stop at the padded window boundary. Relief stays fixed while the sea moves. This misses catchments beyond the grid, infiltration, changed dunes, groundwater, shifting channels and river incision. The sea connects from the southern boundary in four directions. The walks use four directions too, allowing the last step to end at sea. They ignore slope costs, vegetation and danger.

As a rough modern check, 12 of 14 selected stream locations fall within two kilometres of a modelled channel draining at least 100 km² on land, on both grids. About 24% of the modern five-kilometre coastal band falls that close on the fine grid. The locations are a convenience sample of named streams, including large rivers. They do not validate the submerged channels. The [code](reaches.py) records feature IDs and coordinates rounded to 0.001° from the [GeoNames South Africa extract](https://download.geonames.org/export/dump/ZA.zip), accessed 31 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Reproduce

Run `sh replay_reaches.sh` here with curl, sha256sum, g++, uv and elan. The [runner](replay_reaches.sh) verifies both input digests and can reuse a CAPE_DATA directory. [Terrain reader](shelfarea.py) · [full output](reaches.txt) · [tests](test_reaches.py) · [Lean](Reaches.lean). Tests check drainage conservation, a basin outlet, steepest descent, a barrier and a wet destination. Lean checks the straight-line endpoint inequalities and a lower bound given rounded shares. It does not certify water availability or human use.
