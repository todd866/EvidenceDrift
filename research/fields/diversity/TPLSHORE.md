# How early would a coastal population have to reach the mainland near Tam Pà Ling?

> **Working reanalysis · open for review.** AI-assisted geographical and chronology audit. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Tam%20Pa%20Ling%20shoreline).

**People could have lived along the coast first and reached the mountains of Laos by 70,000 years ago.** If so, an inland fossil constrains the latest possible coastal departure for that lineage. It tells us little about the first settlement of the coast. Different groups could have reached the same mountains by different routes.

[Freidline et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10264382/) describe a relatively gracile frontal fragment, TPL 6, washed into the cave from nearby. They infer an age of 70 ± 3 thousand years from its context. Its shape alone cannot tell us whether the individual had coastal ancestors, swam or experienced violence. The authors also consider developmental age.

## A moving coast

At the [published coordinates](https://doi.org/10.1371/journal.pone.0121193) the nearest connected marine cell is 261 km away at present mean sea level. The [plant wax study](https://pure.mpg.de/rest/items/item_3563824_1/component/file_3563825/content#page=9) describes the site as 270 km inland. Ancient distances can be considerably larger.

![Distances to marine cells across the fossil age envelope](tplshore.png)

| Time before present | Central distance in km | Including global sea-level bounds in km |
|---|---:|---:|
| 70 thousand years | 407–408 | 344–492 |
| 67–73 thousand years | 344–492 | 286–620 |
| 77 thousand years | 297 | 274–355 |

For each candidate departure date, use its own coast. Suppose a lineage leaves the nearest shore and its descendants advance toward the cave at a fixed net rate. For an inland presence by 70 thousand years ago, these are the youngest passing dates on a thousand-year grid. Waiting denotes an optional delay **after departure** before inland arrival, in addition to movement time.

| Net advance per year | No delay | 5,000 years of pauses |
|---|---:|---:|
| 50 m | 77 ka | 82 ka |
| 200 m | 72 ka | 77 ka |
| 1 km | 71 ka | 76 ka |
| 5 km | 71 ka | 76 ka |

Rates are illustrative, with no probability attached. The last two rows coincide because of time resolution. Distance is a straight line. Terrain, estuaries, changes in sea level en route and an origin farther along the coast could change travel costs. Someone already living inland could arrive without any coastal leg. No settlement lag can be estimated from this fossil alone.

## Where could technology change safety?

[Regional faunas](https://www.sciencedirect.com/science/article/pii/S0031018217309057) include tigers, leopards, hyenas and dholes. A group able to carry children and provisions by water could avoid stretches of dangerous ground and maintain contact with suppliers. Rivers could provide similar advantages inland. Landing places and water sources could also concentrate encounters. Measuring the relative advantage would require information about watercraft, refuge, predators and who controlled passage.

A [probable Denisovan molar](https://www.nature.com/articles/s41467-022-29923-z) in the same region dates to roughly 164–131 ka. It establishes a much earlier presence. It gives no direct evidence of conflict at 70 ka. [Portuguese Neanderthals](https://doi.org/10.1126/science.aaz7943) exploited marine resources, so access to coastal refuges cannot be assigned exclusively to our species on anatomical grounds.

## What does the cave sequence establish?

* The paper gives the oldest and youngest human contexts as 77 ± 9 and 39 ± 9 ka. Their central separation is **38 thousand years**. The quoted 56 thousand years uses opposite outer endpoints. Combining the inner endpoints gives 20. These are arithmetic extremes, without the joint age distribution. TPL 7 lay 30 cm below the deepest dated sediment sample and could be older.
* Even granting seven separate observation times over 38 millennia, one gap between observations must span at least 38/6 millennia. This limits the resolution of the record. It does not imply abandonment. [Later microstratigraphic work](https://pure.mpg.de/rest/items/item_3619928_2/component/file_3619929/content#page=3) also distinguishes fossil deposition from cave habitation.
* The published OxCal input contains 21 Date, seven Before and five After entries in 13 phases. Figure 5 links tooth 1 to TPL-73. But tooth 1 in the code has ages 71 and 84 ka in OSL15, matching Table 2 and the ESR results for **TPL-74**. Tooth 2 has 67 ka in OSL14, matching **TPL-73**. The numerical order agrees with reported depths of 6.67 and 6.40 m respectively. This looks like a caption reversal. We leave the numerical model untouched. The teeth are animal remains.

## Reproduction and limits

Run `sh replay_tplshore.sh` here with curl, uv and elan. [Code](tplshore.py) hashes the article, archived OxCal text, [Spratt and Lisiecki sea levels](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) and four [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) tiles. We read the chronology as text without running OxCal. [Tests](test_tplshore.py) check geographical calculations and tooth assignments. [Lean](TplShore.lean) checks endpoint and gap arithmetic.

[Results](tplshore.txt) sample 30–86 ka at 1 ka steps. The seven-record central and 95% bound levels are bracketed by adjacent integer metres, with a five-record alternative. The departure table uses the farther central bracket. We flood edge-connected cells from the southeastern corner of 13–28° N, 96–115° E at 15 arcseconds. The nearest edge is 773 km away, beyond every reported distance. Diagonal connections are checked at four heights. Modern relief omits changes in sediment, tectonics and regional sea level. These are scenarios for access to open water, with no direct reconstruction of habitable shoreline, river transport or settlement density. See also [the Atlantic comparison](TRACKSHORE.md).

[Model river access and shared stopping places](TPLRIVER.md).
