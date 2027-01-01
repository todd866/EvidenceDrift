# A kilometre of apparent shoreline movement in one centimetre of sea-level change

> **Working landscape audit · open for review.** AI-assisted comparison of Klasies River reconstructions. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20depth). A georeferenced local sounding profile would be more informative than another fit to published distance estimates.

**At a waterline 49 m below present, six nearby elevation cells sit exactly at sea level.** Dropping the modelled waterline another centimetre moves the nearest connected marine contour from about 3.02 to 4.14–4.24 km from the cave on the native grid. Averaging the terrain into larger cells virtually removes the jump. I would give little weight to this apparent abrupt change in the cost of collecting shellfish.

## Which distances can we actually compare?

[Faul (2021), printed p. 11](https://wiredspace.wits.ac.za/server/api/core/bitstreams/1c91a9a7-cbe0-4749-abc3-ac61947ddd86/content#page=24) reports estimates from Dor's 2017 honours dissertation of **1.29 km at 101 ka and 3.20 km at 110 ka**. I could verify the secondary account. I did not recover the original grid or its assumptions. The same page places the submerged deposits in its table in the Groot Brak area, 231 km west of Klasies. Those deposits are evidence about regional sea-level history. They cannot establish local depth at a given distance from these caves.

There is also a distinction worth preserving in the citation chain. Faul describes 2.02–2.32 km during MSA II. [Langejans et al. (2012)](https://www.sciencedirect.com/science/article/abs/pii/S1040618211005131), [p. 92 in the available text](https://www.academia.edu/1845780/Middle_Stone_Age_shellfish_exploitation_Potential_indications_for_mass_collecting_and_resource_intensification_at_Blombos_Cave_and_Klasies_River_South_Africa), give approximately 2.02 and 2.32 km as **separate averages for MSA I and MSA II**, respectively. Their discussion of a roughly 49 m sea-level limit does not fix both averages at that depth. Fitting a single 49 m contour to that range would conflate a phase average with a particular waterline.

## Where the jump comes from

The calculation finds water connected by shared cell sides to the sea south of the site. It includes a cell exactly at the waterline. I interpolated the contour in triangles and varied both the triangle diagonal and the published site position. These are straight-line distances in kilometres.

| Grid | 48.99 m below present | 49.00 m | 49.01 m |
|---|---:|---:|---:|
| Native 15 arcseconds | 3.021–3.027 | 3.023–3.029 | 4.141–4.245 |
| Interpolated 3 arcseconds | 3.021–3.027 | 3.023–3.029 | 4.268–4.277 |
| Averaged 30 arcseconds | 4.297–4.303 | 4.309–4.315 | 4.313–4.319 |

The six native centres at or below −49 m within 4.2 km of the first position are all exactly −49 m. Here is their arrangement, with north at the top. Water can enter from the south through F. Dots are outside this set.

```
A .
B C
D E
. F
```

I shifted each of the six elevations independently up or down by 25 cm and held the waterline at −49 m. I chose 3.45 km as the upper edge of a 250 m tolerance around the reported 3.20 km. A, B and C lie within that radius. In the 64 possible settings, the number with a qualifying centre depends on what counts as sea.

| Rule | Settings with water within 3.45 km |
|---|---:|
| Any low centre, even isolated | 56 |
| Ocean connection allowing corner contact | 18 |
| Ocean connection through sides | 10 |

With side contact, F and E must be wet. Then C must be wet or both D and B must be wet. These counts describe the geometry. They have no assigned probabilities. The changes are an illustrative perturbation, and no depth measurement here resolves centimetres. Real low ground may support an estuary or lagoon even when the open sea is farther away. Tides, waves, sediments and changes in the terrain itself are absent.

## Can the reconstructed distances agree?

I reused the [nine nearshore profiles](CAPEALIGN.md) and the unchanged terrain, interpolated to 3 arcseconds. For the straight profile joining at 20 m, the central global stack gives 0.896–0.901 km at 101 ka and 2.670–2.672 km at 110 ka. Both are shorter than the distances attributed to Dor.

I then scanned water depths in half-metre steps from 0.5 to 60 m, retaining only steps inside each date's [global stack limits](https://doi.org/10.25921/rd66-5820). I required both site positions and both diagonals to agree with the reported distance within a chosen tolerance.

* At 101 ka the straight 20 m profile matches within 100 m at depths of 23.5–26.5 m.
* At 110 ka none of the ten surfaces matches within 100 m at the sampled levels. With 250 m tolerance, the original and the six profiles rejoining at 20 or 40 m match only at the 49 m grid step. They largely share the same deeper terrain.
* For the straight 20 m profile, 20.5 m and 49 m give matches within 250 m at the two dates. They require 2.78 and 2.64 m more depth than the central estimates. The apparent agreement of the adjustments to within 14 cm depends on that single unstable step.

The comparisons do not validate or disprove Dor's model. Coarse depth sampling can skip a match and the estimates need not use the same geography. The 49 m issue affects a possible fit at 110 ka, well away from the central 100 ka waterline of 19.49 m below present. It gives no reason by itself to revise the [central 100 ka overlap](CAPEALIGN.md). It does caution against inferring a sudden reorganisation of work or a precise shift in transport cost from a distance curve.

## Reproduce

Run `sh replay_capedepth.sh` here with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_capedepth.sh) verifies six input hashes. [Code](capedepth.py), [all runs](capedepth.txt) and [tests](test_capedepth.py) check the secondary quotation's numbers, all 64 configurations and the depth search. The final columns give accepted depth runs and the smallest difference between the two depth adjustments, with a dash for no match. [Lean](CapeDepth.lean) checks the two Boolean counts conditional on the diagram. It supplies no geological evidence.

[Terrain sources and data credits](CAPEALIGN.md) include [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) and [ESA WorldCover v200](https://doi.org/10.5281/zenodo.7254221), © ESA WorldCover project, contains modified Copernicus Sentinel data (2021), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The inherited elevation check was produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
