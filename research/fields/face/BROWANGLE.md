# Does a projecting brow help when the blow comes from the side?

> **Working simulation · open for review.** AI-assisted comparison of 108 runs on a single CT-derived strip. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20impact%20direction). Comparable measurements on other skulls and observations of contact directions would help most.

[A second skull](BROWSECOND.md) reverses the central straight-impact result and separates changes in peak strain from changes across the patch.

**Tilting the impact by 15 degrees can reverse the apparent benefit of a more projecting brow.** At the centre of the original stepped contour, projection lowered rear tensile strain by 10.6% with a straight impact. Tilt one way and it still lowered strain by 6.7%. Tilt the other way and it raised strain by 5.6%.

This matters for [Carrier and Morgan’s fighting hypothesis](https://doi.org/10.1111/brv.12112). Two groups could experience equally frequent facial impacts yet expose the same geometry to different demands. To judge a protective advantage we need to know where contact occurred, from which direction, and which tissues were at risk. The shape by itself cannot establish a history of fighting.

## Where the result travels

I compared the [original and projecting shapes](BROWPROJECT.md) with the same 45 candidate contact points at each site. A positive angle tips the inward direction toward increasing scan columns. The statistic is the 95th percentile across 32 rear elements of each element's peak tensile strain. Each entry is the change relative to the original shape under the same conditions. Negative values favour projection on this measure.

| Central contact smoothing width | −15° | Straight | +15° |
|---|---:|---:|---:|
| 0 | −6.7% | −10.6% | +5.6% |
| 1 | +4.1% | +6.4% | +17.9% |
| 2 | +16.4% | +14.2% | +9.8% |

At both [smoothing widths above zero](BROWPAD.md), every direction tested favoured the original shape. Smoothing changes only the initial gaps. It is a sensitivity check on the contact surface, with no measured skin properties.

At the two lateral sites, projection **lowered peak force in all 18 comparisons but raised the largest front tensile strain in 17**. The exception was column 51 at −15° without smoothing, where force fell 25.9% and the front maximum fell 1.6%. At the same column and width, a straight blow lowered force 4.7% while raising that maximum 44.4%. This front statistic concerns a single extreme element. It may be especially sensitive to the mesh.

## Why the mix of contacts matters

Consider only the two tilted directions at the centre without smoothing. Projection changes the rear strain statistic by −0.00095834 and +0.00058397 respectively. Weighting those absolute differences equally still favours projection. If the positive tilt accounts for more than about 62.1% of these contacts, the average favours the original shape. Averaging percentage changes would give a different crossover because the two baseline strains differ.

This example assigns equal importance to each unit of strain. It supplies neither an injury threshold nor a frequency estimate for fights. [Primate contact records](../ecology/PANCONTACT.md) do not provide these angles. A ritual contest and an ambush could differ in the opportunity to turn the head, even if both involved a blow. Evidence about those circumstances would change how we combined the runs.

## What moved and what stayed fixed?

The free elastic strip comes from the [UNC scan at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. The modified strip moves forward by up to three model units with equal element volumes. I tilted the moving plane and its velocity together, keeping speed fixed. Each spring acts along the unit normal. Initial gaps and subsequent displacements are projected onto that same normal. Springs can disengage. The candidate patch stays fixed on the bone, so the model omits sliding to another patch, friction, contact outside the patch, fracture and whole-head support. The plane represents no specific weapon.

The [solver](browproject.py) checks momentum in three dimensions. A symmetric rectangular block gave matching results at opposite tilts. All 36 straight runs reproduced the earlier output to printed precision. Halving the time step from 0.1 to 0.05 changed every reported strain statistic by less than 0.1%. This checks time resolution only. The table uses the finer step.

## Reproduce

Run `sh replay_browangle.sh` here on Linux with curl, uv and Lean 4.36.0. The [replay](replay_browangle.sh) uses four worker processes by default, configurable via `BROW_JOBS`. [Angle grid](browangle.py) · [all runs](browangle.txt) · [tests](test_browangle.py) · [Lean](BrowAngle.lean). Lean verifies the change in sign between 62 and 63 positive tilts per hundred given the printed strain differences with rounding allowance. The mechanics are numerical.
