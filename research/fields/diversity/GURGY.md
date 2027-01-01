# How much of a family survives in one patch of a cemetery?

> **Working reanalysis · open for review.** AI-assisted calculations from published archaeological tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Gurgy%20patches). All resampling takes place within the published genetic sample.

Suppose erosion spared just one patch of a burial ground. Finding several close relatives there might suggest that whole families survived together in the record. At Gurgy in Neolithic France, a small patch would often give a different picture. **Relatives cluster strongly, yet most appearances of likely sibling links in our eight-person patches come from incomplete groups.**

For histories of lost shores, the distinction matters. In a [model of families moving between two settlements](HOUSEHOLDS.md), recovering entire sibling groups made it easy to tell opposite directions of movement apart. Recovering a few relatives per family made it much harder. Gurgy gives us a real burial layout on which to examine that assumption. It gives no estimate of movement along Pleistocene coasts.

## What counts as a family here?

[Rivollat and colleagues](https://doi.org/10.1038/s41586-023-06350-8) report 128 individuals, 110 sampled and 94 with genome-wide data. Their analysis already found a relationship between genetic and spatial distances. I asked how many relatives remain together when coverage shrinks.

The [supplementary tables](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432279/#associated-data) give 4,371 pair classifications from READ (Table 8) and a distance matrix (Table 20) for the same 94 people. Of 86 first-degree calls, 40 link two people in the same known generation of the same main pedigree A or B (Table 1). I use these 40 as **likely sibling links**. The rule excludes parent–child links when generations are assigned correctly. It also excludes relatives outside the two main pedigree labels. This shortcut depends on the published reconstruction and does not independently confirm it.

Those 40 links form 15 separate groups. Every pair within each group is linked. There are nine pairs, three groups of three, two groups of four and one group of five. The paper describes families with up to six offspring **including inferred adults**. My largest group of five counts only sampled people passing the rule. Even complete recovery below means complete relative to those 94.

## One patch at a time

Centre a patch on each of the 94 people in turn. Take the nearest people up to the stated total, including the centre. Split a centre's weight equally across all selections tied at the boundary. One centre has such a tie at eight. The patches overlap and have different radii. They approximate local loss, with more weight on densely represented areas than a uniformly placed excavation would give.

| People in patch | Mean likely sibling links, random sample | Same pedigree and generation counts as patch | Actual local mean | Patches with a link | Patches with a whole observed group |
|---:|---:|---:|---:|---:|---:|
| 4 | 0.055 | 0.140 | 0.383 | 29/94 | 7/94 |
| 8 | 0.256 | 0.564 | 1.245 | 54/94 | 24/94 |
| 12 | 0.604 | 1.152 | 2.468 | 77/94 | 44/94 |
| 16 | 1.098 | 1.958 | 3.723 | 93/94 | 66/94 |

The middle comparison draws uniformly without replacement within each exact pedigree-label and generation combination, preserving each patch's counts including missing labels. At eight people the observed average is 2.2 times that matched expectation. But the probability of finding any such link only rises from 47.2% under matching to 57.4% locally. Several links can come from the same few groups. Shared burial practices, dates within a generation and differential preservation could all contribute.

**In 30 of the 54 eight-person patches with a link, no observed group was complete.** Across all centres there were 117 weighted link appearances, counting a pair again each time a patch contained it. Complete groups contributed 19 pairs, three trios, no quartets and two appearances of the same five-person group. That accounts for 19 + 9 + 20 = 48 links. The other 69 (59%) came from partial groups. Only 25 of the 40 distinct links appeared anywhere in these patches.

The five-person group can fit in a patch of eight. Neither four-person group fits even at sixteen. A single recovery probability for every family would miss this geographical difference. The result also cautions against treating eight neighbours as eight independent witnesses to the community's history.

## What this changes

I would keep both selective family recovery and dispersed sampling in reconstructions of a lost settlement. The strong clustering here makes independent sampling a poor description of these local patches. The many incomplete groups also make whole-family recovery an optimistic assumption. We cannot tell from this exercise who left before burial, who was buried elsewhere or whose DNA failed. Those earlier losses could change the apparent balance of family sizes again.

## Reproduce

Run `sh replay_gurgy.sh` here with curl, uv and Lean via elan. The [script](replay_gurgy.sh) downloads the [published supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10432279.1/41586_2023_6350_MOESM4_ESM.zip) to a temporary directory. [Python](gurgy.py) verifies the archive hash, table alignment and group structure. [Tests](test_gurgy.py) cover ties, inconsistent groups and matched expectations. [Full output](gurgy.txt) includes the broader first-degree comparison. [Lean](Gurgy.lean) verifies the incomplete-link majority given the doubled counts, which avoid fractions at ties. It cannot verify relationships or burial patterns.

Source credit to Rivollat et al., *Nature* 620, 600–606 (2023), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate calculations. No individual records or grave locations reproduced.
