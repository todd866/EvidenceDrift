# How much of the collecting ground near Klasies River is underwater today?

> **Working landscape reconstruction · open for review.** AI-assisted comparison of modern relief and sea-level scenarios. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20shore%20distance). Local palaeotopography could change the result substantially.

**[Modern shoreline check](CAPEALIGN.md)** — On a finer calculation grid the unadjusted model places 55% of its present-day dry search area over satellite water. With the modern shore imposed and profiles rejoining at 20 m depth, the 100 ka overlap is 81–89% at the central level and 19–66% at the higher water level. The percentages below depend on unadjusted relief.

**The caves could have stayed within a few kilometres of the sea while much of the ground nearest the water disappeared from view.** At the central sea-level estimate for 100,000 years ago, modern satellite mapping classifies 84–89% of the modelled nearshore search area as water. At the central estimate for 108,000 years ago that figure reaches 100%. These are geographical overlaps. They give no estimate of the number of people, sites or artefacts lost.

## Check the modern coast first

The terrain model puts its zero-metre contour **0.85–0.96 km** from two published main-site positions. The nearest centre of a satellite pixel classed as water connected to the open ocean is only **9 or 23 metres** away. That discrepancy is comparable to some of the ancient distances. The satellite classification is also approximate, particularly around cliffs and surf. I would give little weight to claims about an extra few hundred metres of walking here. Subtracting today's discrepancy from every ancient distance would assume the same error offshore.

## Two times when people might have used the cave

The [uranium-series study](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.1001370/full) dates growth of cave carbonates around 110–106 thousand years ago and describes a break in sediment accumulation. The samples constrain the sequence without dating shellfish meals directly. The two dates below illustrate alternative settings. I have not assigned a date to either [shell deposit](CAPETRANSPORT.md).

| Thousands of years ago | Central level | Nearest contour at central level | At shallower sea depth | At deeper sea depth |
|---:|---:|---:|---:|---:|
| 100 | −19.49 m | 1.07–1.33 km | 0.95–1.11 km | 1.94–1.98 km |
| 108 | −44.48 m | 2.48–2.58 km | 1.93–1.98 km | 7.22–7.51 km |

Each range covers two positions, two resolutions and both ways of splitting a grid square into triangles. The alternative levels use the published upper and lower 95% limits of a **global** stack. They carry no local confidence guarantee. The endpoints at different ages are separate sensitivity checks. The main complication at 108 thousand years is how far the shoreline shifts over relatively flat ground as the water drops.

I also calculated routes across dry grid cells ending at a cell sharing a side with the sea. Central estimates were 1.20–1.46 km and 2.62–2.94 km respectively. These routes start with a straight connection to the nearest dry centre, up to 0.53 km. They avoid diagonal crossings between wet corners. The endpoint is a cell centre, so a route can end short of the contour. Slope, cliffs, river crossings, waves, tides and the locations of productive reefs are unresolved.

## Where could processing traces survive?

I marked dry cells within 1 km of a connected marine cell centre and reachable within 5 km from both alternative cave positions. The two cutoffs define a search area for work near the water. They are illustrative. I counted modern ocean pixels inside those cells, including partial coverage.

| Central scenario | Terrain resolution | Candidate cells | Entirely water in 2021 | Water pixels / all pixels |
|---|---:|---:|---:|---:|
| 100 ka | 15 arcseconds | 43 | 30 | 95,189 / 107,500 |
| 100 ka | 30 arcseconds | 10 | 3 | 83,718 / 100,000 |
| 108 ka | 15 arcseconds | 31 | 31 | 77,500 / 77,500 |
| 108 ka | 30 arcseconds | 6 | 6 | 60,000 / 60,000 |

Across 18 central snapshots at thousand-year steps from 110 to 93 ka, the smallest water fraction across both grids was 77.6%. At the shallower endpoint for 100 ka the fine grid gives 68.7%. At the deeper endpoints, 17 of 36 snapshot-grid combinations have **no qualifying ground**. A zero there means the route and shore criteria failed together. It cannot be counted as complete inundation.

This changes how I would reconstruct a day on the coast. At short range, a household might take whole animals to the cave and have several people open them together. At longer range, people might eat at the water or carry meat to others. [Modern gathering observations](SHELLCARRY.md) show how the location of that work affects the shell record. Both histories could leave a well-preserved shelter and a largely submerged place of collection. The stronger inference is that the two places have different prospects of being sampled today. The terrain is too coarse to attribute the change in mussels and whelks to travel costs.

## Sources and replay

I used the main-site positions from [Figure 1.1](https://wiredspace.wits.ac.za/server/api/core/bitstreams/1c91a9a7-cbe0-4749-abc3-ac61947ddd86/content#page=13) and [the site description](https://www.sciencedirect.com/science/article/abs/pii/S1040618217307152). I held [ETOPO 2022](https://doi.org/10.25921/fd45-gt74) relief fixed, averaging adjacent two-by-two blocks for the coarse grid, and used the seven-record [Spratt and Lisiecki stack](https://doi.org/10.25921/rd66-5820). Local uplift, erosion, dune formation and sedimentation could change the ancient terrain. Distances use a local plane at 34.1° S.

Derived aggregate analysis of ESA WorldCover, © ESA WorldCover project, contains modified Copernicus Sentinel data (2021). [Zanaga et al., v200](https://doi.org/10.5281/zenodo.7254221), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I used class 80 connected by cell sides to the south edge of a crop of tile S36E024. Each terrain cell contains 50 by 50 or 100 by 100 satellite pixels. Wet today does not imply destruction.

Run `sh replay_capewalk.sh` here with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_capewalk.sh) verifies three input hashes. [Code](capewalk.py), [all runs](capewalk.txt) and [tests](test_capewalk.py) cover contour orientation, grid alignment, stack values and footprint checks. [Lean](CapeWalk.lean) checks that if at least 77% of a fixed footprint is wet, reclassifying less than 27% of all pixels from wet to dry cannot erase the wet majority. It gives no protection against moving the footprint.
