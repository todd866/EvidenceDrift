# Which part of the brow carries the most strain during a bite?

> **Working figure reanalysis · open for review.** AI-assisted comparison of three loading schemes in one human skull model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20loading%20schemes).

**The largest brow reading moved from between the eyes to above the eye opposite the bite when the researchers changed how they modelled the jaw.** Yet that peak stayed near one quarter of the smaller reading from the two bony bars beside the eyes. The three simulations support a regional comparison more readily than a claim about a particular part of the ridge.

I recovered 42 plotted values from [Ledogar et al., Figure S10](https://doi.org/10.7717/peerj.2242/supp-15). The team sampled the same 14 elements in the GRGL skull during an upper premolar bite. Each reading is von Mises strain. The [earlier comparison](BROWBITE.md) varied the skull and bite position under the original modelling method.

| How muscle force reaches the skull | Highest brow site | Highest brow divided by lower postorbital bar | Range allowing ±1 microstrain per plotted reading |
|---|---|---:|---:|
| Distributed muscle loads | Between eyes | 0.236 | 0.232–0.239 |
| Straight beams | Opposite bite | 0.235 | 0.231–0.239 |
| Beams with posterior temporalis | Opposite bite | 0.246 | 0.242–0.250 |

The [supplementary methods](https://doi.org/10.7717/peerj.2242/supp-1) describe several changes together. The beam models include a solid mandible, hinged jaw joints and different tooth restraints. No single change can take credit for moving the peak. Even the narrowest lead over the next brow site was 3.9 microstrain. The lead survives the stated plotting allowance, which says nothing about uncertainty in anatomy or muscle recruitment.

## How can adding a muscle reduce the reading?

Adding the posterior temporalis increases the sum of assigned muscle force magnitudes on each side from about 559 to 689 N, or 23.3%, using [the beam force table](https://doi.org/10.7717/peerj.2242/supp-5). The extra pull has its own direction and moment arm. The paper describes some beams passing below the hinge axis. At four of fourteen sites strain falls even with this extra load. I reproduce the authors' count, and their count of six sites below the original model.

| Brow site | Change with extra muscle | Change in strain per unit of assigned force |
|---|---:|---:|
| Between eyes | +18.1% | −4.2% |
| Above biting side | +13.9% | −7.6% |
| Above opposite side | +12.3% | −8.9% |

In fact **all 14 sites show lower strain per unit of assigned muscle force**. Even the largest upper ratio of added to baseline beam strain under the plotting allowance is 1.219, below the force ratio of 1.233. The denominator sums magnitudes across muscles. It cannot tell us the force at the tooth, energy spent or strain for equal food processing. Recruiting another muscle changes the distribution of force as well as its total.

## How much variation can the method explain?

Across seven skulls under the original method, the premolar brow-to-bar ratio ran from 0.160 to 0.353. The three methods on GRGL span only 0.011. At individual sites the answer varies. Between the eyes, changing methods spans about 20 microstrain against 41 across the seven models. At the balancing cheekbone body (site 14), changing methods spans about 74 against 44 across skulls. The seven models also differ in applied loads. These ranges compare scales and cannot partition causes. Only one skull received all three treatments.

A community that changes [food preparation](MILLING.md) may change how often particular jaw muscles are recruited. The results leave room for that change to alter local strain while preserving a broad regional pattern. For the [impact protection question](HALLEFIXED.md), this makes matched locations and explicit loading assumptions especially important. None of these biting runs changes brow projection, simulates a blow or follows growth. They cannot establish why a ridge evolved.

## Reproduction and limits

Run `sh research/fields/face/replay_browpull.sh` from the repository root. The [replay](replay_browpull.sh) fetches four pinned supplements from the [open study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4975005/). The [parser](browpull.py) reads three vector paths and eight axis ticks as text without executing PostScript. It checks the original trace against [the tabulated premolar results](https://doi.org/10.7717/peerj.2242/supp-3) using the [previous reader](browbite.py). The largest discrepancy was 0.31 microstrain. The ±1 allowance is a sensitivity choice. Decimal places document the extraction.

[Results](browpull.txt) include all site changes. [Tests](test_browpull.py) check the bounds against all endpoint combinations in two examples, scale invariance and curve identification. [Lean](BrowPull.lean) checks the conditional inequality for comparing strain per force using integer units. It does not validate the data, the solver or the chosen denominator.
