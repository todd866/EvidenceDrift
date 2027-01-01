# Which shells travelled inland?

> **Working reconstruction · open for review.** AI-assisted comparison of published shell inventories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Shell%20selection%20and%20transport). The most useful additions would be local fossil beach assemblages near the likely collection grounds for Taforalt and clarification of the Dar es Soltane classifications.

[A South African comparison](INLANDLIMPETS.md) asks how many sloping surfaces can hold the marine finds at an inland shelter.

Imagine two families collecting shells on the same beach. One takes a basket back to a nearby shelter. The other walks inland wearing a few shells already attached to something. Even if both families know the same ways of dressing, their camps could leave very different inventories. A third family might receive just one finished piece as a gift.

**I would put considerable weight on what happened between collecting a shell and losing it.** At inland Taforalt the shells include a much larger proportion with central holes than at coastal El Mnasra. Selecting only the visibly worn pieces at El Mnasra barely changes that contrast. There is room for a shared practice with local variation in what people kept, modified or carried. The present comparison gives little basis for deciding whether visitors, marriage partners or specialist makers carried it.

These are two Moroccan settings with different coastlines and histories. The [Taforalt finds](https://pmc.ncbi.nlm.nih.gov/articles/PMC1891266/) include marine shells carried at least about 40 km inland from the Mediterranean around 82,000 years ago. The [Atlantic cave at El Mnasra](MNASRA.md) covers a long interval including the period around 100,000 years ago. I am comparing possibilities for how objects travelled. There is no demonstrated route linking these caves or evidence here that the deposits represent the same generation.

## What differs between the caves?

I took the three classes shared by both archaeological inventories in [Table 4 of the 2026 study](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0338785#pone.0338785.t004), excluding broken fragments. These are dorsal classifications for *Tritia cf. gibbosula*. The published scheme distinguishes central holes (d) from large ones (g) even though a large hole can occupy the centre. [The crosswalk](https://doi.org/10.1371/journal.pone.0338785.s009) combines earlier categories. I use the harmonised counts, without independently rescoring the [earlier finds](https://pmc.ncbi.nlm.nih.gov/articles/PMC2752514/).

| Collection | Unperforated (a) | Central (d) | Large (g) |
|---|---:|---:|---:|
| El Mnasra, unit 8 | 61 | 49 | 107 |
| Taforalt | 3 | 18 | 6 |
| Dar es Soltane, fossil comparison near El Mnasra | 12 | 1 | 2 or 3 |
| Djerba, Tunisian comparison | 160 | 10 | 13 |

Central holes account for 75% of d and g at Taforalt and 31% at El Mnasra. The central-to-large ratio is **6.55 times as high inland**. Large relative to unperforated changes only 1.14-fold. This distinction matters for the idea that anyone travelling far would take only shells ready to thread. Preferring any hole equally leaves the central-to-large ratio unchanged.

At El Mnasra, [the specimen inventory](https://doi.org/10.1371/journal.pone.0338785.s007) records lip facets on 10/49 central and 24/107 large specimens. Both forms could have rubbed against a support in similar ways. Among shells with any wear facet, the central share is 30%. Among those with pigment it is 43%. Requiring both yields 7/13, or 54%. Restriction to subunit 8b gives 38% without screening for marks. No screen here reproduces the inland point estimate. Sampling variation, recognition of wear, multiple shells from one item and differences in excavation could easily matter. Similar lip wear cannot identify a knot, garment or group.

## How far does the natural supply take us?

Dar es Soltane lies about 8.5 km from El Mnasra. Its [S2 specimen table](https://doi.org/10.1371/journal.pone.0338785.s008) has three g entries where Table 4 has two. I used both. The worksheet's unit labels also run from C3 upward, although the study describes one C3 comparison. I treated the 44 specimens as one collection as described in the paper. Djerba is far from Taforalt. It serves here as a deliberately imperfect Mediterranean comparison. Neither sample observes what a collector could pick up on the day. Species identification, erosion and age all affect the mix.

Divide each archaeological central-to-large ratio by the corresponding natural one. The inland excess falls from 6.55 to **4.26** with Table 4 or **2.84** with S2. Even assigning all five Taforalt fragments to large holes leaves an excess of at least 1.54 across these two choices. That arithmetic holds the reference counts fixed. With just one central specimen at Dar es Soltane the uncertainty is substantial.

I asked how unusual the counts would be if both communities drew from different supplies and each shell class underwent the same relative change from natural to archaeological context in both places. That change could include anything from selection to survival. The following exact comparisons use all three classes.

| Assumptions | Probability of tables at most as likely as observed |
|---|---:|
| Same starting proportions, same sorting | 0.000027 |
| Separate supplies sampled as in Table 4, same sorting | 0.116 |
| Separate supplies sampled as in S2 and Table 4, same sorting | 0.072 |

The first calculation compares the two caves directly. The others allow for sampling variation in both natural collections. They have very few distinct allocations left, 28 and 36 respectively. For the S2 comparison, redistributing up to five broken inland fragments among the three classes gives tails from 0.035 to 0.430. These figures are exploratory. Classes were chosen from the observed overlap. All calculations assume independent shells within each draw. Shared strands, selective recovery and poor source matches undermine that assumption. The numbers are not probabilities of different cultural histories.

## Could one way of choosing shells leave both patterns?

Suppose the inland assemblage retained its initial holes. Its central-to-large ratio is 3 against 10/13 at Djerba, implying a 3.9-fold preference for central holes if nothing else changed. Apply that multiplier at Dar es Soltane. Among 156 coastal d and g shells we would expect about 103 or 88 central holes, depending on the reference. We see 49.

If widening alone made up the difference, **about 54 or 39 central holes would have to become large**. Only 29 large-hole specimens lack the study's preserved overall shape code a. Even granting all 29 as conversions leaves roughly 25 or 10 conversions on otherwise well-shaped shells. Localised wear or deliberate enlargement could preserve the outline. The calculation constrains an explanation based solely on extensive damage. It assumes fixed source frequencies, no loss, no reverse change and exact agreement with observed proportions in expectation. It does not estimate an actual rate of enlargement.

I would look next for the same wear geometry on different hole forms, in dated intermediate camps with local beach comparisons. If a recognisable technique persisted while shell forms changed with the available supply, that would strengthen a history of shared learning. If selection tightened with distance from the same beach, the costs of carrying objects or the circulation of finished pieces would deserve more weight. A political interpretation needs a further step. Who had access to the gatherings where people learned the technique, received gifts or acquired the right to wear them? [A shared style can travel through many relationships](BEADS.md).

## Reproduce

Run `sh replay_carried.sh` here with curl, uv and elan. The [runner](replay_carried.sh) downloads and checks the article XML and both workbooks through [the analysis](carried.py) and [the El Mnasra reader](mnasra.py). [Results](carried.txt) include all 56 fragment allocations as ranges, allowing fragments to remain unassigned.

For the supply comparison, fix all two-way margins of region × archaeological/natural × shell class. For each class choose its archaeological counts from the total in each region. Multiply those two binomial coefficients across classes. The common sorting multipliers cancel because each class's total archaeological count is fixed. Normalise over feasible tables and include ties in the probability ordering. [Tests](test_carried.py) verify the enumeration against inverse factorial weights on small tables and check region reversal. [Lean](Carried.lean) checks the common-power identity and a conditional lower bound above 1.5 for the adjusted ratio. It assumes the inputs and does not establish a shared tradition.
