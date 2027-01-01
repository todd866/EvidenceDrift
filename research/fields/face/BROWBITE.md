# How hard does a bite load the brow?

> **Working reanalysis · open for review.** AI-assisted comparison of published finite element outputs and a separate bench experiment. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20bite). The models cover unilateral biting.

**In seven human skull models the most strained of three brow sites was always below the less strained of the two bony bars beside the eyes.** This held for premolar and molar bites using von Mises strain, a scalar measure of distortion. Yet only one skull per bite placed all three brow sites below every other sampled facial site. Local anatomy matters when asking whether the brow has unusually little work to do during feeding.

## Following the same skull through two bites

I paired the seven ALL-HUM models in [Ledogar et al. (2016), supplements 3 and 4](https://doi.org/10.7717/peerj.2242). The authors chose six skulls for contrasting shapes and one near the centre of their shape sample. Sites 1–3 are between and above the eyes. Sites 4–5 are the working and balancing postorbital bars. I divided the highest brow reading by the lower bar reading within each skull. A ratio below one means that either bar exceeds every brow site.

| Bite | Median ratio | Range over skulls | Smallest gap between regions |
|---|---:|---:|---:|
| Upper first premolar (P3) | 0.238 | 0.160–0.353 | 156 microstrain |
| Upper second molar (M2) | 0.366 | 0.187–0.529 | 49 microstrain |

Changing the denominator to the median of all eleven facial sites outside the brow yields median ratios of 0.247 and 0.370. All fourteen comparisons remain below one. These are repeated conditions on seven selected geometries.

The apparent increase deserves scrutiny. Between the eyes, the molar reading fell in every model. On the biting side, the bar reading also fell in every model. Comparing the brow directly above that eye with the bar beside it, their ratio rose in only three skulls and fell in four. On the other side it rose in four and fell in three. The group summary hides variation in how the load shifts across the face.

Five skulls produced tension at the working jaw joint in the initial molar run. [Table 9](https://doi.org/10.7717/peerj.2242/table-9) reports adjustments to the balancing muscles. I used the site outputs as deposited, without assigning them to a particular adjustment. Restricting the comparison to the two models that avoided this problem from the outset leaves minimum bar-to-brow gaps of 168 and 98 microstrain. Two skulls give little information about variation.

## A physical check narrows the claim

In a separate validation head, the authors reported three premolar loading trials and a model matched to that head. [Table 6](https://doi.org/10.7717/peerj.2242/table-6) gives principal strains. I compared the published trial means with model outputs, keeping tensile and compressive magnitudes separate. These are different measures from von Mises strain.

| Highest brow divided by lower bar | Physical trial means | Matched simulation |
|---|---:|---:|
| Tension | 1.00 | 0.74 |
| Compression magnitude | 0.80 | 1.25 |

The compression ordering reverses. The model puts the greatest brow compression between the eyes, at 15 microstrain, against 12 at the lower bar. On the bench the greatest brow compression is above the working eye, at 11.67 against 14.67. Both comparisons involve small differences. The reported means cannot establish how often the order held trial by trial. Comparing each eye with its own bar instead gives lower brow readings on both sides for both measures in both settings. A good overall fit can coexist with uncertainty about a local ranking.

## What this changes in the reconstruction

A community could [shift food preparation](MILLING.md), change jaw loading during growth and keep ritualised contests. These processes can affect different parts of the same face. A low strain in an existing ridge can arise because the ridge already carries the load efficiently or because the load largely bypasses it. [Virtual changes to the Kabwe 1 brow](https://doi.org/10.1038/s41559-018-0528-0) offer a more direct intervention on shape, but on a different skull. [Primate feeding experiments](https://doi.org/10.1002/ajpa.1330860102) provide another comparison with different anatomy.

By the same standard, our [local reinforcement simulations](HALLEFIXED.md) change stiffness under static contact and depend on where strain is read. They cannot establish injury reduction or past selection for fighting. The useful comparison would change the same geometry under both loading regimes, track the same material and measure how much a change costs elsewhere. A large response to contact alongside a small feeding response would still leave development, display and noncombat injuries in play.

## Reproduction

Run `sh research/fields/face/replay_browbite.sh` from the repository root. The [replay](replay_browbite.sh) retrieves the open article and two supplements. The [parser and hashes](browbite.py) check all 196 model-site rows and read the separate validation table. [Results](browbite.txt) include the paired ratios. [Tests](test_browbite.py) check site alignment, ties, scale and signs. [Lean](BrowBite.lean) checks common positive scaling and preservation of an ordering when the gap exceeds twice a uniform absolute error bound. No empirical error bound is assumed. The calculation reuses the authors' outputs without rerunning their solver.
