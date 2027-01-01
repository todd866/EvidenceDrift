# A stiffer brow can move less in front and more behind

> **Working simulation · open for review.** AI-assisted transient finite element comparison using one archived CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20pulse). All times, forces and displacements are in model units. No fracture or brain tissue is simulated.

In a model of the middle of one brow, rearranging bone toward the front reduced peak motion at the loaded surface by **44%** while increasing peak motion at the rear by **35%**. The rearrangement kept the same front surface and the same amount of bone on each front-to-back line. Moving the load sideways changed the result.

This is a reason to separate three possible advantages of a projecting brow in physical contests. It might intercept contact before the eye, resist local damage or limit motion farther back. The [eye clearance model](RIM.md) addresses the first. [Physical fracture tests](BROWPEAK.md) help define the second. Here I examine one mechanical part of the third. We still need a link between motion in bone and injury to particular tissues before assigning an evolutionary benefit.

## A brief load across three sites

I used the [same UNC CT strip and packing rule](BROWAIR.md), courtesy of North Carolina Memorial Hospital via the [Stanford archive](https://graphics.stanford.edu/data/voldata/). A mass of bone originally spread across several walls can become one continuous stack. This is a deliberately artificial comparison. It preserves the outline seen from the front while changing the rear boundary, connections between walls and distribution of inertia.

Each entry below is the ratio of peak absolute displacement in the packed reconstruction to that in the CT reconstruction. Values above one mean more motion after packing. The pulse lasts 18 time units, observation ends at 200, and the time step is 0.1. I chose this example after inspecting the grid.

| Loaded column | Front patch | Rear of that patch | Shared rear nodes across the strip |
|---|---:|---:|---:|
| 26 | 0.733 | 0.938 | 0.876 |
| 38 | 0.557 | 1.346 | 1.318 |
| 51 | 0.585 | 0.952 | 1.085 |

For each reading I averaged signed displacement along the load direction over the specified nodes at every instant, then took the largest absolute value over time. Opposing movements can cancel. Peaks in different columns of the table can occur at different times.

The two rear measurements answer different questions. One follows the last bone node on each of the 45 loaded lines, whose depths can change when packed. The other tracks the same 231 free rear node positions in both central reconstructions, spread across the strip. This second measurement sacrifices locality to hold coordinates fixed. Its change of direction relative to the local reading at column 51 illustrates why the distinction matters.

## Which results survived?

I tested half-sine loads lasting 2, 6, 18 and 54 time units with equal impulse. For the middle patch, I crossed those durations with four configurations at time step 0.2. These were the central bone threshold of 1,500, alternatives of 1,300 and 1,700, and wider fixed supports at 1,500. Each configuration has its own set of shared nodes.

* In all 16 combinations the front moved less and the local rear moved more after packing, whether observations ended at 100 or 200.
* The shared rear reading increased in only 5 of 16 combinations by time 100, but in all 16 by time 200. This undamped model lets waves reflect from the fixed ends. Late peaks may depend strongly on the cut boundaries.
* For the central configuration at column 26, local rear motion after packing exceeded the original by 3.4% for the shortest pulse at time horizon 100. At duration 18 it fell by 2.8%. Both differences became decreases by horizon 200.

The 16 cases describe one numerical experiment. They are correlated comparisons within one head. These results cannot establish an evolved trade-off, let alone identify a population's history of violence.

## Mechanics and numerical checks

The [simulation](browwave.py) uses [eight-node elastic bricks](voxel.py), spacing 1 × 1 × 2, unit density and Young's modulus, and Poisson ratio 0.3. It splits each brick's mass equally among its corners. All degrees of freedom are fixed at column nodes up to 1 and from 76 onwards, or up to 3 and from 74 in the support check. Each front patch spans nine columns by five slice nodes. Its nodes share the force equally.

Starting at rest, a unit impulse sets the half-step velocity. A central difference update advances the free nodes. Convolving the impulse response with normalised half-sine weights gives the response to each prescribed pulse. Equal impulse permits different work inputs. The model omits contact mechanics, soft tissue, damage, damping and whole-head recoil. Time units have no calibration to a real strike. The plotted [fracture curves](BROWSINUS.md) supply no material parameters here.

The code checks mass, the explicit time-step bound using absolute row sums of the mass-scaled stiffness matrix, and discrete energy during free vibration. [Lean](BrowWave.lean) checks a scalar energy identity for unit mass and time step. [Tests](test_browwave.py) compare a single mode with its exact discrete solution and the convolution with a separately driven two-mass system.

Across all three sites at threshold 1,500 and standard supports, halving the step from 0.2 to 0.1 changed every displacement ratio by less than 1% relative to the finer result. Speed ratios were less stable. One shared-node speed ratio changed sides of one, and the largest relative change was about 24%. I would avoid interpreting those coarse speed estimates. Refining the middle site from 0.05 to 0.025 changed its displacement ratios by less than 0.05% and its speed ratios by less than 0.4%. This checks time resolution only. It leaves mesh resolution and anatomical accuracy open.

Run `sh research/fields/face/replay_browwave.sh` from the public root. [Replay](replay_browwave.sh) pins dependencies and compares all [136 output rows](browwave.txt). The [CT reader](rim.py) verifies the archive hash. Columns after duration give the three displacement ratios in table order, followed by the corresponding ratios for peak absolute finite-difference velocity of the spatial means.
