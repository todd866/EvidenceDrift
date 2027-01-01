# Where was the water relative to the caves?

> **Working reconstruction · open for review.** AI-assisted comparison of cave descriptions, depth contours and mapped coastlines. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20shoreline%20distance). Surveyed cave entrances and nearby tidal datums would help resolve the disagreement.
[A satellite check](SHOREWATER.md) puts Contrebandiers much closer to the field distance and changes the higher-water result for coarse cell centres. The central result persists.


**Two maps put Contrebandiers Cave more than twice as far from today's sea as the excavation report does.** The disagreement is large enough to matter when deciding whether people gathering near the ancient water could have met on ground that is still dry.

The [previous calculation](SHORECUTS.md) measured distance to the centre of an ocean cell. Here I estimate where water crosses between neighbouring elevations. I also classify present land with a separate coastline map. The central scenario still puts every potential meeting cell in the one-kilometre shore band offshore today. At the higher published water level, the coarse grid now allows a connected chain on today's mainland. The earlier coarse calculation missed that possibility.

## Start with the coast we can see

Distances below use the cave positions in the field papers. Relief estimates span both grid resolutions and both ways of splitting each square into triangles. Units are kilometres. A modern shoreline description can refer to a beach, tide line or different point on a cave. The published distances are approximate.

| Site and reference | Published | Relief contour | Mapped mainland edge |
|---|---:|---:|---:|
| [Contrebandiers today](https://pmc.ncbi.nlm.nih.gov/articles/PMC8478944/) | 0.25 | 0.67–0.79 | 0.79 |
| [El Mnasra today](https://doi.org/10.1371/journal.pone.0261282) | 0.50 | 0.87–1.02 | 0.92 |
| Contrebandiers to −20 m | 1.75 | 2.33–2.35 | — |
| Contrebandiers to −30 m | 2.50 | 3.00–3.10 | — |

The final two published distances are [Zilhão and colleagues' rough estimates for Contrebandiers, supplementary table S44](https://www.academia.edu/42736998/Last_Interglacial_Iberian_Neandertals_as_fisher_hunter_gatherers). Their estimates also use modern depth contours. They do not measure where waves broke 100,000 years ago. Their phase assignment partly uses relative shell abundance, so using these same estimates to explain shell abundance would risk circular reasoning.

The *change* in distance agrees better. Subtracting today's distance gives published increments of 1.50 and 2.25 km. On the fine grid one triangulation gives 2.334 − 0.666 ≈ 1.67 km and 3.068 − 0.666 ≈ 2.40 km. A common offset could partly cancel. We lack grounds to shift the whole coast by that amount. Substituting the regional inventory position pushes modern Contrebandiers to 1.93 km from the mapped coast, worsening agreement.

## Can four localities still connect on surviving ground?

Each party can travel five kilometres one way on dry terrain. The four localities can connect by separate meetings. For each of the seven ways of dividing them into two sets, some meeting cell must be reachable from both sides. I find the smallest width of shore band that allows this using meeting cells inside today's mapped mainland. The paths themselves can cross now-submerged ground.

| At 100 thousand years | Fine grid, 15″ | Coarse grid, 30″ |
|---|---:|---:|
| Lower water, −36.28 m | 2.59–2.63 km | 2.81–2.89 km |
| Central, −19.49 m | 1.42–1.43 km | 1.62–1.70 km |
| Higher water, −9.29 m | 0.47 km | 0.76–0.78 km |

Both sets of site coordinates give the same displayed widths. They differ in some counts. At the central level the fine excavation map has 71 shared cells within a kilometre of the water, up from 58 under the centre rule. Both maps leave zero on land. At the higher level 36 of 77 fine cells and eight of 20 coarse cells lie on the mainland. Those eight suffice to connect all four localities.

Across the eleven central snapshots from 105 to 95 thousand years ago, all eight combinations of grid, positions and triangle direction connect the four within one kilometre. None leaves any shared cells on the mapped mainland in that band. **At 1.5 kilometres, a mainland chain appears on three dates on the finer grid and two on the coarser one.** This half-kilometre change is comparable to the modern discrepancies. Widening a band cannot reproduce shifts in the terrain or paths. It illustrates the scale at which the inference changes.

A person who passed on news where shellfish were collected and one who waited until parties stopped inland could leave traces with very different prospects of discovery. The geography permits that distinction. It gives no frequency of encounters, no proof of simultaneous occupation and no direct estimate of what has been preserved.

## Checks and limits

I used [ETOPO 2022](https://doi.org/10.25921/fd45-gt74) with [Spratt and Lisiecki](https://doi.org/10.25921/rd66-5820) and the [existing site and route assumptions](TEMARAFAMILIES.md). The [GSHHS mainland line](https://www.ngdc.noaa.gov/mgg/shorelines/shorelines.html) comes from the full-resolution file in basemap-data-hires 2.0.0. The calculation uses Africa's outer boundary and omits islands. The two products can share underlying sources. Neither substitutes for a local survey or reconstructs erosion, tectonic movement or ancient deposits. Interpolation refines the distance calculation while travel and candidate locations remain on the original grids. Reported digits distinguish scenarios.

Run `sh replay_shoreedge.sh` here with uv and Lean 4.36.0. [Replay](replay_shoreedge.sh) checks input hashes for relief, sea levels and inventory and pins the coastline package. [Code](shoreedge.py) intersects triangles with the water plane along the connected ocean, measures distance to line segments and counts mainland crossings from the Atlantic. [Output](shoreedge.txt) uses scenarios 0, 1 and 2 for central, lower and higher water. [Tests](test_shoreedge.py) cover slopes, segment endpoints, coastal inlets and isolated low ground. [Lean](ShoreEdge.lean) checks cancellation of a common offset and a distance bound for unchanged meeting options.
