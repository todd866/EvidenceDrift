# Could coastal generalists leave a specialised shell midden?

> **Working analysis · open for review.** AI-assisted arithmetic on published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20harvest%20history)

[Matching counts and weights together](CAPETRANSPORT.md) shows how much the representation of mussels relative to whelks would have to change under an unchanged harvest.

[A comparison with observed gathering](SHELLCARRY.md) shows how a residential sample can miss a genus yet suggest a more evenly divided harvest.

At Klasies River in South Africa, roughly 93,000–110,000 years ago, two dense deposits contain almost the same mass of turban snail and brown mussel shell per litre of sediment. In one, those two species account for **89% of the minimum individual count**. In the other they account for **53%**. Most of the extra shell mass per litre in the second comes from the rest of the catch.

Imagine families sharing knowledge of many stretches of shore. When conditions favour one reef, several households might work it together, repeatedly bringing back the same two foods. At other times they might split up and return with a wider variety. The people with the broadest knowledge could leave the most concentrated deposit precisely because they knew when and where to converge.

A change in the reef itself, who had access, what was opened at the shore, or what survived in the cave could all change that pattern together. Separate groups with enduring specialities could also leave a varied pooled record. The evidence for a change in what accumulated is stronger than the evidence for assigning a skill or a political arrangement to anyone.

## What changes with the scale of observation?

I chose *Turbo sarmaticus* and *Perna perna* after seeing that they lead the pooled counts. [Brenner and colleagues](https://doi.org/10.1080/15564894.2020.1774444), [Tables 2, 3 and 5 in the accessible text](https://www.researchgate.net/publication/342770376_Coastal_adaptation_at_Klasies_River_main_site_during_MIS_5c-d_93000-110000_years_ago_from_a_southern_Cape_perspective), give the C1 shell masses, minimum numbers of individuals (MNI) and excavation volumes. Here are the layer entries from lower to upper.

| Sample | Pair MNI / total | Pair mass share | Pair g/L | All others g/L |
|---|---:|---:|---:|---:|
| SBLS | 24/50 | 44.8% | 19.3 | 23.7 |
| BOS Three | 45/68 | 71.9% | 9.5 | 3.7 |
| BOS One and Two | 86/161 | 66.2% | 69.7 | 35.6 |
| Shell Midden One | 176/198 | 75.0% | 67.7 | 22.6 |

The [excavation history](ESTUARY.md) matters. The BOS cuts follow excavation seasons. Combining them gives 131/229 and **25.1 g/L** for the pair. The near match in pair density disappears. The exceptional count share in Shell Midden One survives combining any of the other rows in any proportions. Summed MNI describes published units and could change if fragments were physically refitted across boundaries.

## How much turns on a conflicting total?

Table 3 in the linked text gives 133 Turbo overall and 457 individuals across taxa. The four rows sum to 153 and 477. The Turbo masses add to 1,531.9 g against 1,388 g overall. Table 2 layer masses sum to 3,715.05 g against 3,571.2 g in the Table 3 total. These differences could reflect transcription or different aggregation rules. I have no basis to assign them to a particular layer.

* Remove 20 Turbo in every feasible allocation among the four samples, reducing each affected denominator too. In all 1,211 cases the midden leads the next highest pair share by at least **21.46 percentage points**. Which dense cut has more pair individuals per litre can reverse.
* Allow up to 144 g of Turbo loss instead. Removing it all from the midden lowers its share most, while removing any from another sample can only lower that comparison share. The minimum lead by mass is just **1.09 points**. Removing 144 g from BOS One and Two instead reverses the pair density ranking. These are separate sensitivity checks. Neither repairs the source.
* If the underlying catch proportions were identical and recovered counts simply scaled with representation, the pair's relative representation compared with all other species would need to be at least **3.62 times** as high in the midden as in the closest other sample under the count check. By mass the corresponding minimum is only **1.056 times**. Fragmentation, transport and identification can interact, and MNI need not scale linearly. These ratios describe exact matching without sampling variation. They give no probability of a shared diet.

The most useful missing link is spatial. Do [processing traces](LIDS.md) and the other species occur around the same short-lived fires, or do different small deposits add up to this mix? A litre of sediment has no fixed duration. We cannot count gathering parties, measure calories or infer diving from it. A landing lost to the sea might have held much of the sorting work.

## Reproduce

Run `sh replay_capeharvest.sh` here with Python 3.10+ and Lean 4.36.0 via elan. The [calculation](capeharvest.py) uses Table 2 total grams, Table 3 species values and Table 5 litres. The [output](capeharvest.txt) includes both pooled readings by metric. [Tests](test_capeharvest.py) check totals, extrema and reversals. [Lean](CapeHarvest.lean) checks a count odds ratio above 3.6 for arbitrary whole copies of the three reference samples and the worst mass comparison against BOS Three. It assumes the inputs and verifies no historical claim.
