# How much bone could a supported brow wall spare?

> **Working simulation · open for review.** AI-assisted calculation on an idealised strip. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Frontal%20material%20budget). These mechanical comparisons cannot estimate human injury or fitness.

A lighter skeleton and local reinforcement can coexist. How much material could that actually save? In one model with a 20 mm cavity, **a wall with a central partition used 8.5% less material** while meeting the chosen stress, displacement, force and stability limits across a range of contacts and partition positions. Across a strip 10 mm broad that amounts to **0.13 grams**. Doubling the range of contact positions left no lighter candidate on that grid.

This scale matters for the coastal hypothesis. An anatomical feature could economise on bone locally and still have a minute direct effect on buoyancy. The same geometry could result from a broader pattern of growth or from how the cavity expands. Establishing selection through swimming would require the [whole-body consequences](TRIM.md) of correlated changes, including how often people swam at the surface or worked underwater.

## What the wall must withstand

The [earlier strip experiment](WALLBRACE.md) moved material while keeping the total fixed. Here the unpartitioned reference is 24 mm long and 3.4 mm thick, with 10 or 20 mm of space behind it. [CT summaries](SINUSWALL.md) motivate the scale. All dimensions are illustrative. I keep the front and back surfaces fixed. Making the wall thinner lengthens the partition, so every candidate pays for that extra length.

For every patch position and width I compare against the original wall under the same contact. At equal stored elastic energy I require three things.

1. The average displacement under the patch cannot increase. This is equivalent to requiring no increase in compliance.
2. Peak wall bending stress and partition compression stress must each stay below or at the original wall's peak bending stress. This common comparison level makes no assumption that the two modes have equal failure strength.
3. The partition must pass an ideal elastic buckling check. I also examine a separate cap on the total contact force because a stiffer wall can draw a larger load.

The energy is fixed across all patches at the value that produces 0.001 outer bending strain in the original strip under a centred 4 mm patch. That is a chosen scale. It has no status as a bone injury threshold.

## How a large saving shrinks

First give the central partition its full axial stiffness and allow the two ends of the strip to react in either direction. Contact widths are 4 and 10 mm. With no cap on force, the lightest passing candidates for a 20 mm gap save 36.0% for centred loading alone and 12.5% when offsets up to 3 mm are included. The second saving falls to 6.2% when an edge can lift. No lighter candidate passes to 6 mm with full stiffness.

**The force matters.** The 12.5% candidate draws up to 1.82 times the baseline contact force. Repeating the search with a cap of 1.5 times baseline and widths of 4, 6, 8 and 10 mm leaves no lighter full-stiffness candidate even at the centre, for either gap. I chose that cap to test sensitivity. It has no clinical calibration.

Now let the rear attachment flex so effective axial stiffness is one quarter of the partition's own stiffness. Keep the 1.5 cap and the four contact widths. The strip ends remain attached. The second column below fixes the partition at the centre. The third requires the same candidate to pass there and with its axis displaced 1 mm in either direction.

| Gap and largest contact offset | Material saved, centred partition | Material saved, three partition positions |
|---|---:|---:|
| 10 mm gap, 3 mm offset | 29.8% | 21.7% |
| 10 mm gap, 6 mm offset | 4.5% | 1.9% |
| 20 mm gap, 3 mm offset | 14.6% | 8.5% |
| 20 mm gap, 6 mm offset | None found | None found |

I added the placement check after shifting the two selected centred designs by just 0.25 mm made them exceed the bending limit. At the wider range of partition positions, the 10 mm gap and 6 mm offset case needs a 3.20 mm wall with a 0.32 mm partition. The 20 mm gap and 3 mm offset case needs a 2.50 mm wall with a 0.70 mm partition among the lightest solutions found. Their worst bending ratios are 0.999976 and 0.999045. Such small margins make the exact savings fragile.

For those two designs I checked offsets every 0.05 mm and widths every 0.25 mm from 4 to 10 mm at partition shifts of 0, 0.25 and 1 mm, including both directions of contact. Both still passed. For a hypothetical 10 mm breadth the volume savings are 15.36 and 69.70 cubic millimetres. At the [illustrative cortical density of 1.90 g/cm³](https://pmc.ncbi.nlm.nih.gov/articles/PMC5504181/#T1) that gives 0.029 and 0.132 grams. These conversions assume a uniform strip across that breadth. Nothing in the model establishes how far the shape extends on a real skull.

## How to check the search

The grid uses wall thickness t from 1.40 to 3.38 mm and partition width w from 0.20 to 2.00 mm in 0.02 mm steps. Cross-sectional area is 24t + w(3.4 + gap − t). Only candidates below 81.6 square millimetres qualify. I tested contact offsets from zero every 0.5 mm to each stated limit, using reflection symmetry. A coarser 0.05 mm design grid gives 11.4% in place of 12.5% in the initial comparison. The search covers a discrete family of shapes and the best answer can lie on a grid boundary.

For partition length h and unit breadth the [pinned Euler column](https://www.lsu.edu/eng/docs/FE-Exam-Review/festrengthofmaterials0930.pdf#page=26) has critical axial strain π²(w/h)²/12. Effective stiffness changes represent additional compliance in series at the attachment. The column material and assumed lateral constraint stay fixed. A continuous or short partition, imperfections and restraint from adjacent bone can all change the result. In the 20 mm full-stiffness centred case, omitting this screen permits a 45.9% saving. Tripling the reference strain to 0.003 leaves 20.7%. The strip also omits skull curvature, soft contact layers, local joint stresses, inertia and fracture. No distribution of real contacts is assumed.

Run `sh replay_wallbudget.sh` here with Python 3 and Lean 4.36.0. The [replay](replay_wallbudget.sh) reruns the [search](wallbudget.py) using the [strip solver](wallbrace.py), compares [results](wallbudget.txt), runs [tests](test_wallbudget.py) and checks [Lean](WallBudget.lean). The proofs cover area savings, the mass bound and arithmetic underlying the force cap. They do not prove numerical optimality or biological adaptation.
