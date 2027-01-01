# Do the Black and Caspian seas distinguish possible contact zones?

> **Working reanalysis · open for review.** AI-assisted route simulation. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Contact%20routes).

[What changes when people have to reach the meeting place?](CONTACTREACH.md)

**At 117,000 years ago, hypothetical encounters on either side of the Gulf, at Carmel or in the Caucasus all require the same minimum rate of movement in our reference land model.** This remains true when we vary the three water levels separately. At 100,000 years, the shorter time available makes the starting point matter. Even then, the comparison says nothing about how many people lived in a place or how often they met.

The [earlier calculation](CONTACTMAP.md) allowed movement across water. It asked whether early modern humans could have contributed ancestry to a population of Neanderthals whose descendants later reached both Vindija in Croatia and Chagyrskaya in Siberia. Here the descendants must travel around inland seas. The human journey to the encounter remains unspecified. All seven starting points are illustrative.

## A Gulf coordinate can move almost 100 km

The old Gulf point at 27°N, 51°E falls underwater in the reference grid. Moving it to the nearest connected land shifts it 32 km. Raising the surrounding sea to zero shifts it 98 km from the original point. With that change the point narrowly loses the tie in one genetic fit. Two fixed alternatives on opposite sides, at 27°N 49.5°E and 28.8°N 51.3°E, remain on the same dry cells. Both still tie. A model that silently moves an archaeological candidate with the coastline would mix up a different route with a different starting population.

| Reference land routes | At 100 ka, S24 | At 100 ka, S25 | Threshold age, S24 / S25 (ka) |
|---|---:|---:|---:|
| Caucasus | 2.35 | 2.49 | 96.3 / 94.9 |
| Central Asia | 2.41 | 2.50 | 103.4 / 101.2 |
| Zagros | 2.56 | 2.59 | 107.0 / 105.0 |
| Carmel | 2.84 | 2.85 | 110.8 / 108.5 |
| Iranian side | 2.70 | 2.70 | 112.1 / 109.8 |
| Arabian side | 2.89 | 2.89 | 114.6 / 112.1 |
| Gulf point moved to land | 2.97 | 2.97 | 116.1 / 113.5 |

The first two columns give minimum net kilometres per 25-year generation on the most demanding leg. The final column gives the threshold age. At that age or earlier in history, reaching the two caves from a common split location sets the entire requirement, 2.346 or 2.494 km per generation.

![Threshold contact ages for seven origins across twelve route assumptions](contactland.png)

Dots left of the dashed 117 ka line reach the minimum by that age. Grey marks times outside the proposed shared branch using the mean older split in each fit. A threshold in grey means the route still carries an extra cost throughout the branch. It does not rule out contact.

## What breaks the tie?

* Raising the Caspian to zero adds 0.34% at 117 ka for the movable Gulf point in S24. Raising the surrounding sea to zero instead adds 1.41%. Neither changes the minimum for either fixed Gulf alternative at that age.
* Charging extra for altitude adds 0.19% on the Arabian side in S24. Prohibiting cells above 2,000 m leaves all seven tied at 117 ka in both fits.
* Prohibiting cells above 1,500 m adds **8.8% and 4.1%** on the Arabian side in S24 and S25, respectively. On the Iranian side the increases are 2.0% and 0.07%. The Zagros point also incurs a penalty. A hard altitude ceiling is a strong assumption about movement through mountain passes. Coarse cells can erase a pass.

The distinction matters for reconstructing [Southwest Asian population history](OOAHUB.md). A shorter path from a northern site at 100 ka might coexist with more frequent contact in a southern coastal network. This calculation has no information about population density, seasonal aggregation, navigable waterways, exchange or who controlled access to food.

## Calculation and limits

We use mean branch and sampling times from [Massilani et al., Tables S24–25](https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/pnas.2534576123.sapp.pdf#page=62). The choice of 117 ka came from the earlier spherical calculation and falls outside both inward timing checks in [the branch audit](CONTACTMAP.md). The two fits share evidence. Neither estimates the additional encounter.

For each possible split cell, divide the two shortest land distances to the caves by the generations available on each descendant branch. Minimise the larger rate over the grid. Among cells attaining that minimum, take the shortest approach distance from the proposed contact point. Divide by the minimum rate to obtain the generations needed before the split. For the three fixed dates the code independently minimises the largest of all three rates over all cells.

The [GMT relief grid](https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_06m_p.grd) covers 22–63°N and 12–88°E here. Each 0.1° cell is about 11 km tall. We use 16 directions, great-circle edge lengths and require the whole rectangle between cells to be traversable. The open grid isolates discretisation. Eight directions provide a coarser check. The altitude cost multiplies distance by the mean endpoint weight, one up to 1,000 m and one extra unit per subsequent kilometre of elevation.

Each scenario freezes modern relief and thresholds for the whole journey. The [global stack](https://cp.copernicus.org/articles/12/1079/2016/) gives about −19 m at 100 ka and −14 m at 117 ka. We use −20 m and vary it to −40 or zero. The [complex history of the inland basins](https://repository.naturalis.nl/pub/699750/Krijgsman_et_al_2019_Earth-Science_Reviews.pdf#page=11) motivates separate rectangular overrides for the Caspian (−30, −60, 0 m) and Black Sea (−20, −80, 0 m). These are stress tests. They can misclassify depressions and straits and omit changing drainage, ice, climate, habitat and boats. Findspots stand in for endpoints. Net rates do not describe individual walking speeds.

Run `sh replay_contactland.sh` here with curl, uv and elan. [Replay](replay_contactland.sh) checks downloaded inputs, [results](contactland.txt), chart and [tests](test_contactland.py). The [Python calculation](contactland.py) reuses the [genetic reader](contactmap.py). [Lean](ContactLand.lean) checks feasibility at a fixed cap given a least-distance admissible cell and monotonicity in available time for natural numbers. It does not verify the raster or genetic model.
