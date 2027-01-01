# Which ancient groups distinguish a second gateway at Hormuz?

> **Working reanalysis · open for review.** AI-assisted check of our own route model. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Hormuz%20route%20contrast). Independent evidence from the early expansion along the northern Indian Ocean would be especially useful.

[How much does one family influence this comparison?](HUBOASIS.md)

**All four groups that gain a shorter route via Hormuz in our [two-gateway comparison](HUBNETWORK.md) come from Bronze Age Central Asia.** The model asks about an expansion tens of thousands of years earlier. The other 50 ancient groups receive exactly the same distance whether the Hormuz gateway is available or closed.

That makes the small prediction advantage of a single upland point easy to misread. The four later groups can carry inherited information about earlier movements. They also lived through much more recent population changes. [Vallini and colleagues](https://doi.org/10.1038/s41467-024-46161-7) explicitly discuss later expansions. Our test concerns a rule we introduced for access to a second gateway. It cannot settle the geography of early human origins or the importance of coastal technology.

## How much of the shortcut comes from the map?

The table gives distance from the upland point minus distance from Hormuz in km. Positive values favour Hormuz. Ages are group means from [Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx). We use the 54 dated groups above 75% estimated West Eurasian component in Supplementary Data 11.

| Group | Years BP | Direct | Direct to grid centre | Eight directions | Eight directions, all land |
|---|---:|---:|---:|---:|---:|
| DashtiKozy_BA | 3,467 | 7.06 | 14.15 | 96.85 | 96.85 |
| Dzharkutan_BA | 3,676 | 27.99 | 31.86 | 131.00 | 131.00 |
| Kashkarchi_BA | 3,050 | 36.17 | 37.43 | 137.63 | 137.63 |
| SappaliTepe_BA | 3,824 | 33.12 | 35.75 | 134.25 | 134.25 |

We used the same two points throughout, 28.75° N 52.75° E and 26.25° N 56.25° E. Direct distances follow great circles. Moving destinations to the nearest half-degree cell centre changes the difference by at most 7.1 km. Requiring paths to follow grid edges or diagonals then adds 83–100 km to the difference. Removing the fivefold water penalty leaves both route lengths unchanged for all four. The excess largely comes from directional constraints in our graph.

The [relief grid](https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_10m_p.grd) gives a minimum sampled height of −79.5 m along each direct Hormuz arc at ten arcminute resolution. That clears our assumed −80 m sea level by just half a metre. Modern relief, coarse cells and uncertain past sea level make a continuous dry route uncertain. Neither calculation includes slope, fresh water or political access.

## A network needs to be cheap to use

Suppose using Hormuz adds a fixed travel cost. At a cost equivalent to 40 km, all 54 direct distances revert to the upland distances. The graph still changes four. This is a sensitivity calculation. We have no estimate for the actual cost of maintaining links, gaining passage or transferring resources. A network that transmitted knowledge or connected marriage partners could matter even where it saved no walking distance.

We fit KB, the corrected Kostenki14 sharing measure, against distance and log(1 + age in millennia) with an intercept on the 50 unchanged groups. We then predicted the four others with the same coefficients under both rules. Root mean squared error rises from .0036919 to .0037505 with direct distances and from .0037510 to .0040561 on the graph when Hormuz becomes available. Only SappaliTepe_BA improves in each case. The four outcomes were withheld from regression fitting. Earlier choice of reference points used overlapping data, and these neighbours need not be independent.

## How far does the conclusion travel?

* Moving each point by up to one half-degree per axis among modelled dry cells yields 72 pairs. With direct distances, 22 pairs change no groups and eight affect one group older than 5,000 years, Geoksyur_C at 5,053 years. No pair changes any group older than 5,100 years under either method. These are sensitivity counts with no probability weights.
* Raising the component cutoff to 82.5% leaves 37 groups and zero changes at the original points. Across all 66 dated rows the direct comparison gains one older group, MA1 at 24,320 years and 66.42% estimated component. The graph also gains Sarazm_C at 5,488 years. This wider panel changes the ancestry comparison as well as the geography.
* [Comparing two exclusive origins](HUBPOWER.md) changes distances for many more groups. The exact equality here applies to the nearer-gateway rule only. A predictive tie under that rule gives little evidence about how often either gateway was used.

Run `sh replay_hubcontrast.sh` here with curl, uv and elan. The [replay](replay_hubcontrast.sh) uses [pinned inputs and graph](oahub.py), [analysis](hubcontrast.py), [numerical report](hubcontrast.txt) and [tests](test_hubcontrast.py). [Lean](HubContrast.lean) checks that a fixed prediction function gives identical results when the alternative costs at least as much, and the 40 km implication conditional on an external bound. It does not verify the geography.
