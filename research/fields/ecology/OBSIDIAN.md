# Did voyages become more frequent when imported stone became common?

> **Working note · open for review.** AI-assisted measurements of a published chart and a selection model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wallacea%20obsidian). No new chemical assignments.

[Did the chiefs bring more ships to Tonga?](LAPAHA.md)

Obsidian with the same chemical signature occurs on Alor, Timor, Atauro and Kisar. If it came from one island source and people transported it, **at least three islands received material across water**. The [regional synthesis](https://doi.org/10.1080/00438243.2023.2172072) and [Kisar analysis](https://www.sciencedirect.com/science/article/pii/S235222671930025X) make movement credible even without locating the outcrop. The identity of the exporting island matters. Alor itself could be a source or a recipient.

A single voyage with several stops could distribute material. Several households could pass it along a chain. A stock of stone can supply flakes to later occupations. A large number of flakes could even come from a single core. I would include maritime connections in a reconstruction of this region by the end of the Pleistocene, while leaving their frequency and political organisation open.

The Alor comparison below concerns later deposits, thousands of years after the first settlement of Sahul. It illustrates how evidence for recurring contact could survive when [genetic continuity is uncertain](../diversity/WALLACEA.md). It cannot demonstrate a network of this kind 100,000 years ago.

## What changes in the shelter?

I measured the blue and green bars in the [published distribution chart](https://ars.els-cdn.com/content/image/1-s2.0-S0305440316301613-gr7_lrg.jpg) for Tron Bon Lei, Alor. Group 1 is the cross-island match. Group 2 provides a comparison without assuming its origin. Layers run from older to younger below. The age brackets in the [accepted manuscript, page 8](https://researchonline.jcu.edu.au/46284/6/JCU_46284_Reepmeyer_et_al_2016_Author%20Accepted.pdf#page=9) put these comparisons in the Holocene. The manuscript gives different percentages for some layers, including 43% for Group 1 in layer 7. All calculations here use the plotted version consistently. The underlying counts and reason for the difference remain unresolved.

| Layer | Group 1 among analysed pieces | Group 2 | Width of total obsidian bar, pixels |
|---|---:|---:|---:|
| 10 | 20.6% | 40.5% | 235 |
| 8 | 8.8% | 56.6% | 155 |
| 7 | 29.5% | 51.7% | 169 |

The Group 1 to Group 2 ratio rises **3.68 times** from layer 8 to 7. If the underlying source ratio stayed fixed, the relative chance of inclusion for Group 1 versus Group 2 would have to rise by that factor. Even shifting each measured width by up to two pixels leaves a factor of 3.56–3.80. This tests measurement precision alone.

Which peak contains more Group 1 stone? If analysed pieces represent all obsidian in each layer, multiply the share by the grey bar width. Layer 7 then exceeds layer 10 by a factor of only 1.033. With the same two-pixel allowance the range is 0.997–1.070. A [smaller rendering](https://ars.els-cdn.com/content/image/1-s2.0-S0305440316301613-gr7.jpg) gives 1.001. Both renderings come from the same figure. Layer durations, excavated volumes, stone mass and visits are absent from this calculation.

## Can one source mixture generate all the plotted changes?

The [study](https://doi.org/10.1016/j.jas.2016.10.007) used portable X-ray fluorescence. The [methods, page 5](https://researchonline.jcu.edu.au/46284/6/JCU_46284_Reepmeyer_et_al_2016_Author%20Accepted.pdf#page=6) report 59 and 1,005 pieces analysed from two pits and 2,998 excluded by size. That implies about 26% analysed across both pits. The beam covered about 6 mm. Core size, breakage and how intensively people worked a piece could all affect whether a fragment qualified.

Suppose **every layer** contributed the same fraction of its pieces to analysis. Allow the chance of selection to vary by source and layer. Use three bins, Group 1, Group 2 and everything else. The remainder includes any unallocated share. Treat plotted proportions as exact expectations for this exercise.

| Layers | Highest common fraction that permits an unchanged mixture | Selection probabilities in one solution at 26% |
|---|---:|---:|
| 7, 8, 10 | 79.9% | 9.7–32.5% |
| 2 through 12 | 48.9% | 4.3–53.2% |

For the eleven layers a working mixture is 24.44% Group 1, 32.60% Group 2 and 42.96% remainder. The simulation changes only which pieces get measured. This constructs a possible explanation. The overall 26% tells us neither the layer rates nor whether differences this large occurred. If selection instead favoured the two sources in a constant ratio across layers, their observed change in relative abundance would survive.

To derive the ceiling, take the largest plotted share of each bin across layers. At sampling fraction c the underlying share of that bin must be at least c times its maximum. The three requirements must sum to at most one. Conversely, use shares proportional to those maxima and retain enough of each bin in each layer to reproduce the chart. The ceiling is the reciprocal of the sum of maxima. For eleven layers it is 1114 / (557 + 743 + 979). Layer 13 is outside the comparison because the first two bars are absent.

The most useful additional evidence would be source assignments for the small fragments, refits showing whether flakes come from the same core across layers, and independent dates on distinct episodes. These address different steps between the movement of stone and the frequency of sea travel.

## Replay

[Code](obsidian.py) checks both image hashes, measures median contiguous widths across the middle half of each bar and uses the full-width layer 13 red bar as 100%. [Output](obsidian.txt) includes both resolutions and the constructed mixtures. [Linear programming](test_obsidian.py) checks the two optima. [Lean](Obsidian.lean) checks the allocation condition in integer units. No test independently verifies the chart's content.

```sh
uv run --python 3.13 --with numpy==2.6.0 --with pillow==13.0.0 python obsidian.py > /tmp/obsidian.out
diff -u obsidian.txt /tmp/obsidian.out
uv run --python 3.13 --with numpy==2.6.0 --with pillow==13.0.0 --with scipy==1.18.1 python -m unittest test_obsidian
lean +leanprover/lean4:v4.36.0 Obsidian.lean
```
