# Where does stiffening a brow make the most difference?

> **Working simulation · open for review.** AI-assisted static analysis of one archived CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20stiffness). The percentages measure changes in displacement under fixed force. They cannot estimate protection from injury.

A ridge can [intercept contact](RIM.md) at the most prominent part of the brow while relying on less visible material for support. I asked how much a small patch would move if we could make a limited amount of the existing material stiffer. **Choosing the most forward material reduced average movement by 2.63%. Choosing the same amount using the response to three loads reduced it by 5.05%.** Only 86 of 323 selected bricks were common to both plans.

## Where contact lands changes the ranking

Raise the elastic modulus of 323 selected bricks by 20%, leaving the shape and amount of material unchanged. The table shows the percentage reduction in movement for each load. Higher values mean a stiffer response.

| How bricks were chosen | Lower column | Centre | Higher column | Equal average |
|---|---:|---:|---:|---:|
| Farthest forward | 1.563 | 5.558 | 0.756 | 2.626 |
| Response to lower column | 7.343 | 2.172 | 0.768 | 3.428 |
| Response to centre | 2.238 | 9.049 | 1.410 | 4.232 |
| Response to higher column | 0.877 | 1.569 | 5.766 | 2.737 |
| Response to all three | 5.041 | 7.101 | 3.007 | 5.049 |

Compare the centre plan with the three-load plan. At the centre the first gains 1.948 percentage points. Across the two side positions it loses 2.200 points on average. If both sides are equally frequent, the centre plan wins when the fraction of central contacts exceeds 2.200 / (2.200 + 1.948), about **53%**. This compares two fixed plans. Other patterns could outperform both.

* Pack the material forward on every ray while preserving the front and voxel count, as in the [paired contact study](BROWPAIRS.md). Recompute both plans. The crossover is about 55% from 2.131 / (2.131 + 1.741).
* Fix the long cut edges as well as the ends of the original strip. The crossover moves to 64% from 8.057 / (8.057 + 4.500). At a hypothetical 60% central frequency, this change in supports alone reverses the preferred plan. The new supports are a sensitivity check, not an anatomical reconstruction.
* The three-load plan draws 145 of 323 bricks from the front layer. Its mean strain energy share is 28.65%, compared with 17.69% for a plan confined to the most prominent surface bricks. The corresponding shares are 28.65% versus 17.58% at threshold 1,300 and 28.10% versus 17.36% at 1,700. The shares measure sensitivity to an infinitesimal change. The table uses fresh solves for a finite change.

## What this leaves open about human history

Rules of contests, work aboard boats and falls on a rocky shore could all change where a face encounters a load. An account of selection for protection would need the contact distribution, the costs of damage to different tissues and the developmental cost of changing their support. A contact map alone could fit several histories. No estimate here assigns any share of contacts to fighting.

[Godinho and colleagues](https://www.nature.com/articles/s41559-018-0528-0) found that changing the brow of Kabwe 1 made little difference to mechanical performance during biting. A bite and a force directly on the brow place different demands on bone. Their comparison cannot rule out a role in contact. The present comparison keeps the outline fixed and cannot establish why that outline evolved. [A wall that moves less](SINUSLOAD.md) could still transmit a larger force under another kind of loading. This experiment also leaves [skeletal mass and swimming](TRIM.md) unchanged.

## What changed in the model?

The [UNC cadaver head CT archived by Stanford](https://graphics.stanford.edu/data/voldata/) is courtesy of North Carolina Memorial Hospital. I used the [same strip](BROW_CT.md) spanning files 29–36, columns 70–146 and rows 30–85, with relative voxel spacing 1 × 1 × 2. At a raw threshold above 1,500 the largest face-connected component contains 4,483 eight-node bricks. Each has unit Young's modulus and Poisson ratio 0.3. All results are relative.

I fixed the two ends of the strip. Each unit force acts inward along the scanner depth axis, distributed equally over 45 front nodes in a nine by five patch. Patch centres are at local column nodes 18, 38 and 58. These are three separate static solves. The equal mixture averages their proportional responses. It assigns no frequency to any kind of contact in human history.

Exclude eight columns at either end from the choice of material to stiffen. Each plan uses one tenth of the remaining bricks, rounded down. The forward plan takes the smallest scanner depths. The surface plan takes the first occupied layer along each ray in order of prominence. Ties use array order. The other plans rank bricks by sensitivity to each load separately or by the mean across loads. Disconnected selections are allowed. There is no claim that growth could produce those patterns.

## Checking the calculation

For load F, stiffness matrix K and displacement u, compliance C is Fᵀu. Under a fixed unit load it measures how far the patch moves on average. For a selected region with assembled stiffness B, its share of strain energy is s = uᵀBu/C. Differentiating (K + tB)u(t) = F at zero gives a proportional decrease in compliance of s per unit change in t. Selecting the largest shares maximises the first-order effect at fixed count.

I also solved the changed system at t = 0.2. The proportional decrease must lie between s/6 and s/5. To see why, transform to coordinates where K is the identity on the free degrees of freedom. B in these coordinates has eigenvalues λ between zero and one because the selected and unselected bricks each contribute nonnegative stiffness. Each mode loses a fraction λ/(5 + λ) of its original contribution, between λ/6 and λ/5. Average with the original compliance contributions as weights.

The [Lean check](BrowEnergy.lean) proves the conditional ordering when the two bounds separate and the arithmetic of a single swap in common rational units. The spectral argument and numerical solves remain outside Lean. The [tests](test_browenergy.py) compare the derivative with a finite difference on a two-brick model and the selection rule with enumeration. The [analysis](browenergy.py) checks free-node equilibrium, energy sums and the finite bounds. Run `sh research/fields/face/replay_browenergy.sh` from the repository root with curl, uv and elan to compare [all outputs](browenergy.txt) and run the checks.
