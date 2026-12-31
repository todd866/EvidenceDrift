# Which part of the cave kept the evidence of a journey to the sea?

[How closely can a burial be linked to the shell inventory?](../diversity/KILIFI.md)

> **Working reanalysis · open for review.** AI-assisted comparison of published excavation tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Panga%20ya%20Saidi%20excavation%20coverage). Trench volumes by layer would help resolve the comparison.

At Panga ya Saidi in Kenya, people carried marine shells inland. The cave was probably within 20 km of the sea throughout the occupation studied. Even here, where the shelf drops steeply and the coast stayed relatively close, **the part of the cave sampled changes which period looks richest in cone shells**.

Imagine someone bringing home a pouch of beach finds. One loss near a sleeping place could leave more shells together than years of visits during which everyone kept what they brought. Another group might return regularly with food already removed from its shells. Both could know the shore intimately. We can check how concentrated the surviving finds are.

## Put the excavation back together

[Faulkner and colleagues (2021)](https://doi.org/10.1371/journal.pone.0256761) place the cone shell peak in Layer 10, roughly 48–33 thousand years ago, with Layer 9 around 33 thousand years ago. They describe the [earlier study](https://doi.org/10.1016/j.jhevol.2019.102737) as covering Trenches 1, 3 and 4. I restricted their **2021 inventory** to those trench numbers and then restored the rest of the main block. This holds the classification fixed. It cannot reproduce the exact earlier excavation depths or the earlier authors’ sample of ornaments.

| Specimens in the inventory | Trenches 1, 3, 4 | Trenches 5–8 | Combined | Combined per m³ |
|---|---:|---:|---:|---:|
| Cone shells, Layer 9 | 13 | 2 | 15 | 7.39 |
| Cone shells, Layer 10 | 1 | 28 | 29 | 12.61 |
| Oysters, Layer 4 | 610 | 126 | 736 | 545.19 |
| Oysters, Layer 5 | 424 | 54 | 478 | 314.47 |

The full cone densities reproduce the published peak. **Trenches 6 and 7 supply 26 of the 29 Layer 10 cones.** Neither has a Layer 9 row in the [context inventory](https://doi.org/10.1371/journal.pone.0256761.s005). That absence leaves open how much of Layer 9 was available there. Empty sediment, unexcavated deposits and missing layers could all leave no shell row.

Only Trenches 1, 4 and 5 have inventory rows for both layers. There the count is 15 to 3 in favour of Layer 9. Its density would also be higher if the sampled volume of Layer 9 in those trenches were less than five times that of Layer 10. Either outcome fits the published whole-layer volumes of 2.03 and 2.30 m³. For example, allocating 1 m³ of each to the common trenches gives densities of 15 and 3. Allocating 1 and 0.1 m³ gives 15 and 30. These hypothetical allocations illustrate the missing denominator. Selecting trenches with finds in both layers can itself introduce bias.

## How much depends on one deposit?

* One Layer 10 context contains 15 cone shells. Omit those specimens alone, holding excavated volume fixed, and Layer 10 falls to 14/2.30 = 6.09 per m³, below Layer 9. It takes 13 removals to reverse the density comparison. There is no independent reason to discard those finds. They could be particularly informative about carrying several shells together.
* Every one of the 35 possible three-trench selections from the seven main trenches gives a count comparison. Layer 10 leads in 21, Layer 9 in 13, with one tie. These overlapping selections vary in size and coverage. Their frequencies are descriptive and give no sampling probabilities.
* The much later oyster comparison, around 8 versus 14.5 thousand years ago, retains its direction across the two excavation groups. Yet among all three-trench selections the split is 18 to 17. Dropping Trench 1 alone leaves 197 versus 447. A large collection can still depend heavily on one deposit.

Fragmentation alone looks inadequate as an explanation of the full pattern. Table 2 gives the same minimum individual counts as specimen counts for the two cone layers. For oysters the minimum counts are 273 and 140, still higher per cubic metre in Layer 4. The estimates apply to whole layers. One individual shell counts separately even when many arrived in one bundle.

## The history I would retain

The cone concentrations span several excavation contexts. Some perforations could have formed on a beach, and membership in the cone family alone cannot establish use as a bead. There are no oysters in either cone layer, while Layers 4 and 5 together have one cone shell among 1,214 oysters. This broad change in what reached the cave looks more persuasive than an exact peak in the frequency of coastal trips. Changing habitats around Kilifi Creek, the loads worth carrying, processing at the shore and where people spent time inside the cave could all contribute.

The [older evidence at Qafzeh](QAFZEH.md) raises a similar question about the movement of portable objects. Panga ya Saidi supplies a younger example of what partial recovery can do. It cannot date the beginnings of those relationships, identify the carriers as residents of either habitat or establish a coastal origin for human complexity. Even if every coastal camp survived, the deposits at the inland end of a route would still require interpretation.

## Reproduce

Source material by Faulkner et al., [PLOS ONE 16, e0256761](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0256761), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate calculations from Tables 1–2 and S1 Table. [Code](panga.py) · [results](panga.txt) · [tests](test_panga.py) · [Lean](Panga.lean).

The script checks file hashes, table sums and agreement by layer for Conidae and Ostreidae. S1 has 70 contexts totalling 2,157 specimens compared with 2,179 in Table 1. I did not treat the inventories as interchangeable for other taxa. S1 includes four Trench 2 rows in Layers 1–2, outside the comparisons here. Blank taxon cells count as zero within listed contexts. Lean checks the volume threshold, removal threshold and count comparisons from stated inputs.

Run here with curl, uv and Lean via elan.

```sh
uv run --with openpyxl==3.1.5 python -B -m unittest test_panga
uv run --with openpyxl==3.1.5 python -B panga.py | diff -u panga.txt -
lean +leanprover/lean4:v4.36.0 Panga.lean
```
