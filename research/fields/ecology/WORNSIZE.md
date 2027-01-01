# Which shells show signs of wear at El Mnasra?

> **Working reanalysis · open for review.** AI-assisted comparison within a published Moroccan shell inventory. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=El%20Mnasra%20shape).

**Shells with recorded wear facets tend to be broad for their height.** Among 201 shells with both dimensions marked complete, the 26 with facets have an average width-to-height ratio of 0.761 against 0.740 for the other 175. Compare each marked shell with every unmarked shell and the marked one is proportionally broader in 66.8% of pairings, counting ties as half. Restrict comparisons to the same excavation square and that falls to 59.1%.

The [earlier size comparison](SHELLSIZE.md) relied on a fossil deposit that may have contained different species from those people found on their own beach. Here both groups come from the same cave. The question changes too. People might have collected large shells on the shore and only later sorted them for threading. Or broad shells on a cord might rub against neighbours more readily, making wear easier to see. Both processes could operate on the same strand.

## Width, height and damage

I used the [2026 inventory](https://doi.org/10.1371/journal.pone.0338785.s007) for *Tritia cf. gibbosula* and its whole-shell facet flag. A blank means no recorded facet. The [excavators](https://doi.org/10.1371/journal.pone.0338785) discuss several possible arrangements for attaching shells. They distinguish localised facets from smoothing that waves can also produce.

* Among the 201 complete pairs of dimensions, marked shells average 0.38 mm wider and 0.08 mm taller. Comparing width directly between shells within 0.25 mm of one another in height gives 68.6% across 577 pairs. At tolerances from 0.1 to 1 mm the four comparisons range from 64.6% to 68.8%.
* Restricting to the 189 complete shells of shape type a gives 67.4% on the width-to-height measure. Excluding recorded dorsal or spiral whorl facets leaves 17 marked shells against 175 unmarked and gives 65.2%. The eleven with a facet on the lip alone give 62.9% against the same unmarked group.
* The 272-shell inventory gives 71.9% if all partial measurements are accepted. But only 26 of 50 marked shells have both complete dimensions, compared with 175 of 222 others. Breakage, visibility of wear and inclusion can be related. Even the complete flags cannot restore an eroded tip.

How much shortening could mimic this pattern? Hold all widths fixed and add height only to the 26 marked shells. Adding 0.41 mm to each leaves the comparison above half. At **0.42 mm** it slips just below. This is a deliberately uniform correction on a hundredth-millimetre grid. The inventory cannot say how much height each shell lost through use or earlier abrasion.

## Could a few groups of shells drive the result?

The table uses complete dimensions. Square comparisons also require recorded positions, leaving 191 shells. Only groups containing both kinds of shell contribute comparisons. A group with many possible pairs gets more weight.

| Compare within | Faceted shells contributing | Pairs | Broader for height | Two-sided shuffle tail |
|---|---:|---:|---:|---:|
| Entire sample | 26 | 4,550 | 66.8% | 0.0052 |
| Perforation type | 26 | 1,281 | 66.8% | 0.0132 |
| Surface condition | 26 | 1,470 | 66.2% | 0.0126 |
| Perforation and surface | 25 | 408 | 66.7% | 0.0231 |
| Square | 26 | 328 | 59.1% | 0.2332 |
| Square, surface and perforation | 13 | 24 | 70.8% | 0.1492 |

Simply restricting the pooled comparison to positioned shells gives 66.4%. Omitting any one square gives 63.0–69.6% pooled. Within the eleven squares with both groups, eight favour broader marked shells, two the reverse and one ties. Flipping the direction of each square's whole excess over half independently gives a two-sided tail of 0.088. This assumes independent symmetric square differences. One strand can cross square boundaries.

The shuffle column instead fixes the number of facets per group and counts every possible reassignment of those labels using doubled midranks. It measures the fraction at least as far from half in either direction. Several shells on one ornament could violate this exchangeability. The exact enumeration addresses repeated use of shells in pairings under the specified shuffle. It cannot turn 4,550 pairings into that many independent observations. These exploratory checks share data and were chosen after inspecting the inventory.

Using the overall pigment flag instead gives 59.0% pooled and 55.3% within squares. The [pigment audit](MNASRA.md) documents differences among the paper's counts and workbook flags. The two marks can coexist and need not form at the same time.

## A history of use

For the period [around 100,000 years ago](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0261282#pone-0261282-t004), I would give more weight to a sequence of collecting, handling, attaching and losing objects than to a single sorting decision. The next useful evidence would be the distribution of wear on initially measured shells attached in different orientations, including how fast each loses height. Until then, deliberate choice, contact geometry and preservation can all contribute. The inventory cannot tell us whether access to ornaments depended on status or whether people learned the practice in the same community.

Run `sh research/fields/ecology/replay_wornsize.sh` from the repository root. The [replay](replay_wornsize.sh) uses the [pinned workbook reader](mnasra.py), [analysis](wornsize.py) and [full output](wornsize.txt). Columns 23 and 31 index wear and pigment from zero. Matching keys 2, 16 and 21 index square, surface and hole type. [Tests](test_wornsize.py) check ties, enumeration, grouped tails and corrections. [Lean](WornSize.lean) checks that restoring height at fixed width cannot create a new proportional win and verifies the crossing given the computed counts.
