# Which parts of the ancient Red Sea coast can a land survey still reach?

> **Working reconstruction · open for review.** AI-assisted comparison of both margins at 55,000 years ago. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Red%20Sea%20bands). Dated local shoreline indicators would help assess these global water levels.

[How long were the island crossings farther south?](MANDEBGAP.md)

**The strongest contrast runs north to south on both margins.** Near [Wadi Surdud](TIHAMA.md) we found that very little of the ancient coastal landscape remains dry. Extending the calculation to both shores shows how misleading that local estimate would be for the entire Red Sea. On the African side between 25° and 26°N, nearly 89% of the modelled strip remains above water.

![Dry fractions for each shore and latitude with present islands and mainland distinguished. Very little survives in the southern bands.](redbands.png)

We count land connected to each mainland at 55 ka within 10 km of marine water. The dots show today's exposed fraction using a past water level of −72.26 m. Lines span four choices of past water level. Orange includes dry cells now cut off from the mainland. Narrow channels need finer mapping.

| Margin and latitude | Ancient strip km² | Dry today km² | Dry share | Still on mainland |
|---|---:|---:|---:|---:|
| Africa 13–18°N | 12,018 | 251 | 2.1% | 1.1% |
| Africa 18–27°N | 16,302 | 6,564 | 40.3% | 31.7% |
| Arabia 13–18°N | 8,287 | 286 | 3.4% | 0.0% |
| Arabia 18–27°N | 16,773 | 4,883 | 29.1% | 20.3% |

Both percentages use the ancient strip as denominator. Africa has the higher dry share in seven of fourteen paired latitude bands. It also has the larger pooled share, 24.1% versus 20.6%. Neither summary conveys the scale of the variation along each shore.

## Could a southern concentration look northern?

Imagine four southern camps for every northern camp on each margin. Scatter camps uniformly within each region's strip, exclude submerged discoveries and give every dry camp the same chance of discovery, including on islands. The expected southern fraction of finds becomes **17% on the African side and 32% on the Arabian side**. An 80% southern majority would appear as a minority on both shores.

The northern exposure advantage is 19.3-fold in Africa and 8.45-fold in Arabia. Multiply the original southern count by the southern exposure fraction and do likewise for the north. With a 90% southern share the two margins diverge. Southern camps supply 32% of expected finds in Africa and 52% in Arabia. The [Lean proof](RedBands.lean) checks only the conditional implication that an advantage exceeding eight reduces a four-to-one lead to less than a third of the expected total.

There is a practical limit to this example. If southern camps clustered on land that stayed dry, at four times the average exposure in their strip, the effective northern advantage in Arabia would fall to about 2.1. Four southern camps per northern camp would then retain a majority. Fresh water, suitable landing places and the height of shelters could all make location matter. The original population shares and clustering are hypothetical.

## What this changes for dispersal histories

A concentration of accessible northern sites could arise even if most camps lay to the south. The model also identifies stretches where submergence alone would explain relatively little missing evidence. The African 25–26°N strip offers a useful comparison if field coverage, sediments of the right age and local relative sea levels can be established. A search confined to today's mainland would have almost no access to the corresponding Arabian strip at that latitude despite a 32% dry share.

[Farasan fieldwork](https://doi.org/10.1371/journal.pone.0217596) documents differences in shell accumulation between shoreline and set-back locations. [An earlier hearth context](../ecology/BURIEDSHORE.md) also illustrates burial at one locality. These much younger deposits give reasons to expect unequal visibility even on dry land. They cannot calibrate camp distribution at 55 ka. The calculation does not locate a crossing, estimate traffic, identify the toolmakers or establish a genetic source.

## Stress tests and reproduction

The 18°N division is exploratory. Moving it through 16–20°N in whole degrees preserves the direction on each margin for all four sea levels and the diagonal-water check. At 18°N the northern advantage also persists with 2, 5 and 20 km strips and when the modern water threshold moves by ±2 m in separate runs. The eightfold bound applies to the central 10 km example. For instance, with a 20 km strip in Africa the ratio falls to 52.35 / 8.94 ≈ 5.9.

Run `sh replay_redbands.sh` here with curl, uv and elan. The [replay](replay_redbands.sh) uses the [same hashed inputs](tihama.py) from [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) and [Spratt and Lisiecki](https://doi.org/10.25921/rd66-5820). See the [code](redbands.py), [full results](redbands.txt) and [tests](test_redbands.py).

We restrict the calculation to 30–45°E and 12.75–27.25°N, reporting 13–27°N to leave a buffer. This excludes the strait itself and the northern gulfs. Marine cells connect below the threshold to 15°N, 42°E. Land connects through the remaining cells to interior points at 20°N on each side. Edge connections define the main run. The diagonal check changes water connectivity at both dates. Distances use 15 arcsecond cell centres scaled at each degree band's midpoint. Areas weight each row by latitude. The four levels are the short stack central value and limits and the long stack central value. They share inputs. Modern relief cannot recover local changes in reefs, sediment, tectonics or relative sea level. The output describes model geometry and has no site counts.
