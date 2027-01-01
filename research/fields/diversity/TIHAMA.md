# How much of the Red Sea shore near Wadi Surdud can we survey on land?

> **Working reconstruction · open for review.** AI-assisted comparison of modern relief and two sea-level series. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Tihama). Local seismic profiles and dated terraces would improve the reconstruction.

[How does this compare with both Red Sea margins?](REDBANDS.md)

**About 5% of the modelled mainland strip within 10 km of the sea at 55,000 years ago remains above water.** For land 40–60 km from that shore the estimate is 65%. Both results refer to the region within 160 km of the Yemeni stoneworking site Shi’bat Dihya 1 (SD1). A survey confined to dry land today would sample very different fractions of those two landscapes.

[Delagnes and colleagues](https://doi.org/10.1016/j.jhevol.2012.03.008) report a distance of about 120 km to the contemporary sea and warn that later dunes obscure older occupation on the Tihama plain. Their inland interpretation holds up. The site would have been well beyond a routine day trip to the sea on foot. Their discussion leaves open how people used the intervening plain.

![Map showing two distances from the site to ancient water and sensitivity of the shorter distance to date and sea level](tihama.png)

Blue shows modelled marine water at 55 ka. The thin black line marks the modern model shore. Green shows exposed shelf that is now underwater. Orange marks the ancient mainland strip, including its surviving portions. The map shows a crop of the calculation.

## Two distances to one sea

The site coordinates in the paper put SD1 in a cell at 363 m elevation, close to the reported complex average of 365 m. The nearest marine cell today is about 60 km away. At a sea level of −72.26 m, **122 km west** along the site's latitude reproduces the scale in the paper. The shortest line runs **100 km southwest** to a different part of the coast. We do not know which measurement the authors used. Neither line accounts for terrain, water supply, or where a channel was usable.

Across 45–65 ka, the nearest distance runs from 97 to 105 km including the short stack's lower and upper sea levels. Weighting each millennium by the [local sediment bracket](SURDUD.md) gives 99.9 km with either central series after rounding. The bins retain 97.2% of the bracket mass. Common dating error, local crustal movement and changes in seabed relief fall outside this comparison.

## What disappears from a land survey?

| Distance from model shore at 55 ka | Mainland area in study circle (km²) | Above water today |
|---|---:|---:|
| 0–10 km | 3,223 | 4.6% |
| 10–20 km | 2,835 | 1.2% |
| 20–40 km | 5,852 | 26.5% |
| 40–60 km | 6,170 | 65.1% |

**All 147 km² of surviving land in the first band lies on model islands today.** None connects to SD1 over modern dry cells even allowing diagonal steps. That disconnection holds at all four 55 ka levels tested. Actual channels need finer mapping. The table counts exposure wherever it occurs. For the first band the submerged fraction stays near 95% when including ancient islands or allowing diagonal land connections. Changing the study radius to 130 or 180 km gives 100% and 95% submerged. With the long stack the result is 96%. Even a deliberately shallow −30 m scenario leaves 88% submerged.

Suppose two bands originally held equal numbers of camps scattered uniformly within each band. Give each exposed camp the same chance of discovery and exclude underwater searches. The expected count in the 40–60 km band then exceeds the first band's by about **14 to one**. [Lean](Tihama.lean) checks only the conditional arithmetic for a conservative 13-fold comparison at 5% and 65% exposure. At other radii or sea levels recompute both fractions before using this comparison.

Freshwater, harbours, elevated refuges or sheltered valleys could concentrate camps in the small surviving fraction. Dunes could bury others on dry land. A submerged site can survive. These percentages measure area and cannot estimate numbers of missing people, sites or innovations.

## Implication for dispersal

Consider a community moving between foothill streams and the coast over a season, a chain of neighbouring groups trading across the plain, and a population confined to the foothills. All three could leave the excavated stoneworking record. The first two would require provisioning or repeated stops across a substantial distance. A useful search would trace dated freshwater deposits along the route, then compare the origin of transported stone and shell across multiple stops. An object crossing the plain would establish a connection more readily than the identity or ancestry of its carriers. The geometry gives no preference to a coastal source of Eurasian ancestry.

## Reproduce

Run `sh replay_tihama.sh` here with curl, uv and elan. The [script](replay_tihama.sh) retrieves two [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) tiles and the [Spratt and Lisiecki stack](https://doi.org/10.25921/rd66-5820). The [calculation](tihama.py) checks hashes and uses [SD1 ages](surdud.py). Compare the [output](tihama.txt) and [tests](test_tihama.py).

We threshold modern 15 arcsecond relief over 13–17°N and 40–45°E. Marine cells connect by edges below the threshold to deep water at 15°N, 42°E. Mainland cells connect by edges to SD1 through the complement. Distances from SD1 use spherical cell centres. Strip widths use a local grid scaled at 15°N, with area weighted by latitude. The 160 km radius is a study boundary chosen to include multiple shore segments. Global sea levels stand in for local relative levels. Reef growth, erosion, sedimentation, tides and bathymetric interpolation can change which cells connect. Decimal precision in the output is for checking calculations.
