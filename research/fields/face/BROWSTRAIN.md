# Did the bone stretch where the brow moved?

> **Working simulation · open for review.** AI-assisted finite element comparison of one freely moving strip. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20strain). Strain here is simulated local deformation. No fracture law is fitted.

**The rear patch moved 2.53 times as far in the earlier central example. Its upper range of tensile strain rose by only 13%.** Bone farther from the impact gave a different answer. Across the rear positions that remained in place in both reconstructions, the same strain measure fell by 5%.

I used the [University of North Carolina CT archived at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. As in the [recoil calculation](BROWFREE.md), the artificial reconstruction moves each line of retained bone forward against its existing front surface. Bone amount and front outline are preserved. Internal connections, rear depth and the distribution of mass can change. This comparison cannot tell us whether adding a projecting brow would protect an eye.

## What happens at the front and back?

In each small volume of the mesh I measured the largest stretch and the magnitude of the largest shortening over 200 model time units. The table compares the 95th percentile of each set of peaks. Values below one mean less strain after rearrangement. The central example uses column 38, incoming mass 250 and contact spring 8. The earlier motion measure was a peak of an average displacement. The strain measure is a percentile of individual peaks. These ratios need not agree even in a simple structure.

| Region | Elements per reconstruction | Stretch ratio | Shortening ratio |
|---|---:|---:|---:|
| Front under contact | 32 | 0.713 | 1.141 |
| Back under contact | 32 | 1.126 | 0.768 |
| Rear positions common to both | 201 | 0.951 | 1.141 |
| All positions common to both | 3,464 | 0.749 | 0.758 |
| Whole strip | 4,483 | 0.778 | 0.800 |

**None of the 32 rear elements under the contact stayed at the same depth.** The local comparison follows the back of each line of bone. The 201 common rear elements instead compare identical coordinates elsewhere. Neither comparison isolates the original material behind the contact. Identical coordinates can also have different neighbours.

At the front, peak shortening increased on 29 lines and stretch increased on three. At the back, stretch increased on 26 and shortening increased on three. At least 17 of the 32 lines therefore had both patterns together, greater front shortening without greater front stretch and greater rear stretch without greater rear shortening. Subtract at most 3 + 3 + 6 + 3 exceptions from 32. The peaks may occur at different times.

## Is the pattern confined to that impact?

I ran three patch locations under two incoming objects with equal kinetic energy. Changing the object also changes its speed, momentum and contact spring. The table gives stretch ratios. Each comparison uses identical incoming conditions on the two structures.

| Column | Mass, spring | Local rear | Common rear | All common positions | Whole strip |
|---|---|---:|---:|---:|---:|
| 26 | 250, 8 | 1.329 | 1.103 | 0.887 | 0.913 |
| 38 | 250, 8 | 1.126 | 0.951 | 0.749 | 0.778 |
| 51 | 250, 8 | 0.918 | 1.228 | 0.845 | 0.832 |
| 26 | 10, 2 | 2.690 | 1.190 | 0.916 | 1.065 |
| 38 | 10, 2 | 2.318 | 1.082 | 0.823 | 1.044 |
| 51 | 10, 2 | 1.680 | 1.288 | 0.885 | 1.076 |

The common positions show lower upper-range stretching and shortening in all six runs. Including the positions that differ between reconstructions reverses both comparisons for the lighter object at every site. Restricting the analysis to common positions excludes the places most directly affected by moving the bone. A lower percentile there can coexist with higher strain elsewhere.

## Checks and limits

The default CT threshold is 1,500, the step is 0.1 and strain is sampled every 0.5 time units. For the central example, halving the integration step or sampling every step changed each of the ten percentile ratios by less than 0.003. At thresholds 1,300 and 1,700 with step 0.2 and sampling every 0.4, local rear stretch ratios were 1.04 and 1.87. The shortening ratios were **0.70 and 2.07**. The segmentation comparison also changes the sampled bone and differs in timing from the main run. At 1,300 even the local rear stretch maximum fell while its 95th percentile rose.

The model uses small-strain linear elasticity, a uniform material and an isolated strip. It measures the symmetric displacement gradient at element centres. It can miss peaks within an element, and no mesh convergence or tissue damage is established. The [static reinforcement study](BROWREAR.md) changes stiffness under other supports. The [physical impact data](BROWPEAK.md) distinguish peak force from fracture onset. Together they motivate reporting outcomes separately before inferring protection, let alone a history of fighting.

[A projection experiment](BROWPROJECT.md) changes the outer shape at constant volume and allows individual contact points to release.

## Replay

Run `sh replay_browstrain.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_browstrain.sh) checks the source archive via the [reader](rim.py). [Code](browstrain.py) directly advances contact and verifies peak force ratios where a [prior run](browfree.txt) exists. [Results](browstrain.txt) give original A and rearranged B. The last two columns count increases along paired lines or at shared positions. −1 indicates no pairing. [Tests](test_browstrain.py) include a separate strain calculation using opposite face centroids, rigid motion, shear and the summary checks. [Lean](BrowStrain.lean) checks the counting bound conditional on the four exception counts.
