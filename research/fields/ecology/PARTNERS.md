# When several camps need the same partner

> **Working reconstruction · open for review.** AI-assisted comparison of reported harvests and hypothetical arrangements for sharing them. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Harvest%20partners). Evidence about actual destinations, harvest locations and reserves would be particularly useful.

[What changes when earlier reserves carry forward?](RESERVES.md)

The [Nunavut Wildlife Harvest Study, printed page 409](https://storage.googleapis.com/public.assets.arcticeider.com/education/edu_uploads/nunavut-wildlife-harvest-survey.pdf#page=404) records an important decision at Resolute Bay. The local hunters' and trappers' organisation had banned community hunts of Peary caribou for conservation in 1994. The community reported ordering caribou from elsewhere. Some animals in its figures came from other areas. A low count could reflect a rule that people chose to respect while they still wanted the meat.

That account makes outside access part of the history. It also makes the arithmetic harder. An apparent local harvest may already include the benefit of a distant connection. Here I use the survey to ask how much room there was for **additional** sharing, taking the recorded distribution as the starting point. I cannot recover who actually helped whom.

## How many calls for help could be answered at once?

I followed [eleven Baffin reporting areas](HARVEST.md) from June 1996 through May 2001. I compared each area's estimates with its own mean for the same calendar month. In **185 of 660 area-months** both caribou and ringed seal estimates were below that benchmark. A low June in two areas counts twice. I then tried three hypothetical rules for responding in the same month.

| What a partner must have above its own benchmark | A candidate somewhere | Change partners each month | Best fixed pairs over five years |
|---|---:|---:|---:|
| Any increase in both hunts | 114 | 54 | 34 |
| Enough of each to fill both gaps | 52 | 36 | 17 |
| Enough even if only a quarter of each increase is available | 19 | 18 | 10 |

The first column lets everyone name the same candidate. The next lets each partner answer one call, choosing the largest set of disjoint matches each month. The last tries all 10,395 ways to pair ten areas and leave one unpaired for five years. The direction of help can reverse. There is no travel cost and no limit on distance. The first row measures timing alone.

In 71 of the 185 cases no area was above usual on both hunts. In another 60 the one-partner rule prevented simultaneous matches. Allowing partners to change made room for 20 more matches than even the best fixed arrangement. An arrangement permitting several households to draw from the same large catch could perform differently.

There is also a cost to facing the same years together. I kept the two hunts and all months of each local year together, but allowed each area an independent choice of which year's observations to use. The expected number of flexible matches in the first row rises from the observed 54 to **88.95**. The calculation combines the counts of potential helpers and recipients over all possible choices. Shared trends, survey coverage and changes in effort could also produce this difference. It cannot identify a common environmental shock.

## Would the best partnership still work later?

I set the monthly benchmarks using only the first three years and chose fixed pairs using only those years. Under the rule requiring enough of both animals, the best arrangement covered nine early cases. In the next two years it covered **one of 105**. An arbitrary fixed arrangement averaged 1.09. Even changing partners each month with full knowledge of the outcomes covered only six. All comparisons here keep the earlier benchmarks.

This was a particularly difficult pair of years by that measure. Of all ten ways to set aside two years and compare them to the other three, the last two had the smallest ratio of above-average to below-average amounts for both species. Some other splits had more than enough in aggregate. The later result should carry little weight as an estimate for a typical period.

## What if people could draw on stores instead?

Now drop the one-partner restriction and handle each species separately. Count every amount below the area's monthly benchmark, including months when only one hunt was low. Divide the amount replaced by the total amount below benchmark. Larger gaps have more weight. A pooled store can cover several areas from one catch. A local store can use only its own area's earlier excess.

| Rule | Caribou, all five years | Ringed seal, all five | Caribou, last two | Ringed seal, last two |
|---|---:|---:|---:|---:|
| Share immediately across areas | 50.8% | 42.2% | 23.2% | 26.6% |
| Store locally up to six months | 47.7% | 41.0% | 16.3% | 15.2% |
| Share and store up to six months | 72.2% | 64.0% | 27.3% | 29.0% |

I start each comparison with empty stores, draw down the oldest supplies first and assume no losses before expiry. I allow fractions of estimated animals, with no conversion between species. The five-year columns use the five-year mean, which forces the total increases and decreases to balance by construction. The last two columns use the first three years as a reference and assume nothing carried over at the start of year four.

With that earlier reference, the total above benchmark could cover at most 4,344 / 15,903 of the caribou gap and 10,907 / 37,622 of the seal gap. Units are thirds of estimated animals because the baseline averages three years. Even perfect storage cannot lift either above 30% without opening reserves or outside supplies. Removing Resolute Bay leaves both ceilings near 27%.

## What would make a shore valuable?

A family could maintain ties along a coast because a relative can lend a boat, give notice of a run or arrange permission to hunt somewhere else. In [a later study of ten related households in Clyde River](https://journalhosting.ucalgary.ca/index.php/arctic/article/view/67265), researchers documented sharing of food and expensive equipment among kin. That is evidence for sharing within one extended family. It does not supply the intercommunity links in this simulation.

For an earlier coast I would distinguish a place that produces a lot from a place where people can reach alternatives during a bad season. If nearby communities are short together, control of a route to a different catchment or of stores laid down before the downturn could matter more than the number of neighbours. Repeated partnerships might also build skills, trust and obligations that a monthly rearrangement cannot buy. The simulation gives those benefits no value.

The survey measures estimated harvest, with reporting and sampling uncertainty. None of these calculations measures hunger, calories, need, actual transfers or the political arrangements of ancient societies. A change in the rules of hunting can change the record even when animal abundance is unchanged.

## Reproduction

Run `sh research/fields/ecology/replay_partners.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_partners.sh) checks the source report hash. [Analysis](partners.py) uses the [monthly table reader](harvest.py). In the [output](partners.txt) factor 0 tests timing, 1 requires full replacement and 4 limits availability to one quarter. Storage blocks list caribou first. [Tests](test_partners.py) compare matching with every three-by-three graph, storage with direct matching of units and the independent-year calculation with enumeration. [Lean](Partners.lean) checks conditional capacity and inventory bounds, including the minimum outside contribution needed to reach half replacement.
