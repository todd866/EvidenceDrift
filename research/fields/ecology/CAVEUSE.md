# How safe was a cave on the Atlantic shore?

> **Working analysis · open for review.** AI-assisted reanalysis of published aggregate counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=El%20Harhoura%202%20recovery). Particularly welcome are the denominators for bone surface observations and counts by excavation unit.

A family returning from the beach might know which shelters were occupied, who would share a fire and where to take children if a cave was unsafe. Those arrangements could make a dangerous stretch of coast attractive. They could also give a family controlling several shelters considerable bargaining power. In the [Témara meeting network](TEMARAFAMILIES.md), the same cave could be a useful landmark for generations while remaining an unreliable place to sleep.

**The two layers closest to our question about life around 100,000 years ago contain no reported bear, leopard, lion or spotted hyena remains. A sample their size would miss all four about half the time even in younger deposits where we know they occur collectively.** That leaves room for both predictable shelter and costly coordination over access.

## How informative is the silence?

I read the [2012 excavation tables V and VI, printed pages 36–37](https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf#page=38) for El Harhoura 2, Morocco. The [occupation inventory](https://osf.io/download/g3x6w/) gives layers 8 and 9 ranges of 81–103 and 102–114 thousand years ago. Both intersect 95–105 thousand years ago. Pooling them gives a generous sample for that question. Individual remains could fall well outside the window.

The main excavation has 244 and 60 reported macrofaunal items in those layers. Three canid remains occur in layer 8. I count only the four named large carnivores as hits, including brown bear regardless of diet. Blank or unlisted cells give zero reported hits. Layer 10 has three bear remains among just 41 items. Adjacent layers can look very different.

For comparison I used layers 2, 3 and 4a, the younger El Harhoura 2 group discussed by [Campmas and colleagues](https://www.sciencedirect.com/science/article/pii/S0047248414001869). The main excavation has one bear, two leopard, one lion and nine spotted hyena remains among 6,085 items. Draw as many items as survive in the older pair, uniformly without replacement. With K hits among N items and m draws, the fraction missing every hit is C(N−K,m) / C(N,m).

| Items allowed in both samples | Younger items | Older draw | Chance of zero |
|---|---:|---:|---:|
| Published macrofaunal total | 6,085 | 304 | 51.3% |
| Remove unidentified mammal and indeterminate rows | 3,693 | 202 | 48.1% |
| Four taxa plus Antilopinae | 1,173 | 34 | 68.1% |
| Four taxa plus canids | 141 | 3 | 74.6% |

All four comparisons retain the same 13 hits. Including the rear of the cave for layers 2 and 3 gives 16 among 6,797 and a 48.0% miss fraction using the first rule. Dropping layer 2 from the main comparison gives 53.5%. The rear columns and the main dig need not represent equivalent deposits.

These are exact subsamples of published totals. A carcass can produce many pieces, a carnivore can leave without dying there, and recovery and preservation change between layers. The first draw size bringing misses below 5% is 1,252 in the main reference collection. That number has no direct interpretation as an excavation target or an estimate of animal density.

## Who used the shelter?

A [separate study in the same volume, printed pages 71–76](https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf#page=73) examined 504 individually recorded layer 2 finds from 2003–09, excluding sieve material. Keep this younger sample separate from the 578 in the main inventory. Only 40.1% had more than half the surface readable. The prose puts digestion near 5%, while the table on printed page 72 gives 3.2%. I use the table, conditionally.

If all percentages use 504 and round to the nearest tenth of a percentage point, tooth marks imply 23 items, digestion 16, cutting one and burning 12. The last two agree with explicit counts. Allowing every possible overlap gives **23–39 items with either animal trace and 12–13 with cutting or burning**. At least ten animal-trace items would lack both of the latter signs. Zero shared items is feasible too. If the denominator changes with surface visibility, the reconstruction needs the original tally sheets.

Even a bone with both kinds of marks could have been scavenged long after people left. Burning can occur incidentally. The authors consider a carnivore accumulator plausible. Assigning the whole layer to people because there are tools, or to hyenas because digestion occurs, would lose the sequence of visits. Neither trace count measures time spent in the cave.

For a reconstruction of [predator landscapes](MOSAIC.md), I would keep coastal productivity, danger and cooperation together. A party that could send a scout ahead, delay its return or rely on another household might use more of the shore at lower personal risk. The same flexibility could leave fewer cave deposits per shore visit. A useful next observation would be the position of marked bones relative to successive hearth surfaces and den deposits within each sector. That could establish an order of events even where the open-air camps are gone.

## Reproduction

Run `sh replay_caveuse.sh` from this directory. The [replay](replay_caveuse.sh) fetches the book temporarily. The [script](caveuse.py) checks its SHA-256, extracts the inventory by page coordinates and uses manually entered percentages from printed pages 72–73. Compare the [output](caveuse.txt) with the tables. The [tests](test_caveuse.py) check small draws by enumeration, the threshold and frame sizes. [Lean](CaveUse.lean) checks conditional rounding and overlap inequalities only. It cannot verify trace attribution, the common denominator or any political arrangement.
