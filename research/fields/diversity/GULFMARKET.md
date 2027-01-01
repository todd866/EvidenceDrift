# Where would maritime exchange networks meet?

> **Working simulation · open for review.** AI-assisted geographical comparison. All terminals, demands and prices are hypothetical. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Maritime%20meeting%20places).

**The strongest case for a Gulf meeting place comes from combining cheap sea travel with a river corridor inland.** In this model, when Mediterranean, East African and South Asian households exchange equally across regions, cheap short sea legs favour the southern Red Sea. Give a connected chain of river communities a large transport advantage across the exposed Gulf and the preferred meeting place moves near Hormuz. Both histories allow frequent visits to the same inland settlements.

A place can matter because strangers routinely meet there, because intermediaries move goods through it, or because local households supply a large market. A traveller might change boats, exchange cargo or call on an obligation from an earlier visit. Only the cost of the geographical detour is measured here. Population size, trust, safety, seasonality and political control could outweigh it.

![Mean added cost for a shared exchange point at three sea levels](gulfmarket.png)

## Which routes pass near the same place?

We placed two coastal terminals in each of three regions, near the Aegean and Cyrenaica, the Horn and equatorial East Africa, and Gujarat and Malabar. For each of 12 cross-region pairs, calculate the extra cost of visiting one dry cell along the way, divided by the cheapest unrestricted journey cost. The score is the mean of those fractions. Low scores mean many exchanges could meet with little added travel. The model permits repeated handoffs across land and water.

The table reports percentages at −65 m. Each named column uses the best cell within 150 km of a fixed reference point. The last column searches the full grid.

| Scenario | Nile | Levant | Lower Mesopotamia | Hormuz | Aden region | Best anywhere |
|---|---:|---:|---:|---:|---:|---:|
| Equal exchanges | 31.1 | 27.1 | 33.3 | 26.3 | 6.3 | 6.3 |
| Mediterranean–South Asian exchanges weighted 16 times | 11.0 | 6.0 | 6.0 | 4.4 | 13.3 | 4.4 |
| Equal exchanges, cheap mapped rivers | 25.3 | 25.0 | 28.1 | 20.2 | 14.3 | 14.3 |
| Equal exchanges, also cheap Gulf valley | 20.5 | 20.1 | 20.7 | 14.1 | 24.0 | 14.1 |
| Cheap rivers and valley, 16 times east–west weight | 16.1 | 7.0 | 3.5 | 2.4 | 60.3 | 2.4 |

Comparisons are most informative **within rows**. Faster rivers also lower the cost of bypassing a proposed meeting place, so a score can rise when travel improves. The 16-fold weight gives four east–west pairs 8/9 of total weight. It is an extreme sensitivity check. Even in the last row, lower Mesopotamia is competitive without being the cheapest.

## What makes the result change?

* With the baseline fixed, dropping any single terminal keeps the optimum near Bab el-Mandeb across all three sea levels. Moving both African terminals north to the Red Sea moves it north at all three levels. Permitting much longer offshore legs moves it to the Horn terminal itself.
* Discounting the mapped river corridors alone puts the optimum near Hormuz at −31 m and near Bab el-Mandeb at −65 and −85 m. Adding a conjectural low-cost valley from the modern Shatt al-Arab mouth toward Hormuz puts it near the strait in all three cases. This deliberately favourable connection is a hypothesis. See the [sill and sediment checks](GULFSILL.md) for why marine access is uncertain.
* A populous interior would generate its own demand. We gave **no inland destination** an automatic market. That choice helps isolate transit geography and could understate the Nile and Mesopotamia as producers or consumers. Demonstrating the largest network would require evidence about who exchanged, how often and with which partners. An ancestry gradient [cannot supply that information](HUBNETWORK.md).

## Reproduction and limits

Run `sh replay_gulfmarket.sh` here with uv and curl. [Code](gulfmarket.py), [results](gulfmarket.txt) and [tests](test_gulfmarket.py) include the grid, weights, terminal snapping, price sensitivities and checks on routing through an endpoint. Named results in order are Nile, Levant, northern Red Sea, lower Mesopotamia, Hormuz, Aden, Gulf interior and Oman.

We use the [GMT 10 arcminute terrain grid](https://oceania.generic-mapping-tools.org/server/earth/earth_relief/) from 15–85° E and 5° S–45° N. At each level a terminal moves to the nearest coastal land cell. Only seas connected by edges to Mediterranean, Red Sea or Indian Ocean seeds are used. Adjacent grid centres connect in eight directions, disallowing corner shortcuts between separated same-surface cells. Baseline water cells must be within three grid spacings of a nonmarine cell. Water costs half as much per kilometre as land. Mixed edges average the rates and add 30 land-km equivalents for changing mode. We test zero handling, 30 grid spacings offshore and water costs from one quarter to parity.

River scenarios discount adjacent dry cells touched by selected [Natural Earth](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-rivers-lake-centerlines/) Nile, Indus and Tigris–Euphrates lines to one quarter of land cost in either direction. A separate scenario extends the discount along a hand-drawn Gulf axis. These generous assumptions ignore portage and can connect nearby channels. Terrain gradients and freshwater availability are absent. The coarse network cannot resolve the fine sill or guarantee identical ocean connectivity. It estimates the relative cost of one shared meeting place, without assuming that any such institution existed.

[What if inland partners participate and households can bypass either of two meeting places?](GULFRELAY.md)
