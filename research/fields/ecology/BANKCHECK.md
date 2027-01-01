# When does losing one landing change a voyage?

> **Working analysis · open for review.** AI-assisted comparison of two relief grids. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fordata%20landing%20access). Unsuitable for navigation.

A crew that can pause on a bare bank has different options from one that needs to feed animals or replenish water. In a reconstruction of travel from Aru to Fordata, **the same loss of access can add less than half a kilometre or over 17 km to the longest required crossing**, depending on which other stops the crew can use.

The [wallaby finds on Fordata](https://doi.org/10.1126/science.aeh5214) motivated this calculation. A crew might know several routes, maintain ties with hosts on one island or make its own supplies last longer. Each could compensate for the same geographical constraint. A community that feeds travellers could make a route viable, then gain bargaining power as more crews come to depend on it. If even small uninhabited banks suffice, that leverage could largely disappear. A stop could also close through surf or drought. Nothing here identifies an ancient political institution, cargo requirement or sailing itinerary.

## Where the difference comes from

Take GEBCO 2025 with water 80 m below the grid reference. Impose a minimum of 500 connected cells (roughly 106 km²) for each intermediate stop. The best chain has legs of **2, 95, 9 and 100 km**. Close its last stop, a 916-cell land mass centred near 6.08° S, 132.47° E, and let crews choose any remaining route. The best longest leg rises from 99.53 to 116.94 km. Closing the much larger 8,565-cell stop instead leaves that leg unchanged. Area alone gives a poor ranking of strategic importance here.

Allow every exposed cell as a stop. The best longest leg falls to 99.16 km and closing **any** one stop leaves a route at or below 99.53 km per leg. That upper bound includes the same 916-cell closure. Both policies are hypothetical. Neither land area nor a point of positive elevation establishes fresh water, shelter, inhabitants or a safe landing.

| Grid and imposed water level | Any stop | Worst single closure | Stops ≥500 cells | Worst single closure with ≥500 cells |
|---|---:|---:|---:|---:|
| ETOPO 2022, −70 m | 98.82 | 100.69 | 109.38 | 113.24 |
| GEBCO 2025, −70 m | 99.27 | 100.36 | 116.94 | 127.84 |
| ETOPO 2022, −80 m | 98.56 | 100.69 | 100.69 | 112.61 |
| GEBCO 2025, −80 m | 99.16 | 99.53 | 99.53 | 116.94 |
| ETOPO 2022, −90 m | 98.38 | 100.69 | 100.69 | 103.96 |
| GEBCO 2025, −90 m | 98.91 | 99.04 | 98.91 | 101.03 |

All entries are the minimum possible longest leg in kilometres, with rerouting after each closure. The closure columns take the maximum across those outcomes. The interaction persists in both −80 m models, but at −90 m in the newer one the large-stop penalty for losing access falls to 2.12 km. This is a sensitivity analysis. The rows have no assigned dates or probabilities. Decimal places help compare computations and exceed geographic accuracy.

## Is the small bank in the earlier result real?

At −70 m the [original route](FORDATA.md) depended on three cells to keep each leg within 100 km. The newer grid gives that bank four cells. Both grids cross the same threshold when the bank is excluded. **The two products share a data lineage.** NOAA's source grid assigns the bank code 1, which the [ETOPO guide, page 5](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/docs/1.2%20ETOPO%202022%20User%20Guide.pdf#page=5) identifies as GEBCO 2022. The [2022](https://www.gebco.net/data-products/gridded-bathymetry-data/gebco-2022) and [2025](https://www.gebco.net/data-products-gridded-bathymetry-data/gebco2025-grid) type grids classify all three and four cells respectively as code 17, a combination of direct measurement methods. The flags support a measured basis for the shallow feature. They give no count of independent soundings, survey dates or evidence of separate visits.

The apparent footprint at lower water is less secure. At −120 m, 118 of 122 bank cells in the earlier reconstruction and 99 of 103 in the later one carry code 40, prediction guided by satellite gravity. At −53 m neither model exposes the reference cell. At −54 m both do. Neither model resolves ancient reef growth, uplift or tides. The earlier grid even joins Fordata to Yamdena at modern level. Treat the small margin around 100 km cautiously.

## Audit trail

The [calculation](bankcheck.py) reuses the [regional graph](fordata.py) over 129–138° E and 4–10° S with side-connected land, movement across land free and great-circle distances between boundary cell centres. The bank is the component containing row 796, column 946 in the clipped grid, indexed from zero. Closures exclude a whole intermediate component. Only stops used by one optimal route need testing because other closures leave that route available. The [Lean lemma](BankCheck.lean) checks this conditional bound. [Tests](test_bankcheck.py) compare the shortcut with closing every stop on 60 small graphs at three thresholds. They do not validate past geography.

Run `sh research/fields/ecology/replay_bankcheck.sh` from the repository root. The [replay](replay_bankcheck.sh) downloads about 1 GB including both [type grids](https://www.gebco.net/data-products/historical-data-sets), checks hashes and reproduces [all 14 cases and individual closures](bankcheck.txt). The GMT server may replace its tiles with newer editions. Hash mismatch stops the replay. FORDATA_GRID can point to a cache with the pinned files named as in the script.

Sources include [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74), GEBCO Compilation Group (2022) [GEBCO 2022 Grid](https://doi.org/10.5285/e0f0bb80-ab44-2739-e053-6c86abc0289c) and GEBCO Compilation Group (2025) [GEBCO 2025 Grid](https://doi.org/10.5285/37c52e96-24ea-67ce-e063-7086abc05f29), the latter via GMT.
