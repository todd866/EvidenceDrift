# How much support does a projecting brow need to shield the eye?

[Fossil arch and sinus measurements](PNEUMA.md)

> **Working note · open for review.** AI-assisted simulation on one CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20support). All spring constants are hypothetical.

**A weak brow can still shield the eye.** In this model, moving the upper rim forward helped even when both shapes had only a tenth of the reference stiffness there. When only the projecting shape lost that much support, seven contacts got worse. Those seven outweighed 30 improvements on the reference grid. Moving the patch lower reversed the overall result again.

For a coastal population with a lighter skeleton, the sequence matters. Projection acquired on an already compliant face and projection acquired at the expense of local support are different comparisons. A protruding outline alone cannot tell us which history occurred. Neither the association between swimming and skeletal mass nor a history of fighting is assumed in the calculation.

## What the impact literature measured

The [2014 punch simulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3998953/) used one skull, a fixed upper occiput and a fist surrogate moving at 6 m/s. With a 150 MPa yield criterion, the outer wall of the frontal sinus locally approached failure. The orbital roof stayed below the criterion. The authors compared the result with earlier midface simulations. **They never varied brow projection.** The reported 3.9 kN impact force cannot by itself establish the force at first fracture.

A [frontal bone impact experiment](https://pubmed.ncbi.nlm.nih.gov/21280876/) found higher fracture risk where the impact overlaid a frontal sinus. [Maxillary impact experiments](https://pubmed.ncbi.nlm.nih.gov/21744930/) illustrate why fracture timing matters. Force can continue rising after failure begins. Different targets and contact conditions preclude transferring a fracture curve to the simulated punch. The [Kabwe reconstruction](https://www.nature.com/articles/s41559-018-0528-0) varied brow shape under biting loads. Its results leave impact protection open, and the punch study leaves signalling open.

## Change the support independently of shape

I replayed the [paired contact comparison](TRANSFER.md) on the [UNC CT, courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Each of 126 paths combines one of two sockets, three horizontal offsets, seven heights and three radii. Two rounded contacts are vertically separated by 18 grid units. The eye is a sphere of radius 12 at reference depth. The upper patch advances by up to four units. Input energy is fixed at D = 4.

Each sampled surface point has an independent spring of weight two, representing its area. Multiply that weight by a factor on the advanced patch. In one comparison apply the factor to **both** shapes. In the other apply it to **only the projected shape**. Leave the eye spring at 100. Gain is the sum of reductions in eye compression across equally weighted paths, in grid units. Positive means less compression. These are repeated calculations on one head.

| Stiffness retained on patch | Gain if both shapes weakened | Gain if only projection weakened | Improved / worse in latter case |
|---|---:|---:|---:|
| 100% | 5.758 | 5.758 | 37 / 0 |
| 50% | 3.548 | 2.980 | 37 / 0 |
| 25% | 2.032 | 1.130 | 37 / 0 |
| 10% | 0.897 | −0.227 | 30 / 7 |

At patch height 25 and CT threshold 1500, 99 paths compressed the baseline eye. No initially spared eye became compressed. At 10% the negative sum persisted at thresholds 1300 and 1700. At height 19 the sum was **positive at all three thresholds**, with one to three paths worse. Neither the grid frequencies nor the stiffness factors estimate real blows or bone properties.

I also restricted weakening to rays with at most two or four contiguous occupied cells from the front of the largest thresholded component. At threshold 1500, height 25 and 10% stiffness on the projected shape alone, the gains were 5.720 and 1.475 respectively. With the four-cell rule at threshold 1700 two paths worsened despite a positive total. A short run can reflect orientation, partial volume or a gap. It does not identify a sinus or measure stiffness. The [structural model](BROW_CT.md) explores internal architecture separately.

## Why the comparisons differ

At the original stopping position let A and B be twice the work of the affected springs before and after projection at full stiffness. Let U and V cover everything else before and after. Advancing points can only increase compression at a fixed position, so B ≥ A and V ≥ U. With shared stiffness factor k, the projected shape has absorbed at least as much energy by that position. It stops no later. This guarantee follows from the spring assumptions.

If only the projecting shape loses support, the condition becomes kB + V ≥ A + U. For B positive the break-even factor is (A + U − V) / B. In the reference whole-patch comparison the largest requirement among initially compressed paths was **19.34%**. That is a threshold for avoiding any worsening on those paths, distinct from the threshold for a positive total. The solver checks initially spared paths separately. No head motion, fracture, soft tissue dynamics, injury probabilities or selection coefficients are modelled.

## Replay

From this directory the [script](backing.py) calls the digest-checked [CT loader](rim.py). Only [aggregate output](backing.txt) is stored. The final column repeats the maximum nonnegative break-even requirement for each mask across stiffness settings.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python backing.py > /tmp/backing.out
diff -u backing.txt /tmp/backing.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_backing test_transfer
lean +leanprover/lean4:v4.36.0 Backing.lean
```

[Tests](test_backing.py) check first runs, a synthetic crossing and agreement with all six earlier full-stiffness totals. [Lean](Backing.lean) checks the shared comparison, the rearranged inequality and stop ordering in integer units under the stated assumptions. It does not certify the CT segmentation or numerical solver.
