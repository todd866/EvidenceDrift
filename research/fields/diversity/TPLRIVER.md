# What would make an inland route worth maintaining?

> **Working reanalysis · open for review.** AI-assisted drainage reconstruction and conditional cost model. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Tam%20Pa%20Ling%20routes).

**A household can know how to build a shelter long before it has reason to maintain a chain of them.** Imagine people sleeping on raised platforms near a landing place. A neighbouring household can use the landing today and repay the hosts by maintaining another camp upstream next season. The value of each camp depends on who returns, whether access is honoured and what travellers can carry. A single invention could be widespread and still have little effect on settlement. A modest improvement at a few regularly used stops could have a large one.

[Kalambo Falls](https://doi.org/10.1038/s41586-023-06557-9) preserves interlocking worked logs at least 476,000 years old. Their precise use remains open. Given a group already able to construct seaworthy wooden craft and access to suitable timber, we allow the ability to build a basic raised sleeping platform. That assumption leaves its prevalence, height, predator protection and effects on conflict unknown. The inland timber find also gives reason to allow similar capabilities inland.

## A route into the mountains of Laos

At a sea level of −65 m, close to the global central estimate at [70,000 years ago](TPLSHORE.md), the shortest line from the sea to Tam Pà Ling is 407 km. Could people avoid some exposed ground by following water inland? We traced candidate paths from the sea up modelled drainages, then allowed a straight overland leg to the cave. This is a geometric screen. No path is known to have been navigable.

![Two paths, the modern Cả, and the number of journeys sharing a fixed cost](tplriver.png)

For each minimum drainage area we select the path that can tolerate the highest river cost relative to open land. The coloured lines follow modelled channels. Dashes connect to the cave. The dark contour marks −65 m. The magenta line shows today's Cả in Natural Earth.

| Minimum upstream area | River km | Final overland km | River cost per km at break-even relative to land |
|---|---:|---:|---:|
| 100 km² | 555 | 100 | 55.4% |
| 1,000 km² | 538 | 110 | 55.3% |
| 10,000 km² | 598 | 117 | 48.6% |

For the middle row the ratio is (407.23 − 109.696) / 538.223. A river kilometre costing half a land kilometre saves 28.42 land-equivalent kilometres per journey. At three quarters, even the cheapest path in that screen costs 512 equivalent kilometres. With the largest drainage requirement, even half price loses to the straight line. Cost here can incorporate transport, provisioning and exposure. An actual overland trail could be much longer. Rapids, seasonal flows, portage, predation near water or hostile control could raise river costs.

## Who pays for a place to sleep?

Suppose the river advantage requires intermediate refuges no more than 30 km apart on the middle route. The two endpoints are already available. That takes 17 intermediate stops. Charge each the equivalent of 10 km of land travel for construction and upkeep over its useful life. Six one-way journeys during that life cover the cost. At 15 km spacing the threshold rises to 13 journeys. At 60 km it falls to three. These are deliberately chosen examples. We have no measured platform costs, speeds or route traffic for the period.

If hosts refuse strangers access, aggregate traffic can be high while the journeys available to any one coalition fall below that threshold. Conversely, reciprocal hospitality can spread the cost over unrelated households. Reusing an existing inland network would change the initial investment again. These scenarios allow long delays, rapid expansion or no expansion. The geometry alone cannot decide among them.

## Checks and limitations

* [PyFlwDir](https://deltares.github.io/pyflwdir/latest/_generated/pyflwdir.from_dem.html) fills depressions and routes each cell to a neighbour on modern [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) relief, including the exposed shelf. We stop at the first cell connected by edges to the southeast ocean seed. We trace downstream then read the route in reverse. This omits sediment history, former valleys, changing currents and any estimate of boat depth.
* Of 6,191 candidate cells within 120 km with at least 100 km² upstream and positive elevation, 3,205 reached the ocean seed component at −65 m. The rest hit the model boundary. Shrinking the window from 99–113° E and 15–25° N to 101–112° E and 16–23° N preserves the displayed routes to rounding. These overlapping paths are highly dependent. The search omits longer land legs and entrances on the exposed shelf.
* Sampling the [Natural Earth](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-rivers-lake-centerlines/) Cả every kilometre, the median distance to **any** modelled channel above 1,000 km² on today's land is 0.53 km, with 90th percentile 1.81 km. This checks broad modern alignment only. At 10,000 km² the 90th percentile rises to 60 km. The map is generalised and the height model may incorporate related river data.
* The [full report](tplriver.txt) includes 0, −28 and −80 m sensitivity cases. The distance at which a family leaves a river changes when we change the price per kilometre. At quarter price the middle screen favours 712 river km and just 24 land km.

Run `sh replay_tplriver.sh` here with curl, uv and elan. [Code](tplriver.py) reuses the [terrain reader](tplshore.py), checks source files and regenerates the figure. [Tests](test_tplriver.py) cover stop counts and drainage ending outside connected water. [Lean](TplRiver.lean) checks only the six-journey threshold with the rounded inputs.

[Compare major rivers, tributaries and shifting Gulf shorelines](TPLTRUNK.md).
