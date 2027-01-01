# Does distributed brow support help on a second skull?

> **Working simulation · open for review.** AI-assisted comparison of two archived skull models. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Halle%20brow). These are changes in simulated bone strain. No injury probability, behaviour or selection pressure follows from them.

**One finding carried over. Another failed.** In the [first skull](BROWREAR.md), distributing extra stiffness across the brow produced less rear tensile strain than concentrating it near the middle. It also reduced strain compared with leaving the skull alone. Both statements held in all 24 settings of the larger model.

On a second scan from Halle, distributed reinforcement again beat central reinforcement in **24 of 24** main comparisons. But relative to leaving the bone unchanged, distributed reinforcement reduced rear strain in **10** settings and increased it in **14**. In those 14 settings both modifications increased strain. The better of two ways of stiffening the brow could still make this particular outcome worse.

For example, with only the ends held, fitted contact patches and no extra pad compliance, the central change increased rear strain by 3.26% and the distributed change increased it by 2.07%. Fix the top and bottom as well, recalibrating pad heights to match the same initial force shares. The changes become +0.057% and −0.090%. These are tiny differences in a model with artificial supports.

## What was carried across?

I transferred the rule for choosing material to stiffen. Each scan gets its own two patterns. One targets high strain energy under a central load. The other targets high average energy shares across three load positions. Both raise elastic modulus by 20% in 323 equal bricks chosen on a smaller strip. The main Halle strip offers 2,873 eligible bricks compared with 3,233 on the first scan. Matching the count leaves the fraction different. These are hypothetical changes at fixed mass and shape.

I then tested both on a larger region using the same [adaptive contact model](BROWPADS.md). For each unmodified structure adjust three pad heights to give 25%, 50%, 25% of the final unit force. Keep the heights and total force, allowing forces at the 135 contact points to redistribute after reinforcement. Two support conditions, three added pad compliances (0, 5, 50) and four within-profile gap scales (0, 1, 4, 16 before height matching) give 24 settings per geometry. These settings are correlated, with no assigned frequencies in the world.

As before, look along the depth axis beneath each pad for columns containing a gap between occupied bricks. Take the last occupied brick on each such ray. Summarise the positive part of the largest principal strain at brick centres by its root mean square. This definition makes no assumption that a gap is a sinus or that the last brick borders a particular tissue.

On the main Halle geometry, **eight of the 89 rear bricks were themselves stiffened in at least one plan**. Restricting the readout to the 81 untouched bricks left the distributed plan ahead in 20 settings, with a decrease from baseline in nine. Sampling at eight integration points per brick across all 89 also gave 20 wins. Using the 90th percentile across brick centres gave 16. Holding the original nodal forces fixed gave just five. In that last control the applied forces could be incompatible with actual pad contact.

## How much depends on the reconstruction?

Keep a brick if at least the indicated fraction of its 1,024 small voxels contains segmented bone. Use one-half for the main run. Try three-eighths and five-eighths at the same position, then move the whole analysis four millimetres toward the top of the skull at the main threshold. Each entry in the final three columns counts favourable comparisons out of 24 using the distributed pattern.

| Level and occupied fraction | Bricks | Rear sample | Less travel than central | Less rear strain than central | Less rear strain than unmodified |
|---|---:|---:|---:|---:|---:|
| 52, 1/2 | 11,012 | 89 | 24 | 24 | 10 |
| 52, 3/8 | 14,409 | 59 | 24 | 22 | 21 |
| 52, 5/8 | 7,903 | 95 | 9 | 19 | 7 |
| 54, 1/2 | 12,246 | 76 | 18 | 24 | 18 |

Changing the threshold changes the structure, the bricks selected for reinforcement and which rays contain a gap. A lower threshold can bridge gaps and remove rays from the readout. The contrast between seven and 21 decreases is a sensitivity of the whole procedure. It does not isolate a causal effect of adding bone. The extra height check also moves the supports and reselects both patterns.

For the fighting hypothesis, the historical question is whether a change improved outcomes compared with what came before. A comparison between two reinforced forms can give the same answer across anatomies while concealing opposite changes relative to the original. Here neither scan represents an ancestor. A replacement of one simulated pattern by another cannot identify the cause of an actual evolutionary transition.

## Geometry and provenance

I used Thomas Kirchner's [A micro-CT of a human skull, version 1](https://doi.org/10.5281/zenodo.6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [descriptor](https://zenodo.org/records/6108435/files/README.pdf) documents consent for scientific use, the semi-manual segmentation, isotropic 0.125 mm spacing and a preparation cut. Only aggregate comparisons and new analysis code are distributed here.

From the segmented NRRD, count occupied voxels in 8 × 8 × 16 blocks starting at index zero and discard incomplete edge blocks. This gives 1 × 1 × 2 mm bricks. I identified the facial side by the nasal and orbital profiles at the high row indices. Reverse depth and slice order for the solver. At level 52 the small strip spans coarse columns 34–110 and slices 56 down to 49. The central contact node is at the boundary between slices 53 and 52. Expand by eight columns per side and eight slices above and below for the larger test. I selected these levels by inspecting geometry before calculating the strain comparisons. The positions are approximate, without formal registration between skulls.

I checked for a continuous face-connected bone path across the 77 mm width in each of ten 2 mm slabs at original resolution, using source rows 1360–1695 and columns 272–887. All ten slabs from 48 through 57 passed. A path can skirt a local defect. This check cannot locate the entire preparation cut or establish an intact load path around the whole skull.

A [validation experiment under biting loads](https://doi.org/10.1111/joa.12384) found that representing internal walls affected agreement with measured strains. That experiment does not validate these pad loads. Differences between the two reconstructions could reflect acquisition, segmentation, placement, cut surfaces and material assumptions as well as anatomy. Two skulls cannot establish a population pattern.

## Reproduce

Run `sh research/fields/face/replay_hallefront.sh` with curl, uv and elan. If Zenodo rate-limits the download, pass the absolute path to `halle_skull_segmented.nrrd` as the first argument. The [runner](replay_hallefront.sh) uses the [analysis](hallefront.py) to check SHA-256, reduce the mask and recompute all cases. [Tests](test_hallefront.py) check connectivity, block counting, orientation and the main comparison. [Lean](HalleFront.lean) checks only the arithmetic partition given the ordering and counts. In the [report](hallefront.txt), negative comparison values favour distributed reinforcement. Negative changes in the final three columns indicate decreases relative to unmodified bone.
