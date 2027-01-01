# Does the same projecting brow help on a second skull?

> **Working simulation · open for review.** AI-assisted comparison of two CT-derived strips. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Second%20skull%20impact). Independent anatomical registration and measured contact profiles would help most.

[A support comparison](BROWREST.md) tests springs on three sets of cut edges and doubles the observation window.

[A timing analysis](BROWEXTENT.md) counts how many rear elements experience high strain at once and how many do so at any point.

**The clearest benefit on the first scan reversed on the second.** With straight contact and no smoothing, moving the brow forward lowered central rear tensile strain by 10.6% on the UNC strip. On the main Halle reconstruction it raised the same statistic by 19.3%. All four Halle reconstructions gave increases under that loading.

This narrows the claim we can make about [protective buttressing](https://doi.org/10.1111/brv.12112). Adding projection at fixed bone volume can relieve one highly strained spot while exposing more surrounding bone to stretching. Which effect matters for survival would depend on how local damage starts and spreads. This model has no damage rule.

## Move the same amount of bone in the same way

I applied the [oblique impact experiment](BROWANGLE.md) to Thomas Kirchner’s [Halle micro-CT](https://zenodo.org/records/6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [first scan](https://graphics.stanford.edu/data/voldata/) is courtesy of North Carolina Memorial Hospital. Each strip moves forward by up to three model units under a volume-preserving shear. Each spring acts normal to a moving plane. At each of 32 rear elements under a patch I took the largest tensile strain over time, then the 95th percentile across those elements.

| Central patch, unsmoothed | −15° | Straight | +15° | Change in mean across directions |
|---|---:|---:|---:|---:|
| UNC | −6.7% | −10.6% | +5.6% | −5.2% |
| Halle, half occupied | +15.4% | +19.3% | +8.2% | +14.5% |
| Halle, three eighths | +9.4% | +7.0% | +9.1% | +8.5% |
| Halle, five eighths | +11.4% | +10.9% | −11.9% | +2.9% |
| Halle, half occupied, 4 mm higher | +8.4% | +13.1% | +11.3% | +10.9% |

Each entry compares the projected shape with its own original. The last column compares means of the strains before converting to percentages. Angles follow scan columns. No anatomical left or right correspondence is assumed.

On the main Halle strip **every one of nine central comparisons raised this statistic by over 7%**, including the two [smoother contact profiles](BROWPAD.md). No common weighting of these cases can recover a benefit. The stricter five-eighths threshold gives a different answer at +15° for all three profiles. Giving those impacts greater weight could matter there.

## Follow the same bone

Each threshold changes the mesh and can move the rear surface being sampled. At the original height, 25 of the 32 rear elements occupied the same coordinates on all three reconstructions. I reran the central contacts and followed just those 25 elements. This keeps the measurement locations fixed across thresholds while letting the rest of the structure and contact change.

| Five-eighths threshold, no smoothing | Mean of 25 peaks | 95th percentile | Largest peak |
|---|---:|---:|---:|
| −15° | +4.1% | +10.0% | −6.4% |
| Straight | +2.4% | +9.7% | −9.9% |
| +15° | −5.4% | −10.8% | −6.5% |

The largest peak fell in all nine strict-threshold cases, while the mean and 95th percentile rose in six. At +15° with no smoothing, the matched 95th percentile rose 9.6% at three eighths and 1.5% at one half before falling 10.8% at five eighths. Changing which rear elements were measured cannot by itself explain the switch. Peak times and the location of the largest peak can differ between runs.

The lateral comparison also changed. The maximum front tensile strain rose in 17 of 18 UNC comparisons and nine of 18 on the main Halle strip. Counting settings measures sensitivity to our choices. It gives no estimate of the frequency of these impacts in life.

## Limits and replay

I used the [previous Halle alignment](HALLEFRONT.md) and retained the largest face-connected component of a 77 × 56 × 8 crop of 1 × 1 × 2 mm bricks. Each threshold is the minimum occupied fraction among 1,024 fine voxels. Registration is approximate. Segmentation, specimen preparation, strip placement, cavities and geometry all differ between scans. The free strip lacks whole-skull support, skin, fracture and a realistic striking object. Two scans cannot establish a relationship between morphology and social behaviour.

Run `sh replay_browsecond.sh` here on Linux with curl, uv and Lean 4.36.0. An optional first argument accepts the segmented Halle NRRD path. The [runner](replay_browsecond.sh) verifies its hash and uses the prior [UNC results](browangle.txt). [270 Halle runs](browsecond.txt) · [solver grid](browsecond.py) · [comparison](browcompare.py) · [summary](browcompare.txt) · [54 matched reruns](browmatched.py) · [matched output](browmatched.txt). Halving the time step changed each reported strain statistic by under 0.1% on the two main strips. The other reconstructions use the finer step only.

[Tests](test_browsecond.py) check the comparison inputs, time steps and recovery of the original 32-element readings during the matched runs. [Lean](BrowSecond.lean) checks the rounded main Halle pairs and proves the 7% bound carries through common nonnegative integer weights. The mechanical outputs are numerical.
