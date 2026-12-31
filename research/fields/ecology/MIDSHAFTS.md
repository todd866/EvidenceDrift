# Who reached the bones at Blombos?

[Carnivore access in the shell midden at Klasies River](KRMPREY.md)

> **Working note · open for review.** AI-assisted reanalysis of published counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Blombos%20shaft%20marks). The comparisons concern fragments that survived and could be scored.

**People and carnivores sometimes reached the same bones.** In a selected Blombos sample, 38 of 99 tooth-marked shaft fragments also bore percussion marks. Yet the overlap is smaller than expected if tooth marks landed at random within each prey size and occupation phase. A second study finds very different amounts of tooth marking at two southern African coastal shelters.

I would reconstruct different patterns of access even along one coast. At a frequently revisited shelter, carnivores might take discarded limbs between visits. Elsewhere humans might destroy most useful bone before leaving, or carnivores could bring in different prey. The marks alone cannot tell us whether people met large predators face to face, how dangerous an inland journey was, or who controlled a beach.

## Same fragment, uncertain order

The [original study](https://doi.org/10.1016/j.jhevol.2011.01.013) interprets the wider assemblage as mainly accumulated by humans with scavenging by carnivores. I used [Table 8 and the discussion on p. 763](https://www.academia.edu/8238898/Thompson_J_and_Henshilwood_C_S_2011_Taphonomic_analysis_of_the_Middle_Stone_Age_larger_mammal_faunal_assemblage_from_Blombos_Cave_southern_Cape_South_Africa_Journal_of_Human_Evolution_60_746_767) for a narrower question. The table concerns visible, well-preserved midshafts at least 2 cm long with breakage exclusions. I used body sizes 1–4, excluding unidentified size and size 5. The four phases are M1, Upper M2, Lower M2 and M3. These totals span multiple periods.

| Body size | Eligible | Percussion | Tooth | Both | Expected both under random placement |
|---|---:|---:|---:|---:|---:|
| 1 | 182 | 97 | 43 | 17 | 22.95 |
| 2 | 82 | 44 | 18 | 6 | 9.65 |
| 3 | 141 | 82 | 24 | 8 | 13.56 |
| 4 | 60 | 45 | 14 | 7 | 10.28 |
| All four | 465 | 268 | 99 | 38 | 56.43 |

I transcribed the table from indexed text. For each of 16 cells I recovered the only integer denominator consistent with all three printed count and proportion pairs, allowing half a last digit in either direction. The four published double-mark percentages then recover 17, 6, 8 and 7 fragments. Their sum checks against the reported 38 and the ratio 38/465 rounds to 8.2%. A fresh check against the typeset table would be useful.

Reading the same counts two ways helps. Among percussion-marked pieces, 38/268 bear tooth marks, against 61/197 of the others. Among tooth-marked pieces, 38/99 bear percussion marks, against 230/366 of the others. These are the same association. Neither comparison supplies a time arrow. All 38 could have received percussion first, or none could, without changing these counts. Superimposed marks with identifiable order or experiments on known sequences can add information.

## Why the shortfall matters

Within each phase and size, keep the numbers of marks fixed and assign tooth labels uniformly to fragments independently of percussion. The expected shared count is the product of the two margins divided by the number of fragments. Combining the 16 hypergeometric distributions gives a lower tail near 0.000010 for 38 or fewer. Dropping any one size gives a tail below 0.0003. This exploratory calculation tests random placement. One carcass can contribute many pieces and the labels may depend on which surfaces were available. The tail has no direct interpretation as the probability of scavenging or hunting.

Two sensitivity checks show what else could produce the shortfall.

* Give each assignment a relative weight of q raised to the number of shared fragments. A factor near 0.54 per overlap raises the lower tail to 0.05. Different access to marrow, competition for the same surfaces or damage to earlier marks could make overlap less likely.
* Pool phases within each size. Suppose the marks were initially independent and only double-marked fragments suffered extra loss. The double-marked count needed for independence equals the product of the two single-mark counts divided by the count with neither mark. The observed double counts would then require relative retention of about 48%, 34%, 29% and 21% respectively. These are hypothetical ratios against the other cells, with no measured loss rate. This second exercise changes the margins.

## Could different exposure to fire explain a coastal contrast?

A [separate study, printed p. 115, Table 7](https://hdl.handle.net/10539/21640) reports the following ungulate counts for later Middle Stone Age assemblages. The study covers different periods at the two sites. Its sampling rules differ from the midshaft analysis, so keep the two comparisons separate.

| Site | Specimens | Burnt | Tooth-marked |
|---|---:|---:|---:|
| Blombos Cave | 332 | 161 | 35 |
| Klipdrift Shelter | 524 | 445 | 3 |

The table does not say which tooth-marked specimens were burnt. Give each site's burnt and unburnt groups equal weight. The lowest possible Blombos rate is 10.23%, putting all 35 marks among the 171 unburnt specimens. The highest possible Klipdrift rate is 1.90%, putting all three among the 79 unburnt specimens. **At least 8.33 percentage points separate the rates** at that weighting. More generally the ordering holds for every allocation when the common burnt weight is strictly between 69/464 and 15575/16088, including both observed site weights.

This addresses the mix of surviving burnt and unburnt material. Fire may also destroy bone completely or change mark visibility within either group. Those effects, prey mix, recovery, different occupation dates and the identity of the animals remain open. The [shell decline at Blombos](BLOMBOS.md) gives another reason to separate cave use from population size along the shore.

## Replay

[Calculation](midshafts.py) · [Output](midshafts.txt) · [Independent distribution check](test_midshafts.py) · [Lean checks](Midshafts.lean). The second implementation uses the same transcription. Lean checks the order ambiguity, size-specific inequalities and the equal-weight comparison given the inputs.

```sh
python3 midshafts.py | diff -u midshafts.txt -
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_midshafts
lean +leanprover/lean4:v4.36.0 Midshafts.lean
```
