# When the brow determines where the pressure goes

> **Working simulation · open for review.** AI-assisted static contact model from one CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20pads). The outcomes describe how far a loading device moves. Neither measures protection from injury.

**A result that looked consistent across skull sections depended on how we applied force.** In [the earlier calculation](BROWSPREAD.md), we specified exactly how much force reached each part of the brow. At a 25–50–25 split, stiffening the centre reduced movement more when all three patches were loaded together. Stiffening material chosen for all three positions performed better when each patch was loaded separately.

Let the contact forces adjust as the brow deforms. In the larger model **none of 24 matched settings retained that reversal at full force**. The mixed pattern won every simultaneous comparison there. But when we averaged travel over the rise in force, 14 settings retained the original reversal. A device can travel less over much of its approach and still travel farther by the end.

## How we matched the earlier comparison

Keep the same 135 surface nodes and two patterns of 323 bricks stiffened by 20%. Replace uniform prescribed forces with three linked pads. Each has 45 independent contact points that can push and lose contact. The pads move together along the scan depth axis without rotation. They encounter only these three patches. The model omits shear, skin, fracture, inertia and any constraint from intervening anatomy.

First set relative gaps from the depths of the 135 nodes. Then, for the matched comparison, adjust each pad's starting height so the unmodified brow carries 25%, 50% and 25% of the final unit force. Keep these new heights fixed as material changes. Recompute all contact forces freely. This matches the earlier baseline patch totals at full force only. The distribution within each patch, the engagement sequence and the measured travel can all differ from the earlier experiment.

For separate events press each pad alone to unit force and average its percentage results with the baseline patch shares as weights. For simultaneous events use one unit of force across all pads. Travel starts from first contact in each experiment. Positive differences favour the centre pattern. Each entry below is its percentage reduction from the original travel minus the mixed pattern's reduction, in percentage points.

| Larger section, ends fixed, matched pads with no extra compliance | Separate at full force | Together at full force | Separate mean | Together mean |
|---|---:|---:|---:|---:|
| No depth variation within each pad | −0.272 | −0.220 | −0.272 | +0.251 |
| Depth profile scaled to 1 before matching | −0.145 | −0.360 | −0.245 | +0.016 |
| Scaled to 4 | −0.312 | −0.703 | −0.457 | −0.136 |
| Scaled to 16 | −0.694 | −1.424 | −0.993 | −1.419 |

Even in the first row only 63 of 135 nodes carry baseline force above 10⁻⁸ at the end of simultaneous loading. Reinforcement changes a patch's share by up to 3.44 percentage points there. Neither the number touching nor the share is a measure of local damage.

Each crop has two support choices (ends fixed or four cut faces fixed), three added compliances per node (0, 5, 50) and four gap scales (0, 1, 4, 16). The small 4,483-brick strip retained the original reversal in one matched setting at full force and three for mean travel. The larger crop has 19,478 bricks. Without height matching, the original direction of reversal occurred in neither crop at full force. In the larger crop it appeared twice for mean travel. All counts describe the selected grid, with correlated settings on the same scan.

The [report](browpads.txt) labels the unadjusted profiles `raw`. Depth is rescaled from its minimum to maximum over the contact nodes, preserving order at positive scales. The magnitudes are invented in model units. All forces and gaps can be reduced together to keep deformations small. A zero scale represents a fitted surface. No scale has been calibrated to a real object or tissue.

## Why the two readings can disagree

Consider two independent springs with a gap of ½ before the second engages. Compare compliances (0.9, 1) and (1, 0.5). At unit force the first pair travels 81/114 and the second 76/114. The first pair moves less early on, before the second spring engages. Averaged uniformly over force from zero to one, travel is about 0.408 and 0.417 respectively. [Lean](BrowPads.lean) checks both final equilibria and the reversed arithmetic comparison in integer units.

For the CT calculation let H map normal forces to node displacements, including any added pad compliance. At total force f, minimise qᵀHq/2 + gᵀq over nonnegative node forces summing to f, where g holds initial gaps. At each loaded node Hq + g equals the device travel t. At unloaded nodes it is at least t. To match baseline shares first constrain totals separately by pad, then subtract each pad's solved travel from its gaps and shift the minimum gap to zero. A second solve checks recovery without the separate constraints.

The derivative of the minimised objective with respect to f is t. Within a fixed contact set this follows by differentiating along the solution, since active forces sum to f and each active gradient equals t. Integrate across successive sets. The objective starts at zero and at unit force equals (t + gᵀq)/2, giving mean travel over force. This quantity is complementary energy. It is not absorbed impact energy or an average over time.

## Historical interpretation and replay

A change in the material or shape making contact could change which parts of the brow support one another. Before assigning a protective role in contests or accidents, the more useful comparison would pair an observed contact distribution with deformation of the orbit or tissue behind the wall. Neither a visible ridge nor the endpoint of a mechanical test supplies both.

Run `sh research/fields/face/replay_browpads.sh` with curl, uv and elan. The [runner](replay_browpads.sh) uses the [existing hash-checked loader](browframe.py) for the [UNC CT archived at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. The [solver](browpads.py) checks equilibrium, reciprocity, contact conditions and the earlier uniform-force comparison. [Tests](test_browpads.py) include a numerical force ramp, independent constrained optimisation on synthetic matrices and the reported matched counts.
