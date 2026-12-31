# Was the Jaco channel open when the first fish accumulated at Asitau Kuru?

> **Working note · open for review.** AI-assisted reconstruction. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jaco%20Strait%20depth). A surveyed depth profile through the narrowest reach would be especially useful. The grid is too coarse for navigation.

**Deep water could have remained close to shore even if people could walk to Jaco Island.** The modern fishing channel itself is a much less secure part of the reconstruction. One global sea-level reconstruction closes the passage in the gridded terrain throughout the earliest [Square B fishing phase](TUNA.md). A higher sea-level scenario can reopen it. The difference matters for currents, fishing grounds and who might control a crossing.

## Where the fishers could have gone

The [field study, manuscript p. 10](https://discovery.ucl.ac.uk/id/eprint/10197753/1/rwar-2022-0056.pdf#page=11) describes water 50–100 m deep between Valu Sere and Jaco, across a passage only a few hundred metres wide. The local fishers described trolling in the channel. The relevant depth for a continuous passage is the shallowest point along the deepest available path, called the sill. Deeper reaches on either side can remain flooded after the sill emerges.

I used [NOAA ETOPO 2022](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem%3Aetopo_2022) to examine a strip about 2.3 km wide across the channel. In its narrowest rows there is **one water cell across**, about 460 m wide. A straight north–south line through the centre has a minimum depth of 24 m. One transverse row has no cell deeper than 24 m, so a curved path through these cells cannot improve that minimum. The source identifiers along the line are all 1, indicating GEBCO 2022 in the [user guide, p. 5](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/docs/1.2%20ETOPO%202022%20User%20Guide.pdf#page=5).

This 24 m value describes the grid. A narrow, deeper cut could be missed. The field description gives no longitudinal minimum. I therefore also tested hypothetical modern sills of 50, 75 and 100 m.

## How much water would clear the sill?

The [global sea-level stack](https://doi.org/10.5194/cp-12-1079-2016) gives a fall of 75.76 m at 42 thousand years ago (ka). I used 0.41 m per thousand years from the Lautem entry in the [regional terrace compilation, p. 4](https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/34154d36-7e2a-490e-a4cf-4b268317f18f/content#page=4) as a scenario. If the floor has risen since then, it was lower by 17.22 m at that time. The modern sill would have to exceed **58.54 m** for positive water depth. This assumes rigid uplift, fixed bed shape and no additional regional sea-level adjustment.

| Time | Required modern depth | Water over 24 m sill | Over 50 m | Over 75 m | Over 100 m |
|---|---:|---:|---:|---:|---:|
| 42 ka | 58.54 | −34.54 | −8.54 | 16.46 | 41.46 |
| 40 ka | 69.50 | −45.50 | −19.50 | 5.50 | 30.50 |
| 38 ka | 77.52 | −53.52 | −27.52 | −2.52 | 22.48 |
| 23 ka | 119.29 | −95.29 | −69.29 | −44.29 | −19.29 |
| 16 ka | 91.50 | −67.50 | −41.50 | −16.50 | 8.50 |

All dimensions are metres. Negative values mean the sill would stand above mean water. The last two dates bracket the approximate age assigned to the broken shell hook in Square A. A hook could have been used on the outer coast under either configuration. The decimal places show the arithmetic. The terrain and sea-level history are far less precise.

## How much depends on the sea-level model?

* The [archived short stack](https://www.ncei.noaa.gov/access/paleo-search/study/19982) has a fitted value of +8.49 m at zero age. Using its published values directly gives the table above. Forcing that point to zero raises each required depth by 8.49 m. The long stack instead gives 57.39 m at 42 ka. Both stacks share records.
* At 42 ka the short stack's reported interval translates to a depth threshold of 53.60–73.28 m with the uplift rate held fixed. This excludes local uncertainty. At the central sea level, zero uplift gives 75.76 m and the regional 0.5 m/ka scenario gives 54.76 m.
* The [PaleoMIST ice-sheet reconstruction](https://doi.org/10.1038/s41467-021-21469-w) argues for higher sea levels during much of Marine Isotope Stage 3 and discusses conflicting regional indicators. I tested falls of 25, 40 and 50 m as illustrations of that debate. With a 40 m fall the gridded sill has 1.22 m of water at 42 ka and stands 0.42 m above water at 38 ka. These are fixed-fall scenarios, not local PaleoMIST predictions. Tides alone could matter at that scale. Even a wet sill need not support today's currents, boats or fish.
* At 100 ka the short stack gives a 19.49 m fall. With no uplift the grid would leave 4.51 m over the sill. Extending 0.41 m/ka that far would give 45.51 m. Extrapolating the current reef shape and uplift over that interval is especially uncertain. Neither calculation places people at the site at 100 ka.

## A different route to deep water

I followed five parallel north–south profiles, starting across the grid bottleneck and going out in both directions. At each of five dates from 42 to 38 ka, I interpolated the shoreline and the first point with 100 m of water along each profile. The 50 model distances range from **0.37 to 0.88 km** under the short-stack scenario. On the central line the distances at 42 ka are about 0.80 km north and 0.84 km south.

These are correlated sections of one coarse grid. The shortest estimate spans less than a cell. They describe the local gradient, with no allowance for cliffs, safe launching places, reef growth, erosion or currents. They measure from the model shore, not from the shelter. For an exposed passage I would reconstruct possible fishing from the two outer shores. For a submerged passage I would also consider a restricted tidal channel. Both histories allow rapid access to deep water, and neither implies a long voyage from the fish bones alone.

## Reproduce

From this directory the [script](jaco.py) fetches the archived stack, the source-ID tile and two byte ranges of the N00E120 surface GeoTIFF. It checks hashes before decoding rows 2008–2033 and columns 1751–1755, zero based, centred near 127.30625° E. Distances use 111.2 km per degree of latitude. The [numerical output](jaco.txt) includes both stacks and all reference choices.

```sh
set -eu
uv run --python 3.13 --with rasterio==1.5.2 --with numpy==2.6.0 python jaco.py > /tmp/jaco.out
diff -u jaco.txt /tmp/jaco.out
uv run --python 3.13 --with rasterio==1.5.2 --with numpy==2.6.0 python -m unittest test_jaco
lean +leanprover/lean4:v4.36.0 Jaco.lean
```

[Tests](test_jaco.py) check the sill bounds, slope interpolation, uplift sign and threshold switches. [Lean](Jaco.lean) checks conditional inequalities in centimetres. Neither verifies the ancient seabed. The most useful missing evidence is a continuous surveyed cross-section along the deepest route, tied to a vertical datum and dated reef or sediment cores.
