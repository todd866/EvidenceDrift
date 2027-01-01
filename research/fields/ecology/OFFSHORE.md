# What did people carry to the springs before the sea came in?

[Did the walking route disappear before the sea reached the springs?](ISLANDCUT.md)

> **Working reanalysis · open for review.** AI-assisted calculations from published totals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Murujuga%20stone%20comparison). The figures below count pieces. The number of journeys is unknown.

A family travelling across a plain could stop at a spring with stone picked up several days earlier. Another group could bring a tool obtained from relatives. Both could leave flakes beside the water. Thousands of years later the spring and the route are underwater, while the stone source appears on an island.

[Benjamin and colleagues](https://doi.org/10.1016/j.quascirev.2026.110307), working with Murujuga Aboriginal Corporation Rangers in Western Australia, report two newly investigated places at depths of about 11–15 metres. One is a spring near a previously investigated spring. The other is a rocky outcrop by a former river channel. They infer inundation at least 9,000 years ago. That constrains discard dates to the extent that the objects belong to those land surfaces.

**I favour a landscape in which people brought stone from several geological areas to freshwater stops and used nearby stone at the river outcrop.** The surprising result is how much of the difference between places remains after removing every piece assigned to the most distant source. Local geology alone could account for much of that residual contrast. Whether the springs also drew people from several communities remains open.

## What the dives recovered

I reconstructed the counts from [sections 2.4, 3.5 and 4.2 of the article](https://researchonline.jcu.edu.au/94524/1/benjamin_etal_2026_quaternarysciencereviews.pdf). The reported sample sizes and rounded percentages uniquely determine the two new rows. The columns are rock types assigned using portable X-ray fluorescence. The middle column groups three rock types that overlap in the classification.

| Place | Granophyre | Andesite, basalt or dolerite | Volcaniclastic sedimentary | Total |
|---|---:|---:|---:|---:|
| Earlier spring WH1 | 6 | 1 | 1 | 8 |
| New spring WH2 | 5 | 0 | 4 | 9 |
| River outcrop MRH | 3 | 9 | 0 | 12 |

The authors place the nearest mapped source of the last column about 23 km from the springs. They put the nearest candidate for the middle column about 10 km from the springs and much closer to the outcrop. I therefore count just the last column under their greater-than-20-km definition. A closer submerged source could change the transport inference for all five pieces together. The authors also note that the outcrop boulders themselves were not sampled for comparison.

At WH2, eight dives at a typical 40–45 minutes give approximately 1.50–1.69 confirmed pieces per team bottom-hour. At MRH, fourteen dives averaging 40 minutes give about 1.29. This calculation treats each reported dive as one team interval. Search paths, visibility, marine growth and the initial decision to collect an object all matter. Neither a searched-area denominator nor a probability of recognising each object enters these rates. The team targeted promising features. Two successful searches cannot tell us the fraction of the shelf that was occupied.

## Two different questions about the same finds

**How different are the mixes?** Pool the nearby springs, then allocate 17 of the 29 pieces to them uniformly, holding totals for each rock type fixed. Summing probabilities of tables no more likely than the observed one gives 0.000339. Exclude all five volcaniclastic pieces and repeat with 12 pieces at each setting. The result is still 0.002759. The granophyre to middle-column odds differ by a factor of 33, from 11 to 1 at the springs to 3 to 9 at the outcrop.

A missing-piece calculation gives scale to that contrast. Add eight middle-column pieces at the springs and eight granophyre pieces at the outcrop and both ratios become 11 to 9. **No addition of fifteen pieces anywhere can close the gap.** Only those two kinds of additions help. [Lean](Offshore.lean) checks that even the most favourable split of fifteen falls short. The calculation keeps observed classifications fixed. Sixteen pieces could be a small fraction of what remains on the seabed.

**How surprising is it that all five distant-source pieces occur at the springs?** Under the same random allocation the chance is about 5.2%, the number of ways to choose five places among 17 divided by the number among 29. Against the outcrop separately, the corresponding figures are 40% for WH1 and 2.1% for WH2. If the four WH2 pieces represent one independent unit and we keep every other piece separate, the pooled chance rises to 28%. This is a sensitivity scenario. Refits or more specific sourcing would help tell us how many units to count.

These exploratory calculations assume exchangeable pieces or units. A quarry, a tool-repair stop and a place where people gathered could each violate that assumption for different reasons. The two springs are only about 140 metres apart. We have one comparison outcrop. Even under independent sampling, zero detections in twelve draws is compatible with a source share up to about 22% at the one-sided 95% limit. The calculation gives no regional frequency of gathering places.

## Where the seafaring inference stops

The mapped source is on an island today. The paper explicitly considers travel on foot before rising water separated the islands. A sequence of exchanges could also move stone farther than any one person travelled. The discovery strengthens the case that submerged freshwater places can preserve evidence of connections across a landscape. A dated crossing would require knowing whether water separated the source and destination **when the stone moved**.

For a reconstruction around 100,000 years ago, I would map the changing connections between springs, river crossings, rock sources and the shore alongside [the area of shelf exposed](SHELFAREA.md). A sea-level rise could cut a walking route, increase the value of a boat and bury the earlier meeting place in the same historical sequence. This much younger example shows why the lost route matters. It cannot date the invention of boats or identify who governed the spring.

## Reproduce

[Input and calculation](offshore.py) · [full results](offshore.txt) · [tests](test_offshore.py). The site totals, percentages, earlier spring counts and dive times are manual inputs from sections 2.2, 2.4, 3.3, 3.5 and 4.2. The tests check the aggregate reconstruction and conditional enumeration. The chemical classifications are taken as published. No images or find positions are reproduced.

```sh
python3 -B -m unittest test_offshore
python3 -B offshore.py | diff -u offshore.txt -
lean +leanprover/lean4:v4.36.0 Offshore.lean
```
