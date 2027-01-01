# Can the model find dry ground at Klasies River today?

> **Working landscape audit · open for review.** AI-assisted check of the [earlier shore reconstruction](CAPEWALK.md). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20depth). Local depth soundings would be particularly valuable.

[A comparison with earlier distance estimates](CAPEDEPTH.md) finds a kilometre-scale jump near 49 m depth that depends on six terrain cells.

**At today's sea level, 55% of the ground selected as dry and near the sea by the unadjusted model overlaps water on a satellite map.** That is a serious problem for interpreting apparent inundation. Once the model follows the modern coast, a mostly submerged collecting area remains plausible around 100,000 years ago. A precise percentage depends on the shape of the shallow seabed and the local water level.

## Where the disagreement occurs

Within 5 km of the first published cave position, 446 elevation cells have centres inside the circle. The [NOAA source identifiers](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/docs/1.2%20ETOPO%202022%20User%20Guide.pdf) assign 251 to FABDEM (10) and 195 to GEBCO 2022 (1). Of the latter, 31 have positive elevations. Sixteen of those are entirely covered by connected water pixels in WorldCover. Every corresponding block of 225 Copernicus elevation samples reads zero. No FABDEM cell meets that conflict definition.

The disagreement sits on the GEBCO side of the join. The source identifier alone cannot tell us whether the cause was an input grid, interpolation or the way sources were combined. Copernicus flattens water. A zero there does not measure sea depth. The products need not be independent.

## How much changes when the waterline fits?

I interpolated the terrain from 15 to 3 arcseconds so each calculation uses the same smaller cells. Interpolation adds no soundings. I kept the original search rule, dry ground within 1 km of a marine cell centre and reachable within 5 km from both reported cave positions. The percentages below count satellite water pixels within that footprint.

| Profile near land | Today | 100 ka, sea 9.29 m lower | 100 ka, sea 19.49 m lower | 100 ka, sea 36.28 m lower |
|---|---:|---:|---:|---:|
| Unchanged elevations | 55.0% | 67.7% | 88.3% | 100% |
| Steep at first, rejoin at 20 m | 1.2% | 19.0% | 80.9% | 100% |
| Straight, rejoin at 20 m | 1.2% | 43.8% | 87.5% | 100% |
| Shallow at first, rejoin at 20 m | 1.2% | 66.4% | 88.9% | 100% |
| Three profiles rejoining at 40 m | 1.2% | 12.8–93.4% | 51.4–99.9% | 100% |

The middle ancient column is the central [global sea-level estimate](https://doi.org/10.25921/rd66-5820). The others use its reported endpoints at the same age. These are scenarios. The improved modern match is expected because the profiles use that waterline as input. Subtracting today's 55% from the ancient percentages would compare different patches of ground.

For each north–south column I start just beyond the southernmost land cell and connect to the first offshore grid centre at least 20, 40 or 60 m deep. Between them I multiply the depth there by the square root, first power or square of the fractional distance from shore. A cell counts as marine when most of its 100 satellite pixels are connected water and it connects south through such cells. The model closes landward inlets, sets land elevations to at least one metre and leaves deeper terrain beyond the joining point unchanged. Straight transects across an irregular coast can miss reefs and channels.

## Which scenarios deserve weight?

I would start with the 20 m profiles. They change the smallest strip and preserve more offshore information. The straight profile moves the 20 fully water-covered GEBCO cells with depths above zero and up to 20 m by an average absolute 0.55 m. The two curved profiles move them by 2.34 and 3.09 m. This checks agreement with the source grid, without establishing the true profile. The straight profile puts the central 100 ka shore about 1 km away.

At 108 ka and 44.48 m below present, all six profiles tied at 20 or 40 m give 100% modern water coverage and a shore about 2.48 km away. They largely retain the same deeper terrain by construction. Extending the replacement to 60 m can move that shore beyond 7 km and leave the search empty. The most extreme profile changes the original 40–60 m depth band by nearly 40 m on average. I give it little weight. Empty searches appear as −1 in the output.

For [shell processing](CAPETRANSPORT.md), a separated cave and collecting ground remain a plausible history. Under higher water, the surviving land could also include much of the working area. The missing evidence that would most change this comparison is a local seabed survey across the first few kilometres, followed by a reconstruction of erosion and deposition. We cannot count lost sites from water coverage.

## Sources and replay

[Site locations, scenarios and routing](CAPEWALK.md) follow the earlier comparison. [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) supplies elevations and source labels. Derived aggregate analysis of ESA WorldCover, © ESA WorldCover project, contains modified Copernicus Sentinel data (2021). [WorldCover v200](https://doi.org/10.5281/zenodo.7254221), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[Copernicus DEM attribution](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

Run `sh replay_capealign.sh` here with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_capealign.sh) checks five source hashes. [Code](capealign.py), [all runs](capealign.txt) and [tests](test_capealign.py) cover registration, depth interpolation and the modern comparison. Each check row gives join depth, power, depth band upper limit, cell count, mean absolute change and maximum absolute change in metres. [Lean](CapeAlign.lean) checks that the rounded present-day percentage implies a wet majority in the 1,277-cell baseline footprint.
