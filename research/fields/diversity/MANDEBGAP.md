# How far apart were the islands on the southern Red Sea route?

> **Working reconstruction · open for review.** AI-assisted comparison of southern crossings and island availability. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Southern%20crossing). Local soundings around the two most consequential banks would improve this comparison.

[What changes when the same travellers must come back?](MANDEBFLOW.md)

**Six legs of at most 3.6 km are possible in one reconstruction at 55,000 years ago. Together they span nearly 15 km.** Two of the five intermediate islands make the difference between staying under 4 km per leg and exceeding it. Both lie underwater today in the elevation grid.

[Lambeck and colleagues](https://doi.org/10.1016/j.quascirev.2011.08.008) describe short crossings near the Haycock Islands north of Bab el-Mandeb. On p. 3567 and in figure 24 they identify a brief opportunity near 55 ka and a longer one around 61–68 ka. Their study considers regional sea level, channel surveys and visibility. We ask how far a simpler global reconstruction gets us and which landings it relies on.

![Island routes at two minimum sizes and the longest required leg over a range of water levels](mandebgap.png)

Tan is exposed land at −72.26 m. Grey outlines mark modern zero elevation. Segments join the nearest dry cell centres on successive land masses. Gaps between segments on land imply travel across an island. Orange covers green where the routes coincide. The shaded range at right spans the short sea-level stack's 55 ka limits. Lines join sampled scenarios. The dotted line marks the paper's approximate 4 km comparison.

## Endurance versus repeat journeys

We minimise the longest leg, then the sum of legs among ties. At each step we can use any point on the next eligible land mass and leave from a different point. No cost is assigned to crossing land.

| Minimum island area and peak above the water | Legs | Longest km | Sum km |
|---|---:|---:|---:|
| Any dry cell | 6 | 3.58 | 14.77 |
| 1 km² and 5 m | 6 | 3.58 | 14.78 |
| 10 km² and 10 m | 4 | 4.12 | 14.11 |
| 50 km² and 20 m | 1 | 8.08 | 8.08 |

The last row takes the direct mainland gap farther southeast, outside the map. A party able to cross 8 km might prefer that shorter total. A group ferrying dependants or goods in stages could value reliable landing places, knowledge of conditions and help at the next shore. A feasible one-way dispersal places much weaker demands on coordination than a sustained exchange network. We have no observations of craft, traffic or political control here.

## Which stops matter?

The unrestricted solution uses a single-cell island. Excluding it barely affects the sum. In the 1 km² scenario the sequence runs from Africa through islands of 28.19, 6.47, 20.88, 3.34 and 40.92 km² to Arabia. We excluded each island in turn as a landing, allowing the entire path to change.

* Removing the third raises the longest necessary leg to **4.34 km**. Its highest modern grid cell is 35 m below sea level.
* Removing the fifth raises it to **6.18 km**. Its highest cell is 24 m below sea level.
* Removing any other one leaves a route with no leg above 3.63 km.

All 478 cells of the five islands carry [NOAA source ID 1](https://www.nesdis.noaa.gov/s3/2026-02/NESDIS-PLN-1003-4.pdf#page=164), GEBCO 2022. This identifies the compilation. It gives no count of independent soundings. The thresholds are sensitivity choices. A high rock can still be inaccessible. Reef growth, erosion or a narrow unresolved channel could change this network.

## How long did the opportunity last?

Longest legs span 2.28 to 5.49 km if all islands are allowed across the four 55 ka levels, and 3.09 to 5.49 km with the 1 km² filter applied. At the central level allowing diagonal land connections leaves the four reported distances unchanged.

With the 1 km² rule, both central global series give legs under 4 km at every sampled millennium from 54 through 67 ka. The 10 km² rule gives **no** such sample from 45 through 70 ka. At 55 ka it gives 4.12 km, only 120 m above the cutoff on a grid roughly 450 m across. That distinction is too fine to settle a historical question. The global reconstruction supports the scale of short legs while failing to resolve the published timing. Millennium samples cannot establish continuous access, especially for a window lasting about one millennium. The series share inputs and omit local vertical motion.

The [loss of southern shoreline](REDBANDS.md) makes direct land surveys particularly difficult. Neither the [occupation of Wadi Surdud](SURDUD.md) nor a chain of potential crossings identifies the ancestors of its toolmakers. Wind, current, surf, drinking water, visibility, time spent moving over land and return journeys could all change which route people favoured.

## Reproduce

Run `sh replay_mandebgap.sh` here with curl, uv and elan. The [replay](replay_mandebgap.sh) checks [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) elevations and source labels and the [Spratt and Lisiecki series](https://doi.org/10.25921/rd66-5820). See the [code](mandebgap.py), [output](mandebgap.txt) and [tests](test_mandebgap.py).

The domain spans 11.75–14.5°N and 41.5–45°E. Cells at or above the threshold connect along edges. We identify the mainland components by interior points and compute spherical distances between boundary cell centres for every pair of components. A leg measures a gap between chosen landings. It can pass over excluded land and is no navigational track. The tests verify each reported optimum at all four 55 ka levels by disconnecting the mainlands when only strictly shorter legs are allowed. [Lean](MandebGap.lean) proves the general reason this works. A chain of allowed steps cannot escape a set closed under those steps. It does not validate the geographic inputs.
