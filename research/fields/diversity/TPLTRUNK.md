# Where could a coastal network follow a major river inland?

> **Working reanalysis · open for review.** AI-assisted comparison of modern relief and hypothetical travel costs. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Major%20river%20corridors).

A coastal community might first travel inland along large rivers, carrying food, tools and children between familiar stopping places. **Two different places could become important.** A stable landing lets households reuse buildings and maintain long relationships. A river flowing across a newly exposed plain could connect a series of shifting landing places to the same inland communities. In the latter case the ports most important for dispersal could now be under water.

We ask two geographical questions. How far was open water from today's delta landmarks under different sea levels? And in an independent Laos case, how much of a possible inland journey could follow a major channel? Neither calculation establishes settlement, political organisation or population origins.

![Fixed river-mouth distances and route cost comparison](tpltrunk.png)

## The Nile, lower Mesopotamia and a comparison in South Asia

The table gives straight-line kilometres to the nearest connected marine cell at full resolution. The reference locations come from the seaward ends of [Natural Earth](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-rivers-lake-centerlines/) lines. We use the first point on the multipart Indus line. These are fixed modern landmarks. Their offsets even at 0 m show some of the uncertainty.

| Reference | 0 m | −31 m (about 80 ka) | −65 m (about 70 ka) |
|---|---:|---:|---:|
| Nile, Rosetta | 2 | 25 | 31 |
| Nile, Damietta | <1 | 17 | 29 |
| Shatt al-Arab, outlet of the Tigris–Euphrates system | 1 | 92 | 426 |
| Indus | 6 | 22 | 25 |

The [Spratt and Lisiecki global stack](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) supplies central levels at 5,000-year intervals from 100 to 45 ka. Across those 12 scenarios, distances at the two Nile references stay within 38 km and the Indus within 28 km on the coarser grid. At the Gulf reference they range from 35 to 767 km. At 70 ka alone the global level bounds give 129–519 km there. These are sensitivity results. A line joining successive samples does not recover the intervening timing of changes.

A continuing river could have extended across the Gulf floor to meet the sea. The large figures measure how far the marine end of the network could move relative to today's outlet. They do **not** imply hundreds of kilometres without fresh water. [Rose's Gulf Oasis proposal](https://doi.org/10.1086/657397) and [the Hormuz comparison](GULFMARGIN.md) suggest looking for different histories in the exposed basin and near the strait. In Egypt, [changes in Nile discharge](https://doi.org/10.1038/s41598-018-19601-w) could alter opportunities even when marine distances changed little. The Indus comparison makes a unique ranking of the Nile untenable on this measure alone. Nor does an accessible Mediterranean delta establish a direct connection to the Red Sea.

## Does a route ending up a tributary still rely on a major river?

For the [Tam Pà Ling screen](TPLRIVER.md) we now classify every step by upstream drainage area. We trace 3,205 paths that reach connected water at −65 m. Each starts at a possible overland transfer point within 120 km of the cave, draining at least 100 km². A traveller arriving from sea would traverse it in reverse.

* With a major channel defined by at least 10,000 km² upstream, **all 3,205 paths** use one, but only 147 stay on such channels for the whole river journey. Tributaries converge downstream. Counting these related paths as independent evidence of a human preference would be misleading.
* If every river kilometre costs half a land kilometre, the cheapest path covers 483 km of major channel, 72 km of tributary and 100 km over land. The major channel provides 87% of the river distance. With a 30,000 km² definition the same journey includes just 182 major-channel kilometres.
* If tributaries cost as much as land, the best break-even price for a major kilometre is 51.2% of land cost at the 10,000 km² cutoff. At 30,000 km² it falls to 11.0%. The largest rivers alone need a much bigger advantage to compete with the 407 km straight-line benchmark. Construction, seasonal interruption and political access could change these prices.

A large catchment is a proxy for potential flow. It cannot establish boat access, upstream current speed or the safety of a landing. The routes use filled modern relief, including the exposed shelf. The model omits alternative inland origins and river systems that leave the map. Only a dated sequence of occupation could establish which locations were reached first.

## Reproduction

Run `sh replay_tpltrunk.sh` here with curl, uv and elan. [Code](tpltrunk.py) verifies the inputs and reuses the [drainage model](tplriver.py). For the three deltas, [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) cells below or at each rounded level are connected by edges to a regional offshore seed. The time series averages heights in 4 × 4 blocks before flooding. Differences from 15 arcsecond estimates at the three check levels are under 2 km. Neither resolution corrects for sediment accumulation, local relative sea levels, tectonics or relocation of channels.

[Output](tpltrunk.txt) includes coordinates, level bounds and all area thresholds. [Tests](test_tpltrunk.py) cover resolution, ordering and competition with an all-tributary route. [Lean](TplTrunk.lean) checks only the last passing price in thousandths for one rounded path.

[Check the Gulf sill](GULFSILL.md) and [compare meeting places across maritime networks](GULFMARKET.md).
