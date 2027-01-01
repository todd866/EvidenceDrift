# How much of the brow's support lies outside the strip?

> **Working simulation · open for review.** AI-assisted static analysis of one archived CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20support). The model measures local displacement under a prescribed force. It cannot estimate injury risk.

**Adding surrounding bone reversed the ranking of two ways to stiffen the same brow.** In the [original strip](BROWENERGY.md), when six out of ten contacts were central and two landed on each side, the centre-specific pattern gave a slightly stiffer response than a pattern chosen for all three positions. In the largest crop, the mixed pattern won under both ways of holding the bone. The margins were small. The frequencies are illustrative.

The leading surface, all 135 loaded nodes and the two patterns of altered material stayed in exactly the same places. A change to the part *outside* the region of interest was enough to change which pattern did better. That matters for interpreting a projecting brow on an incomplete skull.

## What moved the result?

Each experiment raises the elastic modulus of 323 equal-sized elements by 20%. The outcome is the percentage decrease in average movement of a loaded patch, measured separately under each of three unit forces. The centre pattern targets elements with high strain energy under central loading. The mixed pattern targets the largest mean energy shares across all three loads. Both use the same 3,233 eligible elements inside the old strip.

For each pattern, weight the central outcome by the chosen fraction of central contacts and split the remaining weight equally between the two side outcomes. The table gives the fraction at which the two patterns tie. Above it the centre pattern wins. The two end faces are always fixed. The second support condition also fixes the top and bottom cut faces.

| Additional slices above and below | Elements | Original patterns, ends only | Original patterns, four faces | Reselect both, ends only | Reselect both, four faces |
|---|---:|---:|---:|---:|---:|
| 0 | 4,483 | 53.04% | 65.00% | 53.04% | 64.16% |
| 2 | 7,074 | 60.69% | 67.34% | 57.62% | 62.03% |
| 4 | 10,019 | 63.55% | 66.16% | 59.63% | 61.37% |
| 8 | 19,478 | 67.11% | 64.08% | 60.92% | 60.46% |

The previous 64.16% result included reselecting both patterns after changing the supports. Carrying the original choices across gives 65.00%. This distinction grows on the larger crops. At four extra slices with only the ends fixed, **reselecting alone changes the winner** at 60% central contact.

In the largest crop with ends fixed, the original strip holds 76.8% of the central strain energy and 67.6% and 67.9% of the side energies. Reselecting keeps 233 of 323 elements in each pattern. At 60% central contact, the mixed pattern's advantage falls from 0.228 to 0.040 percentage points after reselection. With four faces fixed it falls from 0.164 to 0.027 points. The similar final crossover values conceal substantial differences in absolute movement. The central compliance before stiffening is 1.999 versus 1.224 in model units. Neither support choice has been validated against this person's intact skull.

One earlier finding held up better. For equal weights on the three loads, the original mixed pattern in the largest crop reduces movement by 3.99% with ends fixed and 4.37% with four faces fixed. Stiffening the same amount of the most forward material gives 1.86% and 1.95% respectively. The mixed pattern was explicitly chosen for this objective in the small model. This checks how well it transfers within one scan.

## How a cut edge nearly became an anatomical result

The [University of North Carolina CT archived at Stanford](https://graphics.stanford.edu/data/voldata/) is courtesy of North Carolina Memorial Hospital. I first expanded the original crop by two columns per extra slice on both sides, keeping its depth of 56 rows. At eight extra slices, 400 retained elements reached the back cut and **zero** reached one intended end support. The curved structure had left the box. I discarded that mechanical comparison. The first four lines of the [output](browframe.txt) reproduce the geometry check.

I then allowed 215 rows in depth and expanded by one column per extra slice on each side. The narrower expansion keeps the largest model focused on the front of the head. These are exploratory choices after inspecting the geometry. The original crop uses columns 70–146 and files 29–36. The largest uses columns 62–154 and files 21–44. All final searches use rows 30–244 and voxel proportions 1 × 1 × 2. Image indices start at zero. Among voxels above 1,500, take the face-connected component containing the first occupied voxel on the central ray at column 108 in file 33. A search for the largest component over a deep box can select the back of the skull instead. Both end supports intersect the selected bone and neither depth boundary cuts it in all final cases.

Crop width, height and support locations move together. These calculations cannot separate their contributions. The model omits soft tissues, fracture, head movement, material variation and the rest of the skull. A [human cranial validation experiment](https://doi.org/10.1111/joa.12384) found a similar deformation pattern despite a roughly 3.5-fold discrepancy in strain magnitude in a simplified model under different loading. That observation cautions against interpreting the numerical thresholds here as biological constants. It supplies no correction factor.

For a history involving coastal work, accidents and organised contests, the unanswered question is which tissues benefited under which contacts. A change in the geometry of the surrounding face could change the response of the brow even if local reinforcement stayed constant. Neither the origin of the load nor selection for protection can be read from this simulation.

## Reproduction

Run `sh research/fields/face/replay_browframe.sh` with curl, uv and elan. The [replay](replay_browframe.sh) checks the source hash in the analysis script, recomputes all results, and runs [four tests](test_browframe.py) and [Lean](BrowFrame.lean). The Lean result checks the arithmetic of the 60% comparison in common rational units.

The [solver](browframe.py) uses the original linear brick elements, Poisson ratio 0.3 and unit baseline modulus. It factors the free stiffness K once per crop and support choice. For the selected contribution B and force F it iterates v ← K⁻¹(F − 0.2 Bv). Because B and K − B are positive semidefinite, the iteration contracts by at most 0.2 in the K norm. The program checks equilibrium residuals, unchanged contact nodes, energy sums and [bounds on the finite changes](BROWENERGY.md). The tests compare the iteration with a direct solve on synthetic matrices, check load placement, reproduce the earlier strip values with a different solver and check all 15 crossover calculations from rounded output.
