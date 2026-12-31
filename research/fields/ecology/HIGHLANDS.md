# When could we see both the travellers and the gifts?

[Bead styles](BEADS.md) · [Southern African ancestry](../diversity/OAKFLOW.md) · [The people who kept teaching](../diversity/WITNESSES.md)

> **Working reconstruction · open for review.** AI-assisted comparison of two published records. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lesotho%20bead%20chronology). No genetic data were linked to artefacts or people in Lesotho.

Imagine a family that can go up into the mountains when food runs short below. It keeps relatives there, or it knows people who will recognise an obligation carried by a small gift. Over many seasons the arrangement could lead to marriages, or the same neighbours might return home every time. A bead can pass through several such relationships in a lifetime.

**The strongest reconstruction I can defend here is repeated contact across very different habitats.** Whether the same families sustained it across generations remains open. The evidence for movement includes some unusually old inland finds. A story of coastal innovation has to make room for inland communities capable of maintaining distant connections, including connections that may never have touched the sea.

## How often does the shell point beyond the highlands?

I extracted Table 1 from [Stewart and colleagues' study of Melikane and Sehonghong](https://sites.lsa.umich.edu/brianstewart/wp-content/uploads/sites/1097/2023/06/Stewart_etal_2020PNAS.pdf), counting the repeated assay of one bead only once. The researchers compared strontium isotope ratios in the shell with measurements of local materials and animals on different geological formations. Their geographical argument also uses where ostriches could have lived, the scarcity of manufacturing debris and the assumption that some nearer eastern sources can be ruled out.

| Upper reference value for ⁸⁷Sr/⁸⁶Sr | Beads above it, of 27 | Distinct site and layer combinations | Study's minimum distance under those geographical assumptions |
|---|---:|---:|---:|
| Highland baseline 0.71368 | 21 | 6 | 109 km |
| Lower Stormberg 0.71600 | 8 | 5 | 111 km |
| Beaufort 0.71623 | 6 | 4 | 164 km |
| Ecca/Dwyka 0.71732 | 3 | 3 | 326 km |

All four counts reproduce and survive subtracting two reported standard errors from each bead measurement. The thresholds are nested. The exercise holds the geological samples and assumed ostrich ranges fixed. It cannot account for unmeasured sources or changes in habitat. The distances refer to shell displacement from a proposed source to the vicinity of the shelters. They do not measure anyone's itinerary.

Three beads stand out even against the outermost comparison. Their contexts span 31,900–33,700, 12,600–13,400 and 150–3,300 years before present. The oldest and next oldest intervals have **18,500 years between their nearest ends**. Less extreme ratios support other movements. At the lower Stormberg threshold all three broad phases are represented, but a single layer supplies the entire early Holocene contribution. Removing that layer would remove a phase even though the count of qualifying beads falls only from eight to six.

A network can persist without dropping durable evidence in every generation. Families can also rebuild distant connections when circumstances recur. These histories differ profoundly in what a child can inherit. The gaps between dated contexts do little to decide between them.

## Which generations could also appear in the genetic record?

For a deliberately limited check I used only the **28 newly reported genomes** in the [southern African study](https://www.nature.com/articles/s41586-025-09811-4), with dates from [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx). My shore comparison groups Matjes River, Great Brak River Cave, Cape St Francis and Hartenbos together and puts every other site in a second group. That second group is a broad geographical comparison. It cannot stand in for the people of the Lesotho shelters.

Ask whether **any one date** falls inside a bead context, a shore genome interval and a second-group genome interval. This is a generous test of time coverage before even asking who could have met whom. It mixes contextual age estimates with reported burial intervals. I used the printed endpoints as hard bounds, without treating any year as more probable than another.

* The entire intersection is **505–550 years before present**. Only Melikane layer 2 supplies it. That layer covers 150–3,300 years before present. The 45-year width comes from the other evidence. It gives no reason to put a specific bead in those years.
* Remove layer 2 and there is no intersection. Restrict the genomes to the diploid analysis and there is none even with layer 2. At Sehonghong's early Holocene layer, at least **5,780 years** separate the most widely spaced members of even the closest possible trio. The old shore genomes do have contemporaries among those bead contexts. The other genome group is too recent.
* Moving every shore interval 400 years younger as a sensitivity exercise adds a 1,725–1,890 window and a single touching endpoint at 150. A shift of 600 years produces a diploid overlap of 1,500–1,525, still dependent on layer 2. These are hypothetical shifts, not estimated reservoir corrections.

The narrow intersection says something about the choice of evidence. It says nothing about when contact began. Other genomes, especially directly dated people from the valleys linking different environments, could change this comparison. [Broader African ancient DNA work](https://doi.org/10.1038/s41586-022-04430-9) infers much older population interactions from younger remains. Such inference does not require the people who met to have been sampled.

## Back to an earlier shore

For a coast around 100,000 years ago, I would allow the most important place in a family's history to change with the season. A landing could be the place to train a crew. A valley gathering might determine who could join it next year. Relatives further inland could keep children safe through a bad season or refuse them admission. The same social geography could connect settlements through exchange while leaving most marriages local. It could also keep population ancestry broadly stable as households moved repeatedly.

The highlands make the inland part of that account worth taking seriously. They supply no date for seafaring, evidence of expulsion from the coast or demonstration that the objects were gifts. People moving with their own possessions and chains of exchange both fit. An especially useful comparison would pair dated evidence of bead manufacture and childhood mobility along the same drainage with ancestry estimates from the same periods. That would help distinguish households moving through several habitats from objects crossing a series of short social boundaries.

## Reproduce

Run `sh research/fields/ecology/replay_highlands.sh` with curl, uv and Lean 4.36.0 through elan. [Runner](replay_highlands.sh) · [source hashes and calculations](highlands.py) · [aggregate results](highlands.txt) · [tests](test_highlands.py) · [Lean](Highlands.lean). Dates are years before present and ratios use millionths in the output. The three intersection columns use all beads, omit Melikane 2, then use only beads above the Ecca/Dwyka limit. Tests compare the interval code with explicit year sets. Lean verifies the minimum span condition for three intervals, conditional on their endpoints. Neither calculation infers ancestry or routes.
