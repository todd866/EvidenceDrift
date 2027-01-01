# Does a projecting brow still help when the contact surface is smoother?

> **Working simulation · open for review.** AI-assisted sensitivity check on one CT strip. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20contact%20contour).

[Oblique impacts](BROWANGLE.md) reverse the central result even without smoothing at one of two tested tilts.

**The apparent central benefit reverses.** In the [original experiment](BROWPROJECT.md), moving the middle of the brow forward reduced a measure of stretching at the back of the bone. Change only how far each spring travels before it starts to push and the original shape can do better.

## What moved the comparison?

Here are the central results at the finer time step. Each number measures the 95th percentile across 32 rear elements of the largest tensile strain each experienced over time.

| Smoothing width | Original | Projecting | Change with projection | Most springs engaged at once, original → projecting |
|---:|---:|---:|---:|---:|
| 0 | 0.017276 | 0.015446 | −10.6% | 15 → 15 |
| 1 | 0.014190 | 0.015103 | +6.4% | 15 → 15 |
| 2 | 0.011266 | 0.012866 | +14.2% | 14 → 12 |

Smoothing lowered the rear strain measure in **both** shapes. At width two the drop was 35% in the original and 17% in the projecting shape. Counting springs misses the reversal at width one. The largest single rear reading also changes from favouring projection to favouring the original at width one.

## Where the comparison held up

At both lateral sites projection raised the maximum front tensile strain at every width, even as peak total force fell. A single extreme value and the wider patch can tell different stories.

| Column | Width | Peak force | Front maximum | Front 95th percentile |
|---:|---:|---:|---:|---:|
| 26 | 0 | −24.2% | +30.5% | −5.0% |
| 26 | 1 | −17.4% | +14.3% | +4.2% |
| 26 | 2 | −15.1% | +5.7% | +3.3% |
| 51 | 0 | −4.7% | +44.4% | +3.3% |
| 51 | 1 | −11.2% | +40.2% | −2.9% |
| 51 | 2 | −13.8% | +42.2% | −0.4% |

## What should carry into a primate comparison?

A scan can give a stepped outline. I averaged the initial depths over the full 78 by 9 front grid using a Gaussian with standard deviation zero, one or two model units and reflected boundaries. Grid spacing is one across and two vertically. Each flat impact starts at first touch on that contour. Bone coordinates for stiffness, mass and strain stay unchanged within each shape. The 45 springs still act independently. This tests uncertainty about the contact surface. It supplies no calibrated tissue thickness or mechanical model of skin.

A comparison across skulls should vary contact assumptions within each skull before ranking geometries. Even a reliable ranking would need observations of where and how animals are struck. [Primate conflict records](../ecology/PANCONTACT.md) combine very different kinds of contact, including wrestling. They cannot supply those weights. These simulations establish neither injury risk nor an evolutionary function.

## Reproduce

Run `sh replay_browpad.sh` here with curl, uv and Lean 4.36.0. The [replay](replay_browpad.sh) uses the [same solver](browproject.py) and [UNC scan at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. [Code](browpad.py) and [36 runs](browpad.txt) cover shifts zero and three, sites 26, 38 and 51, three widths and two steps. The largest relative change in any reported strain statistic on halving the step from 0.1 to 0.05 was below 0.1%. Mesh resolution remains unchecked.

[Tests](test_browpad.py) check filter scale, baseline reproduction, energy and directions of change. [Lean](BrowPad.lean) checks an integer bound at fixed motion. If a depth and the minimum depth each move by at most one unit, spring compression can change by two units after resetting first touch. It gives no bound on strain after the trajectories diverge.
