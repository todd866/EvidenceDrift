# When could ocean water reach the central Gulf?

> **Working terrain analysis · open for review.** AI-assisted check against published core metadata and postglacial records. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Gulf%20sill).

**A low basin can be separated from the ocean by a shallow ridge.** At −83 m the nearest low ground to today's Shatt al-Arab mouth is 253 km away, but connected marine water is 766 km away on modern relief. At −82 m the latter distance falls to 536 km. This numerical step is a property of the height grid. A newly connected channel may be too shallow for boats, and isolated depressions could contain lakes, marshes or dry ground.

![Connected and isolated Gulf cells either side of the threshold](gulfsill.png)

The [earlier mouth comparison](TPLTRUNK.md) already used ocean connectivity. Here we compute the lowest water surface at which a path reaches **any cell west of 54° E** from the Gulf of Oman. This operational definition avoids confusing a narrow opening at Hormuz with flooding of the whole basin. See also [possible exchange routes](GULFMARKET.md).

| Limit crossed | 15 arcsecond grid | 60 arcsecond averaged grid |
|---|---:|---:|
| 56° E | −100 m | −100 m |
| 55° E | −83 m | −82.7 m |
| 54° E | −82 m | −82.7 m |
| 52° E | −64 m | −64.3 m |
| 50° E | −59 m | −58.3 m |

These use shared edges. Allowing corners leaves the 54° threshold unchanged on both grids. [Oceanographic work](https://journals.ametsoc.org/abstract/journals/phoc/39/6/2008jpo3941.1.xml) describes a constriction around 80 m near 55.4° E. The numerical agreement is approximate. Location and modern depth do not fix past relative sea level.

## What changes the historical interpretation?

On the [Spratt and Lisiecki](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) seven-record central series, 46 of 56 integer dates between 45 and 100 thousand years ago pass the 54° test. The ten exceptions span 57–66 ka. The five-record series passes at every date. Raising the first series by 5 m also removes every exception. Its pointwise lower and upper limits give 32 and 56 passing dates. These are related scenarios. A ten-millennium closure is **not established**.

A later comparison exposes the timing problem. The simple grid already reaches 52.21° E at 14 ka. [Lambeck's regional reconstruction](https://doi.org/10.1016/0012-821X(96)00069-6) places the opening of a narrow strait by about 14 ka and the start of central basin incursion around 12.5 ka. The spatial definitions and time conventions differ. [Three later sediment cores](https://doi.org/10.1002/jqs.3614) distinguish initial flooding in the western Gulf around 11.5 ka from established marine conditions around 8.8 ka. A connected cell gives neither a salinity history nor a date for a marine economy.

## Check against reported water depths

We compare reported depths with the nearest grid centre at three stations from [Diester, Lieselotte (1972), Late pleistocene and holocene sedimentation in the central and eastern Persian Gulf, PANGAEA](https://doi.org/10.1594/PANGAEA.548411). The linked station datasets are [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). We extracted coordinates and elevations and computed new comparisons.

| Station | Reported depth | Grid depth | Grid range in 5 × 5 cells |
|---|---:|---:|---:|
| [GIK01177](https://doi.org/10.1594/PANGAEA.112759) | 65 m | 65 m | 63–66 m |
| [GIK01201](https://doi.org/10.1594/PANGAEA.112760) | 64 m | 41 m | 38–44 m |
| [IOE1056](https://doi.org/10.1594/PANGAEA.112761) | 65 m | 65 m | 62–66 m |

At GIK01201 the nearest cell at least 64 m deep is 23 km away. We leave the mismatch unresolved. Coordinates, sounding history and grid construction need checking before attributing it to physical change. The three stations and newly connected cells share [source ID 1, GEBCO 2022](https://www.nesdis.noaa.gov/s3/2026-02/NESDIS-PLN-1003-4.pdf#page=164). Agreement need not be independent.

Run `sh replay_gulfsill.sh` here with curl, uv and elan. [Code](gulfsill.py) verifies the inputs and uses morphological reconstruction by erosion on [ETOPO 2022](https://essd.copernicus.org/articles/17/1835/2025/essd-17-1835-2025.html) across 48–60° E and 23–30° N. It checks three levels by independent connected-component labelling. [Output](gulfsill.txt), [tests](test_gulfsill.py) and [Lean proof](GulfSill.lean) cover the calculations, a toy basin and monotonicity of a fixed path under rising water. No adjustment for ancient sediment, isostasy or tidal flow was applied.
