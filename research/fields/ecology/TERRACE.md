# Did the people who brought shells inland bury their dead with them?

> **Working reconstruction · open for review.** AI-assisted comparison of excavation catalogues. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Qafzeh%20terrace). A register tying individual finds to excavated surfaces would help most.

At Qafzeh, near Nazareth, someone brought a large shell from a Mediterranean beach roughly 45–50 km away. The shell carries red and yellow traces. The same excavation square and layer yielded two pieces of ochre weighing just over 100 grams together. We can put a piece of the coast in a place where inland people handled pigment. **The evidence for people wearing shells inland is much stronger than the evidence for putting shells in graves.**

Imagine a family that visits the coast, repairs ornaments at the cave and returns to the same terrace for generations. Now imagine inland hosts who receive already decorated shells from visitors. Either history could leave the finds in square C12. A third possibility is that different groups used the same sheltered ground centuries apart. Even if the shore camps have vanished, we can ask which activities persisted together at this end of the journey.

## Follow one shell across two catalogues

I matched the [shell descriptions and Table 1](https://in-africa.org/wp-content/uploads/2012/12/Bar-Yosef-Mayer-et-al-2009-JHE-shells-and-ochre-in-Middle-Pal-Qafzeh.pdf) to [the ochre inventory, Tables 1–3, pp. 495–502](https://in-africa.org/wp-content/uploads/2012/12/Hovers-et-al-2003-CA-color-symbolism-ochre-Qafzeh.pdf) by square and layer. Seven of ten shell entries share both labels with at least one ochre entry. Four of the five shells with [later evidence of suspension](QAFZEH.md) do too. This is a crowded part of the site. Squares C10 and C11 alone account for 38 of 68 located ochre pieces across the sequence. We lack a common map of exposure and recovery by square for a chance comparison.

In XXIV, C12 contains shell 112 and ochre finds C12-113 and C12-114 (31.77 and 69.58 g). The adjacent numbers are a lead for checking the field register. They establish neither physical contact nor simultaneous deposition. The other coloured shell in XXIV, 102, comes from B14, with no matching ochre entry there in that layer. A useful next comparison would be the mineral composition of the shell residues against both local pieces and background sediment. Even a match could reflect transfer after burial.

## What changes over the sequence?

I used the shell paper's grouping of the four lowest layers and the three later rows available in the ochre paper's Table 2. Layer XX has no separate row there. I leave it out, including where the prose mentions it. These are all within the broader lower sequence discussed by the ochre study, which already recognises imperfect overlap.

| Terrace deposits | Excavated m³ | Shell entries | Ochre pieces | Pieces/m³ | Recorded mass, g/m³ | Human remains column |
|---|---:|---:|---:|---:|---:|---:|
| XXIV through XXI | 5.20 | 10 | 34 | 6.54 | 121.5 | 1 |
| XIX, XVIII, XVII | 7.25 | 0 | 37 | 5.10 | 69.7 | 14 |

The human column reproduces the older inventory. It cannot count burial events or estimate population. The [excavators' account](https://pubmed.ncbi.nlm.nih.gov/19285591/) places burial 11 in XXII and most burials in XVII. They report no direct link between the shells and graves. Even the XXII shell's layer gives a much looser association than the antlers placed with the adolescent in [burial 11](https://www.researchgate.net/publication/342721622_The_Paleolithic_Burials_at_Qafzeh_Cave_Israel).

Ochre continues after shells disappear. The earlier deposits have 1.28 times as many pieces per cubic metre. Remove XXI, which supplies half the shells and 21 ochre pieces, and the ratio falls to 0.86. Recorded mass remains higher at 1.21 times the later density even after this omission. Table 3 covers 31 of 34 earlier pieces and only 25 of 37 later ones by the reported counts. Fragmentation, missing weights and different amounts of time per cubic metre all matter.

Field notes imply at least 84 pieces against 71 studied. If exactly 13 more belong to these rows, the earlier density falls below the later one only if at least 12 go to the later group. The records do not supply that allocation. This calculation concerns counts alone.

## How many independent arrivals?

Ten shells could have travelled on one strand. Four separate layers make repeated deposition plausible, though the excavators describe fine subdivisions of similar sediments. As a sensitivity check, suppose independent deposits have equal chances per excavated cubic metre of being found, with the two blocks fixed in advance. The chance all fall in the earlier block is (5.20 / 12.45) raised to the number of deposits. For ten it is 0.016%, for four 3.04%, and for one 41.8%. Halve later recovery and the four-deposit figure becomes 12.05%.

These are illustrations. The grouping was visible when we chose the comparison, shell recovery could come from a smaller footprint than the volume survey, and a single visit could supply several later deposits. No probability here dates a voyage or tests whether contact ceased.

I would reconstruct a shore connection whose visible expression at the terrace changed while pigment use continued and burial became more prominent in the surviving sample. A change of ornament, a shift in visitors or a different use of the cave could all do this. The strongest challenge to a single coastal origin story is that inland families could decide for themselves when to wear, exchange or discard marine objects. The strongest challenge to an isolated inland story is the repeated presence of the objects themselves.

## Audit and reproduction

Table 2 gives six pieces in XXII and 1.08 m³, implying 5.56 per m³ against 4.63 printed. I used the count. Assigning the XXI/XXII entry to XXII gives 71.42 g for six entries, consistent with the Table 3 mean of 11.90 g. The printed total of 66.22 g differs by the weight of sample 55. The assignment is provisional. Moving the boundary piece leaves pooled mass unchanged. Using Table 1 throughout the earlier block gives 637.11 g against 632.02 g in Table 3. The earlier to later mass ratio changes from 1.74 to 1.76 holding the later table fixed. The reason for the differences remains open.

Run here with Python 3 and Lean. [Transcribed quantities and calculations](terrace.py) · [results](terrace.txt) · [tests](test_terrace.py) · [Lean checks of the allocation threshold and four-deposit comparison](Terrace.lean).

```sh
python3 terrace.py | diff -u terrace.txt -
python3 -B -m unittest test_terrace
lean +leanprover/lean4:v4.36.0 Terrace.lean
```
