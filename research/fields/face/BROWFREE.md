# Can the brow keep less energy yet move more at the rear?

> **Working simulation · open for review.** AI-assisted analysis of one isolated elastic strip. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20recoil). All loads and times use model units. No injury thresholds are assumed.

**Yes, in this model.** At the central patch, moving bone forward reduced peak front motion relative to the strip by 50%. The local rear patch moved 2.53 times as much. At the end, the share of incoming energy left in internal vibration and deformation fell from 92% to 64%. Where motion occurs matters even when less energy stays in the structure.

The example uses column 38, mass 250 and spring 8. I selected it after looking at the results. An [earlier contact model](BROWBOUNCE.md) held the ends of the strip still. Here the strip is free to translate, turn and deform. Neither extreme reproduces attachment to a living skull.

## What moved?

I used the [University of North Carolina CT archived at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. As in the [earlier comparison](BROWAIR.md), the artificial variant packs each line of retained bone against its existing front surface. This changes connections between walls, the back surface and the distribution of mass. It preserves the amount of bone on each line and the front outline. It does not simulate growing a thicker or more projecting ridge.

For each time step I fit translation and small rotation to all nodes, weighting them by mass. Subtracting that motion leaves a displacement relative to the strip. The peak comes from the absolute value of the signed mean along the impact direction, after subtraction. Contact always responds to the actual front motion. The three readings below use the same incoming object in both geometries.

| Central example, packed divided by original | Front | Local rear | Shared rear positions |
|---|---:|---:|---:|
| Free strip, observed from outside | 0.945 | 1.400 | 1.117 |
| Free strip, translation and rotation removed | 0.496 | 2.533 | 1.676 |

The local rear follows the last bone node on each loaded line. Those nodes can move to different depths when bone is packed. The shared reading uses rear coordinates that agree across the two geometries, excluding the earlier clamped margins. It averages a much larger region. Motion in opposite directions can cancel in either measurement. A large ratio may reflect a small original mean.

## How often does the direction change?

I crossed three patch locations, four masses and four contact springs at the original threshold of 1,500 and step 0.1. All 48 comparisons have incoming energy 0.5. The table counts cases where packing increased the peak rear reading.

| Column | Clamped | Free as observed | Free relative to strip | Shared rear relative to strip |
|---|---:|---:|---:|---:|
| 26 | 4/16 | 4/16 | 1/16 | 16/16 |
| 38 | 16/16 | 16/16 | 16/16 | 16/16 |
| 51 | 5/16 | 15/16 | 11/16 | 16/16 |

Relative front motion decreased in all 48. The local rear comparison changed direction in 11 cases between clamping and free motion after removing recoil. Only two of those changes had ratios more than 2% from equality on both sides. That tolerance is illustrative. The middle patch showed increased relative rear motion in 10 of 16 at threshold 1,300 and 16 of 16 at 1,700 using step 0.2. These are related sensitivity runs from one scan.

## Where did the energy go?

The object can leave with some of its initial energy. The strip takes up energy in translation, rotation and internal motion. The contact spring is unloaded at the end of every free run. In the central example the two geometries took up 4.0% and 6.7% of incoming energy as rigid motion. The object retained about 3.7% and 28.8% respectively. The remainder includes both internal kinetic energy and elastic strain energy. The model has no dissipation or bone failure.

[Direct integration](check_browfree.py) independently advances the object and all nodes for the example. It computes recoil from linear and angular momentum and evaluates internal energy directly, agreeing with the impulse calculation to within 0.003 percentage points of incoming energy. In the main grid the packed estimate was lower in all 48, but only 40 gaps exceeded twice the larger energy accounting discrepancy plus rounding. That check does not bound modelling error. The largest accounting discrepancy was 0.71% of incoming energy. Changing the step from 0.2 to 0.1 retained the directions of the displacement comparisons. A further step of 0.05 at column 51 changed the free displacement, force and impulse ratios by less than 0.5%.

For the protective buttressing hypothesis, a quieter front surface and lower retained energy are ambiguous evidence. A projection could still [intercept contact before the eye](RIM.md). Establishing protection from fracture or injury would require measurements tied to the tissues at risk. These results cannot reveal a history of fighting from facial appearance.

[A direct strain calculation](BROWSTRAIN.md) compares stretching and shortening under the same central impact.

## Replay

Run `sh replay_browfree.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_browfree.sh) verifies the archive through the [reader](rim.py). [Code](browfree.py) uses the [elastic solver](browwave.py) and [contact solver](browbounce.py). In the [output](browfree.txt), A is original and B packed. Energy columns give fractions of initial energy. The clamped comparison is absent at step 0.05 for column 51. [Tests](test_browfree.py) check projection, sensitivity and counts. [Lean](BrowFree.lean) checks only the conditional energy ordering arithmetic.
