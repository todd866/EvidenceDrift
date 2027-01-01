# Could two people account for the repeated contacts between camps?

> **Working analysis · open for review.** AI-assisted reanalysis of published proximity networks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Repeated%20contact%20between%20camps). Only aggregate results are reported.

**No, at a threshold of 16 proximity records per pair.** In one coastal Agta network, even removing any two adults leaves at least **57 pairs from different camps** with that many records. In a separate forest network the guaranteed minimum is **three pairs**. Both figures are lower bounds. Their difference cannot establish how many more repeated connections either network actually had.

This bears on a question about coastal specialisation. Imagine that only two people can repair a boat. Their neighbours might still have many opportunities to carry the knowledge elsewhere once they have learned it. The same network might rely entirely on those two specialists to explain the difficult parts. Extensive contact and tightly controlled instruction could coexist.

## What was observed

[Migliano and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/) studied 53 adults in seven forest camps and 37 adults in three coastal camps in the Philippines. Their sensors recorded proximity within roughly three metres over a month. The authors retained daytime records. Each pair's weight counts recorded signals. Sixteen records could come from a short period together. They need not represent sixteen visits, conversations or lessons.

I checked the [forest](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_Data_file_S3.txt) and [coastal](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_Data_file_S4.txt) files against the published pair and weight totals. They contain pairs and weights without camp labels or timestamps. The [earlier count](CAMPS.md) found similar numbers of distinct outside partners per adult. Outside pairs account for 62.1% of recorded forest pairs and 43.9% of coastal pairs. Their shares of all recorded signals fall to 46.9% and 31.4% respectively.

## What can be established without assigning people to camps?

Retain only pairs with 16 or more records. Use the paper's classification of pairs as within or between camps throughout.

* **Coast.** Of 370 retained pairs, at most 257 could be within camps because only 257 such pairs appeared at any frequency. That leaves at least 113 between camps. Across every choice of two adults the largest number of retained pairs their removal eliminates is 56. At least 57 outside pairs therefore remain.
* **Forest.** Between-camp pairs account for 8,234 records. All pairs below the cutoff together account for 1,122 records. Even granting all those records to outside pairs, the 24 heaviest pairs add only 7,064. This leaves 48 records unaccounted for. At least 25 retained pairs must cross camps. Removing any two adults eliminates at most 22 retained pairs.

The choice of 16 is illustrative. I used powers of two to see where the result breaks. These are conservative floors after removal, using counts and weights alone.

| Minimum records per pair | Forest outside pairs remaining, at least | Coast outside pairs remaining, at least |
|---|---:|---:|
| 8 | 14 | 64 |
| 16 | 3 | 57 |
| 24 | 1 | 29 |
| 28 | 1 | 0 |
| 32 | 0 | 0 |

Zero means this particular argument has run out of information. The coastal file has 59 pairs with exactly 24 records and 56 with exactly 28. The forest counts are three and two. Without timing and sensor histories I would leave open whether the concentrations reflect common activities, recording conditions or both.

## Can one group pass something along?

A connected component allows a chain of contacts if timing permits. I enumerated all positive camp sizes consistent with the number of adults, camps and possible within-camp pairs in the paper. A camp of size n contributes n(n−1)/2 possible pairs. There are 57 possible unordered size distributions for the forest group and one for the coast under a fixed partition. No single camp fits more than 22 or 23 adults respectively.

At the cutoff of 16 the largest connected sets contain 46 forest adults and 35 coastal adults. They must span at least four and three camps respectively. After the most disruptive removal of two adults, the largest sets contain 22 and 29. The coastal set must still connect at least two camps. The forest size alone no longer guarantees this, even though the weight calculation still guarantees outside contacts somewhere in the network.

At 32 records, just **two of 666** possible coastal removals bring the largest set down to single-camp capacity or smaller. The forest figure is **943 of 1,378**. These counts describe the graphs. They are sensitive to sample size and the cutoff. With the mean number of retained partners capped at eight instead, the two networks retain 7.96 and 7.24 partners per adult. The worst remaining largest sets are then 33 forest and 24 coastal adults. Both must cross camps.

## What changes in the reconstruction?

I would keep multiple possible routes between camps in the [inland teaching model](INLANDRELAY.md) and allow a much narrower group to control instruction. Removal here is a check on the recorded network with no replacement or adaptation. An actual departure could prompt visits, new alliances or withdrawal. A chain assembled over a month can also put meetings in the wrong order for a lesson to travel. These observations cannot set transmission rates for the southern Cape 100,000 years ago or identify who exercised authority.

## Reproduce

Run `sh research/fields/ecology/replay_campreach.sh` with curl, Python 3 and Lean via elan. The [runner](replay_campreach.sh) retrieves the two published files temporarily. [Code](campreach.py) verifies digests, rejects duplicate pairs and checks totals. For each candidate number of outside pairs above a cutoff it bounds their combined weight with the lightest and heaviest feasible choices on each side. It subtracts the largest total pair loss from removing two vertices. No feasible camp assignment is required for these bounds, so they may be loose.

The [report](campreach.txt) includes thresholds, all single and double removal summaries and degree caps. Equal weights enter together. [Tests](test_campreach.py) check ties, isolates, small camp sizes and all outside assignments in a toy example. [Lean](CampReach.lean) checks both 16-record inequalities conditional on the aggregate inputs.
