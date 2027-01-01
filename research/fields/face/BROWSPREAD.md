# When the same average load favours different brows

> **Working simulation · open for review.** AI-assisted static analysis of one CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20load%20spread). Lower displacement under an imposed force has no established mapping here to protection from injury.

Imagine four contacts. Two press on the middle of the brow, one on each side. Now imagine four contacts that each press on all three places together, half the force in the middle and a quarter on each side. Every patch gets exactly the same total force across the four events. The force during each event also sums to one.

**Which reinforcement reduces movement more reverses between these histories.** In the largest model, the pattern designed for a mix of locations performs better when the contacts are separate. The pattern designed for the centre performs better when the three patches carry force together. This holds under both ways of supporting the bone and for both absolute and percentage changes in movement.

If physical contests, accidents and routine work all contributed to changing a face over generations, knowing how frequently each region was loaded would leave out how the regions shared each load. That missing information matters even in a linear model. The first patch to touch can also [give way during contact](BROWPAIRS.md). The forces here are imposed examples, without a model of what delivered them.

## Which differences persist?

Keep the [original two patterns](BROWFRAME.md) fixed. Each increases elastic modulus by 20% in 323 equal bricks. Geometry, mass and the three patches of 45 nodes are unchanged. Compare the reduction in force-weighted displacement, relative to the unmodified model for that event, then average the percentages. Positive differences favour the centre pattern. The largest crop contains 19,478 elements.

| Mean central share | Separate, ends fixed | Together, ends fixed | Separate, four faces fixed | Together, four faces fixed |
|---|---:|---:|---:|---:|
| 40% | −0.870 | −0.219 | −0.965 | −0.219 |
| 50% | −0.549 | +0.201 | −0.564 | +0.421 |
| 60% | −0.228 | +0.513 | −0.164 | +0.862 |
| 70% | +0.093 | +0.734 | +0.237 | +1.140 |

All entries are percentage points. The remainder is split equally between the sides. At 50%, the percentage ranking reverses in all eight combinations of crop and supports. **Only the two largest-crop cases retain this 50% reversal in absolute movement.** The differences there are −1.445 and +1.647 thousandths of a model unit for end supports, −0.206 and +1.787 for four faces. At 60%, the centre pattern wins on absolute movement under both histories in every crop. Giving each event equal weight in percentage terms gives relatively more influence to events with little initial movement.

## Could a different combination change the answer again?

Allow any distribution of unit loads over the three patches with the same mean shares. In the largest crop with ends fixed and a 50% central mean, the average difference can range from approximately **−0.645 to +0.201 points**. Separate contacts miss the lower extreme. At 40% even the best such history for the centre pattern leaves it behind by over 0.21 points. At 70% even its worst history leaves it ahead by over 0.034 points. These last two signs also hold with four faces fixed in this crop. These are constraints on a specified mechanical comparison. The model supplies no historical frequencies.

For patch forces p, the displacement measure is pᵀCp with C = FᵀK⁻¹F, where F contains three unit load columns and K is the free stiffness matrix. Simultaneous loading brings in off-diagonal terms. The difference in percentage improvements is pᵀDp divided by pᵀCp, using original C and D equal to 100 times the mixed-pattern response matrix minus 100 times the centre-pattern matrix. Thus even linear elasticity does not make the score a linear function of the shares.

The calculation searches over distributions on 5,151 force splits in one-percent increments. A linear program holds the mean fixed. Each feasible optimum gives an attainable value up to solver tolerance. To bound the missed improvement between grid points, take the dual plane L for a minimum. Subtract L(p) times the denominator from the numerator. On each of 10,000 triangles, expand this residual and the denominator as homogeneous cubics in the three local weights, multiplying quadratic terms by the sum of weights, which is one. The code averages over which vertex supplies the linear factor. All denominator coefficients are positive here. The ratio is a weighted average of coefficient ratios, so the smallest ratio bounds any shortfall below the plane. Repeat with the sign reversed for the maximum.

The [report](browspread.txt) gives the grid extrema and outward gaps, each below 0.0011 points before allowing for numerical error. This floating-point check concerns discretisation alone. The thin margins could easily be less than the effects of changing material properties, soft tissues or support assumptions. The models share a single anatomy and the same threshold. They omit fracture, head motion, contact dynamics and tissue injury. They do not establish why a brow evolved or how its owner behaved.

## Reproduce

Run `sh research/fields/face/replay_browspread.sh` with curl, uv and elan. The [runner](replay_browspread.sh) uses the [existing hash-checked loader](browframe.py) for the [UNC CT archived at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. The [solver](browspread.py) checks unchanged load nodes, equilibrium and reciprocity. [Tests](test_browspread.py) check direct solves on synthetic data, an off-grid analytic minimum, triangle areas, earlier results and the two largest-crop reversals. [Lean](BrowSpread.lean) checks that a linear bound on individual events sums to the corresponding bound at aggregate forces in integer units. It does not certify the numerical planes or the anatomy.
