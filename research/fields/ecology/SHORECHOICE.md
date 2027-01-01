# How much cooperation would the shore require?

> **Working reconstruction · open for review.** AI-assisted geographic sensitivity analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20shore%20choice). Evidence about where people worked and what restricted access could change the interpretation.

Imagine two stretches of coast with identical patterns of shell collecting. Along one, every family will shelter every other family. Along the second, each family will shelter only its immediate neighbours. Could the second arrangement support the same journeys?

**On every Témara shore map examined here, three neighbour agreements cover every destination where six agreements could provide a fallback.** This holds when one home becomes unavailable, each party needs just one alternative, and each home has the same distance allowance. A single kilometre of difference at one base can break the result.

This complicates the political reading of the [earlier shelter calculation](SHOREHOSTS.md). A few durable local promises could support extensive movement. Even a complete record of the destinations with backups would leave open how far obligations extended. More distant relationships could still matter for food sharing, collective defence or finding a second host if the first refused.

## What makes the chain work?

In order along the shore the four bases are Contrebandiers (C), El Mnasra (M), El Harhoura 2 (H) and the Dar es-Soltan locality (D). Keep the C–M and H–D agreements. Add M–H. For each dry work cell within one kilometre of the Atlantic, list the homes within walking range.

If only M and H reach a cell, each can take the other in. If C also reaches it, C can turn to M. The same logic applies to every consecutive run of homes. An isolated home has no possible backup there even with universal hospitality. But if C and H reach the cell while M cannot, C needs a more distant agreement. [Lean](ShoreChoice.lean) checks both directions of this equivalence for all sixteen access patterns. It applies to these four ordered homes.

I checked 132 related maps for each whole-kilometre allowance from four through ten. None of the 924 combinations produced a gap along the shore. At five kilometres M–H adds at least one home and destination combination beyond each competing single addition on every map. As a result **no common weighting of journeys by frequency can make another addition cover more**. Zero weight on the distinguishing trips can produce a tie. The comparison holds the journey weights fixed across agreements.

Two changes expose the limits of this result.

* Let routes to or from M have a four-kilometre limit while the other bases retain five, perhaps because of an approach cost. Now 47 maps have at least one shore cell where another agreement adds an option the chain misses. At 95 ka on the finer published-position grid with sea level −34.24 m, one cell is 4.954, 4.767, 4.245 and 7.003 km from C, M, H and D. Only C and H qualify. This is a restriction on routes at M, independent of who travels.
* Allow work anywhere on dry ground at six kilometres. Gaps appear on 33 maps, all from one combination of coordinates and grid size. At five kilometres none appear even on this expanded ground. The comparison gives weak grounds for claiming a uniquely coastal advantage.

## Who would value the extra agreement?

The central 100 ka map gives M four newly covered cells out of 36 and H twenty out of 43. If families favour short walks, those counts can misrepresent the fraction of outings affected. The table shows the percentage of each home's trips gaining a fallback under M–H, with the original local agreements in place.

| Weight per reachable cell | M | H |
|---|---:|---:|
| Equal | 11.1% | 46.5% |
| Halves each additional kilometre | 4.6% | 38.7% |
| Halves each additional half kilometre | 1.5% | 30.3% |
| Halves each additional quarter kilometre | 0.1% | 18.3% |

If each family simply chooses the closest work cell with a backup, M–H shortens **neither** family's outbound journey on this map. Across the 132 five-kilometre maps it improves the minimum for M on seven and for H on 52. The extra agreement could matter most when a party needs a particular stretch of shore.

Now allow families to prefer different cells for any reason. Give each reachable cell a weight from one to four within each home, then normalise separately. The lowest possible share for H is 20/(20 + 4 × 23) = 17.9%. The highest for M is 16/(16 + 32) = 33.3%. **The ordering reverses.** This construction favours M’s newly covered cells and H’s previously covered cells. It does not require either family to abandon any destination.

Under equal weights H gains more on 115 maps, less on 15 and the same on two. With up to twofold variation the advantage for H is guaranteed on only 53 maps. Fourfold variation permits M to gain more on all 132, choosing weights separately for each map. The model supplies no reason to expect these extreme preferences. It shows why the map supports a conclusion about access more readily than one about bargaining power.

## Evidence and reproduction

The [chronology and positions](TEMARAFAMILIES.md) draw on the [occupation inventory](https://osf.io/download/g3x6w/). Eleven dates from 95 to 105 ka, three [sea levels](https://doi.org/10.25921/rd66-5820), two sets of site positions and two resolutions of [ETOPO relief](https://doi.org/10.25921/fd45-gt74) give the 132 maps. The [route model](TEMARASHORE.md) omits slope, tidal timing and ancient topographic change. The maps share data. Neither co-residence nor the agreements have been established. The [cave evidence](CAVEUSE.md) cannot set a closure probability.

Run `sh research/fields/ecology/replay_shorechoice.sh` from the repository root. The [replay](replay_shorechoice.sh) checks input hashes. The [script](shorechoice.py) computes bounds by assigning maximum weight to negative differences, minimum to positive ones, then weighting neutral cells to minimise the normalised difference. [Tests](test_shorechoice.py) compare the bounds with exhaustive endpoint assignments and check the gap rule, distance weighting and unequal limits. In the [output](shorechoice.txt) a rival option means an extra destination for a specific home beyond the chain. Distance rates count halvings per kilometre. Map averages weight each scenario equally.
