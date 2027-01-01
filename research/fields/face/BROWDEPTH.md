# Does a deeper brow contain more bone?

> **Working analysis · open for review.** AI-assisted reanalysis of published CT correlations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20depth). A correlation table computed on the same scans throughout would resolve the main uncertainty.

Imagine two people with the same depth through the forehead between their eyes. A larger air space along that line leaves less room for bone. Now compare two people with the same air depth. One could have more bone there and a sinus that extends farther sideways. **The two comparisons can give opposite answers about whether a larger sinus goes with more bone.**

This matters for a history in which people economised on skeletal mass while retaining protection around the eyes. A long cross section can accommodate both air and bone. Whether the extra bone lies in the front wall, behind the cavity or elsewhere matters for [how the wall bends](WALLBRACE.md). A [projecting arch over an eye](BROW.md) is another measurement again.

## What was measured together?

[Sardi and colleagues (2018)](https://pubmed.ncbi.nlm.nih.gov/29603333/) studied 149 CT reconstructions from Argentina spanning ages 0–31. [Tables 1, 6 and 7](https://www.academia.edu/36563798/Frontal_sinus_ontogeny_and_covariation_with_bone_structures_in_a_modern_human_population) distinguish four quantities. I use shorter labels here.

* G is total depth from the glabella between the eyes to the foramen cecum inside the skull.
* A is the depth of the air space along that line.
* B is the remaining thickness, calculated as G minus A. It includes more than the anterior wall.
* V is the cube root of the volume of the whole frontal sinus, following the methods.

G uses an internal landmark. The study leaves open how well an external profile alone predicts these depths. The [fossil comparison](PNEUMA.md) addresses that question with much smaller numbers.

## Changing the comparison

The first two columns below are reported correlations with V. I calculated the next two by removing the linear association with the air depth A from both variables, in addition to the adjustments in each row.

| Adjustment | Total G | Bone B | Total given A | Bone given A |
|---|---:|---:|---:|---:|
| None | +0.422 | −0.319 | +0.289 | +0.214 |
| Age | +0.342 | −0.392 | +0.203 | +0.147 |
| Age and vault thickness | +0.295 | −0.355 | +0.181 | +0.174 |

For the last cell, the numerator of the partial correlation is −0.355 − 0.652 × (−0.691), which is positive. Divide by the square root of (1 − 0.652²)(1 − 0.691²). Holding total depth G constant instead gives about **−0.625** for bone and **+0.625** for air. Opposite signs at fixed total depth follow from subtraction. They add no independent evidence for a biological tradeoff.

These are calculations on published entries. They cannot establish that increasing sinus size causes bone loss, that the positive values differ from zero in the population, or that individual development follows the pattern across ages.

## A check the table fails under a shared sample

The last two columns should agree exactly if the measurements come from the same scans with the same linear adjustment. Once A has been accounted for, subtracting A from G leaves the same residual. Even allowing every input to move by half a last digit, the two ranges stay separate in every row.

A second check uses only the three depths. If B = G − A holds on common observations, the three columns are linearly dependent even after removing the same age and vault effects. Their correlation matrix must have determinant zero. For correlations x, y and z between the three pairs, the determinant is 1 − x² − y² − z² + 2xyz. Two signs are positive and one negative, so increasing all three magnitudes gives the smallest determinant within a rounding interval.

| Adjustment | Determinant | Minimum allowing rounding | Smallest maximum change to reach zero |
|---|---:|---:|---:|
| None | 0.05064 | 0.04853 | 0.01179 |
| Age | 0.05473 | 0.05264 | 0.01288 |
| Age and vault thickness | 0.00962 | 0.00750 | 0.00226 |

The last column describes distance to a singular three-depth matrix. It gives no preferred correction to any entry. Table 7 gives a concrete reason to check missing measurements. In that adult comparison, total depth has 74 observations and air and bone depths each have 66. Table 7 uses a separate grouping and cannot tell us the exact overlap in Table 6. The [second hosted text](https://www.academia.edu/102120540/Frontal_sinus_ontogeny_and_covariation_with_bone_structures_in_a_modern_human_population) shares the source and the awkward rendering of minus signs. I read entries such as 20.319 as −0.319. Pairwise inclusion, preprocessing or transcription could explain the discrepancy.

I would keep the sign change as a reason to request the common-sample calculation. For the [impact question](SINUSLOAD.md), the next useful pairing is external projection with separate front and back wall measurements at the same locations. A population could retain the outline while changing the allocation of bone underneath it.

## Reproduce

Run `sh replay_browdepth.sh` here with Python 3 and Lean 4.36.0 via elan. The [script](browdepth.py) starts from signed thousandths transcribed from Table 6. [Results](browdepth.txt) include rounding sensitivity and millionth-wide brackets. [Tests](test_browdepth.py) check all rounding corners and a compatible example. [Lean](BrowDepth.lean) checks the residual identity for scaled integer values given additive fits that include A, and the positive numerator under rounding. Neither verifies the transcription or the study's missingness pattern.
