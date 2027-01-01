# What changes when the brow pushes back?

> **Working simulation · open for review.** AI-assisted comparison of one CT-derived strip with a rearranged interior. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20rebound). The model uses arbitrary units and an idealised elastic contact. It measures motion in bone, with no injury threshold.

A change in skull structure can change the blow itself. At one lateral patch, moving bone forward appeared to reduce rear motion by **4.8%** when I imposed the original force history. When the same incoming object could react to the new structure, rear motion **increased by 16.6%**. The packed brow experienced 6.7% higher peak force and 22.7% greater impulse. This example was selected after inspecting the grid.

That difference matters for interpreting protective buttressing. Imagine two people facing the same physical contest. Equal incoming energy need not mean equal force through time. A structure that looks favourable under one fixed load may change how long the two surfaces interact, how much momentum they exchange and what moves behind the contact. Here the local change of direction happened even with just one uninterrupted contact.

## Two ways to compare the same change in anatomy

I used the [UNC CT archived by Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. As in the [pulse experiment](BROWWAVE.md), the second strip packs each line of retained bone against its original front, preserving the front profile and bone quantity along that line. The rear surface can change position.

First I simulated an object meeting the original strip. Then I compared two experiments on the packed strip.

* In the **replay**, I gave the packed strip the exact force history recorded on the original. This isolates the response of the structure to a specified input.
* In the **coupled run**, the object began with the same mass, velocity and contact spring as before. Each time step the strip's motion changed the object's next force. The spring could push, release and engage again.

The table shows peak absolute displacement of the mean along the direction of loading, relative to the original strip. The rear reading follows the back surface under the patch. The shared reading uses 231 unchanged rear node positions across the strip. Each signal reaches its own peak over 200 model time units.

| Column 51, mass 250, spring 8 | Front | Local rear | Shared rear |
|---|---:|---:|---:|
| Original | 1 | 1 | 1 |
| Packed, replay | 0.585 | 0.952 | 1.086 |
| Packed, coupled | 0.718 | 1.166 | 1.325 |

The local rear reading changes direction. The shared reading increases in both comparisons. Thus the reversal depends on which material we observe. These are displacements of spatial averages. They do not measure stresses in the brain or the onset of a fracture.

## Where the reversal occurs

I used columns 26, 38 and 51, masses 2, 10, 50 and 250, and spring coefficients 0.1, 0.5, 2 and 8. All 48 combinations use the same starting kinetic energy of 0.5. Varying mass also changes velocity and momentum. Each pair uses identical incoming conditions across the two geometries. The main comparison uses a bone threshold of 1,500 and time step 0.1.

| Column | Runs | Local rear increased on replay | Local rear increased when coupled | Direction changed |
|---|---:|---:|---:|---:|
| 26 | 16 | 0 | 4 | 4 |
| 38 | 16 | 16 | 16 | 0 |
| 51 | 16 | 2 | 5 | 3 |

All seven changes occurred at mass 250. Five remain if both ratios must differ from one by more than 1%. All 48 coupled comparisons reduced front motion. The middle patch showed increased local rear motion in every case, consistent with the earlier prescribed pulses. Each contact in the main comparison ended within the time window and occurred only once. The grid has no empirical frequency weights.

After exploring heavier objects I added mass 500 as a stress test. Of 24 individual trajectories at that mass across the three sites and four springs, four had multiple contact episodes and eight were still in contact at the end. At the middle site with spring 8 the original showed three episodes and the packed strip one. The original was still engaged. Those totals describe a finite window, with reflections from the fixed ends and no damping. They cannot establish final impulse or restitution.

[A free-strip comparison](BROWFREE.md) allows recoil and separates rigid motion from deformation.

## Mechanics and checks

The [contact solver](browbounce.py) starts at zero gap, with object speed 1/√mass. The force is spring stiffness times the positive part of object travel minus mean front displacement. It acts uniformly across 45 front nodes and opposes object motion. Individual nodes can move differently because the spring senses the mean. This omits local pressure redistribution, oblique contact, muscle action, tissue damage and recoil of the full head. A model mass of 250 has no assigned real-world counterpart.

The [elastic solver](browwave.py) supplies the impulse response of each strip. A causal convolution updates front displacement before each force calculation. A separate [direct integration](check_browbounce.py) advances the full coupled system for the example above. [Tests](test_browbounce.py) cover repeated contact in a two-mass system, an immovable wall and a free equal-mass collision. [Lean](BrowBounce.lean) checks a scalar momentum-to-work identity in integer units.

The energy diagnostic adds object kinetic energy, cumulative centred work on the strip and the spring term formed from consecutive forces. Contact switching can introduce numerical error. The largest relative discrepancy from initial energy was 0.71% or less in the main grid, versus about 3.61% at step 0.2. Halving the step from 0.2 to 0.1 preserved the seven local reversals. Further refinement to 0.05 at column 38 changed the five coupled ratios by less than 0.12% relative to the finer results over the original four masses. That finer check covers only the middle patch. The [full output](browbounce.txt) includes two further segmentation thresholds at the middle site and the stress tests.

Run `sh research/fields/face/replay_browbounce.sh` from the public root. [Replay](replay_browbounce.sh) pins dependencies, checks the CT archive via the [reader](rim.py), and compares 180 rows including numerical sensitivity runs. In the output A denotes the CT strip and B the packed strip.
