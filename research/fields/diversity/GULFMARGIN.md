# Could the same place have stayed near the sea throughout the Eurasian expansion?

> **Working reconstruction · open for review.** AI-assisted comparison of genetic and terrain models. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hormuz%20shoreline%20sensitivity). Particularly useful evidence would be dated sediment cores and local vertical-motion estimates around the Strait of Hormuz.

[How much of two former Omani coastal landscapes is still above water?](ARABSHORE.md)

[How often could the genetic gradient tell Hormuz from the uplands?](HUBPOWER.md)

[Crossing the eastern Gulf](BUHAIS.md) compares tool dates and the changing incentive to organise a short water crossing.

A group living deep in the Gulf basin might have had to move repeatedly to stay close to marine food. Near the mouth of the Gulf, a community could have kept returning to the same stretch of ground as the sea rose and fell. **A location now under water near Hormuz fits that second history almost as well as the upland maximum fits the genetic gradient.** Neither location is an identified settlement.

I would reconstruct a network of potentially complementary places. The uplands could offer refuge, exposed lowlands could connect drainages, and the mouth could retain access to marine resources. Boat use, exchange or political control could make one part of that network important without leaving the most descendants there. The genetic map provides little leverage on which of those activities occurred.

![Two sea levels, a fixed highland peak, shore candidates and a time series of distance from the peak to connected sea.](gulfmargin.png)

## The constraint from one fixed location

I used the [earlier reconstruction](OOAHUB.md) of the allele-sharing gradient in [Vallini et al.](https://www.nature.com/articles/s41467-024-46161-7). Its highest Pearson correlation is **0.34111** at 28.75°N, 52.75°E. The modern relief grid there is about 2,330 m above sea level. The correlation measures how closely a corrected genetic statistic tracks distance across 81 groups. It is not a probability that anyone lived there. The oldest group mean in this particular comparison is 35,208 years ago.

I asked how well a location can fit while keeping the same dry ground close to the sea. Of 289 regional candidate centres, nine stayed above the central sea estimates and within 30 km of connected sea at all 26 sampled dates from 70,000 to 45,000 years ago. Six passed even across the full span of the published pointwise limits. The best of both sets was **26.25°N, 56.25°E**, at a modern grid elevation of −37 m, with a correlation of **0.33858**. Coordinates identify model cells only.

| Terrain assumption | Maximum distance to sea for that centre | Fraction of the surrounding half-degree box connected to mainland and within 30 km |
|---|---:|---:|
| Native 15 arc seconds | 9.0 km | 5,840/14,400 cells (41%) |
| Average blocks to 1 arc minute | 9.3 km | 375/900 (42%) |
| Average blocks to 5 arc minutes | 37.7 km | 9/36 (25%) |

These checks use the highest water for land connectivity and the lowest for marine access. The point connects to the Arabian mainland seed in all three versions. Coarsening moves the representative pixel centre and can close narrow channels. The 9 km estimate is sensitive to resolution. For the native grid the modern depth leaves just **5.67 m** of clearance above the highest bound (−42.67 m). Local changes of that size matter. The location emerged from searching the map and deserves independent geological checks.

## How much does allowing people to move buy?

At each date I compared the best dry centre within 30 km of marine water with the best at least 200 km away. There were 10–27 near candidates and 113–211 distant ones using the central estimates. The larger distant set has more chances to fit. Its best correlation exceeded the near maximum by only **0.00202–0.00238**. The highest moving near score was 0.33905, just 0.00047 above the best fixed near score. That small gain concerns only fit to the later ancestry gradient.

Dropping each of 23 occupied 10° sample blocks and recomputing both maxima gives differences from −0.00062 to +0.00568. At each date the near group led after one or two deletions. The modest inland advantage usually survived. The deletions share observations, and the dates reuse the same genetic surface. Neither is an independent replication. These thresholds describe contrasting situations rather than daily travel limits.

## Where a few metres change the story

The highland maximum was about 134–403 km from connected sea under the main global reconstruction. A second sea-level series gave 134–198 km. With water 80 m below present, a marine channel penetrates the basin and the distance is 186 km. At 85 m below present it rises to 396 km. Allowing diagonal water connections at that level shortens it to 362 km. This abrupt difference depends on modern seabed geometry. We cannot date an actual closure from this calculation.

There is independent evidence for people in the region. The [Buhais Rockshelter study](https://www.nature.com/articles/s41467-026-70681-z) reports archaeological horizon II in southeastern Arabia at 59 ± 5 thousand years. The authors distinguish its stone technology from typical northern Zagros assemblages and consider links farther south. That leaves room for distinct communities even within a connected region. The tools do not identify the ancestry of their makers or establish a maritime livelihood.

## Reproduce the comparison

Run `sh replay_gulfmargin.sh` here with curl, uv and elan. It checks hashes for the [population workbook and travel grid](oahub.py), [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) and [Spratt and Lisiecki sea levels](https://doi.org/10.25921/rd66-5820). The [code](gulfmargin.py) rebuilds the [table](gulfmargin.txt) and map, then the script runs [tests](test_gulfmargin.py) and [Lean](GulfMargin.lean). Lean checks why the endpoint test works under monotone flooding and why the best fixed fit cannot exceed the date-specific optimum.

* Fix the original half-degree travel surface at its −80 m, fivefold water-cost scenario to isolate the effect of classifying sites. The [previous analysis](OOAHUB.md) varies the travel costs themselves. Search 23–30°N, 48–59°E. No individual genomes enter this step.
* On the finer modern terrain from 21–30°N and 47–60°E, connect submerged cells by shared sides to a Gulf of Oman seed near 24°N, 59°E. Measure spherical straight-line distance to the nearest connected marine edge pixel. Inland depressions do not count as sea. Nearby area counts use a local flat approximation around 26.25°N and a mainland seed near 24°N, 53°E.
* For a fixed location test exposure at the highest level and marine proximity at the lowest. Every connected path at the lower level remains submerged as the threshold rises on fixed terrain. The seven-record stack limits are pointwise global estimates, not a simultaneous local uncertainty envelope. The alternative five-record series overlaps the first.
* No model here reconstructs freshwater, tidal range, erosion, reef growth, sediment infilling, tectonics or changing crustal loads. [Lambeck's later Gulf reconstruction](https://doi.org/10.1016/0012-821X(96)00069-6) illustrates why local relative sea level matters. Dry cells need not be habitable. The distances do not establish routes, seafaring or population size.
