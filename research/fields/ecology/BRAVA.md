# Did Neanderthals rely more on seafood as the shore moved?

> **Working note · open for review.** AI-assisted reanalysis of an archived manuscript and supplement. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Figueira%20Brava%20shell%20densities). Checks refer to the linked archive version. The unresolved table differences merit independent review.

**At Figueira Brava in Portugal, the later samples contain 5.67 times as much shell per unit of sediment as the preceding samples. Stone debris increased even more.** Relative to stone mass in the same samples, shell fell by 12%. Using counts of stone artefacts from separate excavations gives a 13% rise instead. Neither comparison can tell us the share of calories from the sea.

The [original study](https://doi.org/10.1126/science.aaz7943) attributes the cave occupations to Neanderthals about 106,000 to 86,000 years ago. Its estimates put the shore progressively farther away, yet the highest and lowest shell concentrations occur in adjacent phases. Repeated exploitation of marine foods belongs in histories of more than one human lineage. The evidence leaves open whether harvesting skills developed locally, persisted from an earlier shared history or spread between groups.

## Two records of the same rebound

I pooled the masses retained above 1 mm in [Table S21 of the archived supplement](https://diposit.ub.edu/server/api/core/bitstreams/ae04af50-00bd-43a3-8348-95fcfeacf247/content#page=159). Multiplying the shell fraction by the study's assumed bulk density of 1,450 kg/m³ gives a concentration. The separate mollusk counts come from excavation and sieving. These measures differ in what they include and where they were collected.

| Phase, earlier to later | Modelled shore distance | Bulk samples | Shell kg/m³ | Mollusk specimens/m³ | Minimum individuals/m³ | Shell g per g stone in bulk |
|---|---:|---:|---:|---:|---:|---:|
| FB2 | 750 m | 1 | 370.66 | 2,504 | 442 | 6.14 |
| FB3 | 1,500 m | 2 | 22.63 | 115 | 46 | 14.29 |
| FB4 | 2,000 m | 4 | 128.19 | 2,019 | 366 | 12.54 |

The distance ranges in Table S18 overlap. They extend from 250 to 2,000 m for FB2, 500 to over 2,000 m for FB3 and 750 to over 2,000 m for FB4. The estimated 500 m increase from FB3 to FB4 could disappear or reverse. Shell concentration also depends on where people ate, where they discarded shell, how frequently they returned and how much other sediment entered the cave. The measurements have no time denominator.

The seven bulk samples represent loose material accessible to sampling. Cementation prevented sampling of IL2 and much of the entrance trench. FB2 is represented by MC5 alone. FB3 combines IL3 and IB2 because Table S12 assigns the archaeological content of IB2 to intrusion from IL3. Using IL3 alone raises FB3 to 33.26 kg/m³. Every individual FB4 sample still exceeds it. Even assigning 1,442 kg/m³ to the least shell-rich FB4 sample and 1,682 to the richest FB3 sample leaves a 1.89-fold difference. Those are sand densities discussed in the methods, used here as a sensitivity check. They are not measurements of each deposit.

The shell category includes invertebrate fragments such as crab. Holding sampled sediment mass fixed, removing 82% of the pooled FB4 shell alone would bring its concentration down to FB3. This calculation measures how much would have to change. It gives no estimate of the actual crab fraction.

## What changes when we account for other activity?

The same bulk samples contain 3.43 g of shell and 0.24 g of stone debris in FB3, versus 35.75 g and 2.85 g in FB4. The stone totals are small. Omitting one FB4 sample at a time gives shell-to-stone ratios from 10.53 to 14.71. The two FB3 samples separately give 7.58 and 21.00. The sign of this comparison is fragile.

A second calculation uses the stone counts in Tables S22 and S38. Square U8 plus the entrance trench give 434 artefacts in 0.84 m³ for FB3. U8 gives 1,087 in 0.42 m³ for FB4, including reassigned material from IT0. Stone count density rises by a factor of 5.01. Dividing the 5.67-fold shell increase by that factor gives 1.13. The sampled locations differ and a change in stone working or fragmentation could shift the count per visit. These two normalizations are exploratory checks. Neither establishes that the population grew or that seafood consumption per person changed.

## Which numbers reproduce?

* **Excavation volume.** [Table S42](https://diposit.ub.edu/server/api/core/bitstreams/ae04af50-00bd-43a3-8348-95fcfeacf247/content#page=173) displays 3.000 m³ for FB3. Tables S23 and S24 give 151 mollusk specimens and a summed minimum of 60 individuals. Dividing by 3.000 yields 50 and 20 per m³. The displayed densities of 115 and 46 follow from Table S13's 0.940 plus 0.370 m³. At whole-litre precision only 1,308–1,318 litres reproduce both rounded densities. FB4 gives 2,018.92 specimens per m³ against a printed 2,018, a difference under one.
* **Mesh sizes.** FB3 is listed at 22.63 kg/m³ above 1 mm and 43.57 above 2 mm. Coarser shell is a subset of the larger collection. Those values cannot share one denominator and the same samples. Using all 219.79 g in S21 gives 18.93 above 2 mm. The FB4 sample total is 404.37 g, while the four printed concentrations imply about 393.3 g. All four FB2 values reproduce to two decimals. I retain the ambiguity about other weighting or sample choices.
* **Fish.** The 562 remains in S28 give 458 per m³ with the 1.227 m³ processed for fish, matching S42. Using the full 1.374 m³ gives 409. The manuscript says sorting for the two earlier phases was incomplete. A blank fish entry supplies no evidence of an absence of fishing.

## What this changes for the coastal hypothesis

At [Ysterfontein](YSTER.md) the dating evidence constrains how quickly a predominantly human deposit built up. Here concentration and the abundance of other debris tell us how a particular cave was used. Dividing one site's shell weight per volume by another site's sedimentation rate cannot rank their economies. Reconstructing coastal complexity now requires explaining how groups organized access, transport and knowledge across generations, alongside the evidence that different hominins could harvest the shore. Neither cave by itself demonstrates seafaring or permanent settlement.

## Reproduction

[Code](brava.py) · [Output](brava.txt) · [Tests](test_brava.py) · [Lean](Brava.lean). The code checks the archive SHA-256, reads table cells from the PDF and uses exact fractions before rounding. Lean checks the ratio reversal, incompatible nested densities and the volume constraint conditional on the inputs. The tests also check simultaneous rounding of both counts.

```sh
uv run --python 3.13 --with pymupdf==1.28.2 python brava.py > /tmp/brava.out
diff -u brava.txt /tmp/brava.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_brava
lean +leanprover/lean4:v4.36.0 Brava.lean
```
