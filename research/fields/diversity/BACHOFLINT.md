# How far did the stone at Bacho Kiro travel?

> **Working archaeological reanalysis · open for review.** AI-assisted reconstruction of published counts. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Bacho%20Kiro%20flint). A cross-tabulation of geological deposit, layer, refit group and tool form would help most.

[Did people overwinter at Bacho Kiro?](BACHOSEASON.md)

**Two distant source regions account for 1,008 of the 1,222 pieces in the early tool-by-material table.** The figure remains striking after separating the early layers from the full cave sequence. The stone gives us a reason to take long-distance connections seriously among inland communities around 45,000 years ago. The same observations allow people to have carried their own tools, obtained them from neighbours or combined both practices.

## Place the people and the stone in time

The [earlier genetic comparison](NEANDSITES.md) included three early people and one much later person from this Bulgarian cave. A [2025 conference abstract, p. 56](https://pure.mpg.de/rest/items/item_3664268_3/component/file_3665434/content#page=56) reports at least six early people after matching teeth and bone fragments. The team reports recent Neanderthal ancestry in all six. This preliminary account adds people to the early occupation. It gives no comparable series spanning the interval to the later genome around 35,000 years ago. The three early genomes in the matrix remain the basis of our comparison.

[Tsanova et al.](https://doi.org/10.1371/journal.pone.0307435) date the main stone assemblages to about 45,040–43,280 calibrated years ago. Their Table 5 pools Initial Upper Palaeolithic layers H through J including contacts. The sediment records repeated activity. We cannot assign a particular blade to one of the sampled people.

## Reconstruct the counts

We summed the early columns of [Table 4](https://doi.org/10.1371/journal.pone.0307435.t004) and checked them independently against the rows of [Table 5](https://doi.org/10.1371/journal.pone.0307435.t005). Several counts in the paper's discussion of early raw materials reproduce exactly when the whole sequence is included.

| Source grouping | Entire sequence | Early layers |
|---|---:|---:|
| Ludogorie groups 11, 12, 13 and 16 | 810 | 794 |
| Same plus less precisely assigned Aptian pieces | 851 | 833 |
| Ravno groups 22–24 | 13 | 4 |
| Nikopol–Asenovo group 33 | 251 | 214 |
| Groups 33–35 combined | 273 | 227 |
| Shumen groups 37 and 61 | 45 | 8 |

Rows overlap. For the main estimate we use only 794 plus 214. The paper puts Ludogorie about 160–190 km northeast and the Nikopol–Asenovo area about 110–130 km northwest. This second connection points toward the Danube. Neither direction identifies a continental migration route.

* **By layer.** The main Niche 1 layer I contributes 825 of the 1,008 pieces. Outside this layer the same groups account for 183 of 231 early entries in Table 4. The broad pattern survives removing the richest layer.
* **By tool.** The two regions account for 58 of 66 blades, 64 of 73 bladelets, 24 of 33 blade tools and 223 of 286 pieces of debris in Table 5. Both of the two cores in that table also belong to these groups. Finished tools and reduction waste both matter. One transported object could produce many flakes at the cave.
* **By coverage.** Table 4 has 1,375 entries across the sequence, compared with 1,369 in the text. Its 1,228 early entries exceed Table 5 by precisely three iron oxide, two limestone and one calcite pieces. This accounts numerically for six without establishing which exclusions were intended. The early share is 82.1% or 82.5% using these two tables.

[Table 1](https://doi.org/10.1371/journal.pone.0307435.t001) lists 2,424 individually plotted early pieces, of which 2,247 were analysed. If each of the 1,008 belongs to a distinct plotted entry, the minimum share is 41.6% of all plotted pieces. Another 205 assignments would secure a majority. The selection of pieces for geological analysis may depend on size and preservation. We cannot carry the 82.5% estimate over to the whole collection without an assumption about selection. The separately sieved column sums to 479 against a printed 480 and is excluded here.

## A geological source need not be the pickup point

Water and slope processes can redistribute flint. The [geological supplement, S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11373871.1/pone.0307435.s015.docx) separates primary and subprimary deposits from secondary and indeterminate ones across the whole sequence. We can bound how many early pieces have the first two labels even though the supplement does not identify their layers.

| Group | All pieces | Early | Primary or subprimary | Possible early overlap |
|---|---:|---:|---:|---:|
| 11 | 598 | 587 | 52 | 41–52 |
| 13 | 208 | 203 | 26 | 21–26 |
| 33 | 251 | 214 | 30 | 0–30 |
| 12 and 16 | 4 | 4 | 0 | 0 |
| **Combined** | **1,061** | **1,008** | **108** | **62–108** |

For example, only eleven group 11 pieces fall outside the early layers. At least 41 of the 52 must therefore be early if these are the same inventories. All 30 in group 33 could fall outside. These bounds describe recorded deposit categories. Neither category measures a human journey. Indeterminate pieces may also have travelled far.

## What this adds to the coastal hypothesis

Long supply lines and careful tool maintenance were already possible at an inland cave. Communities following seasonal routes could have brought stone directly. Exchange could also have moved stone between groups with little movement of people. Similar debris counts could result if recipients maintained the same kinds of tools. To separate these histories we need to know how many distinct stone blocks arrived, which stages of production took place elsewhere and whether the same sources recur across independently dated visits. Genetic affinity alone supplies none of those quantities.

## Reproduce

Run `sh replay_bachoflint.sh` here with Python 3.10 or later, curl and Lean via elan. The [analysis](bachoflint.py) checks source hashes, reads the embedded vector text in S3, verifies both margins of Tables 4 and 5 and compares the early rows. [Report](bachoflint.txt) · [tests](test_bachoflint.py) · [Lean checks](BachoFlint.lean). Lean checks the overlap and majority arithmetic conditional on the counts.
