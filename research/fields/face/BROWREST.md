# Does a projecting brow still help when the surrounding bone resists motion?

> **Working simulation · open for review.** AI-assisted comparison of two CT-derived strips. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20supports). Measurements of how the surrounding skull moves during contact would help constrain the model.

[A connected skull model](BROWWIDE.md) lets the surrounding bone move and measures where the strip result reverses.

**Changing which edges held the bone reversed the apparent benefit on both scans.** With strong springs on the ends, projection reduced rear tensile strain by 7% on the UNC strip and raised it by 6% on Halle. Moving that same total support stiffness to the upper and lower edges gave a 26% increase on UNC and a 3% decrease on Halle.

This is a sensitivity test for the idea that a brow ridge can [protect the face during fighting](https://doi.org/10.1111/brv.12112). The two strips differ in geometry. The springs stand in for missing structures. They do not measure how either skull would actually respond.

## What changed when I waited longer?

The [earlier comparison](BROWSECOND.md) ended at 200 model time units. I ran the new support grid to 200, then repeated it to 400. Each of the 80 rear percentile readings at 200 matched its shorter run to eight decimal places. Each entry below gives the percentage change in the rear strain statistic with projection relative to the original shape. Lower values favour projection on this measure.

| Support | UNC at 200 | UNC at 400 | Halle at 200 | Halle at 400 |
|---|---:|---:|---:|---:|
| Free | −10.6% | −11.5% | +19.3% | +13.1% |
| Ends, 800 | −12.0% | −7.0% | +3.8% | +5.9% |
| Upper and lower rims, 800 | +7.8% | +25.9% | +9.1% | −3.1% |
| Full frame, 800 | +2.7% | +26.8% | +9.0% | −8.0% |

![Changes in cumulative rear strain every 50 model units for both strips. Green negative values favour projection and rust positive values favour the original.](restmap.svg)

Three of 20 comparisons switched sign between 200 and 400. In nine comparisons at least one shape first attained 99% of its final statistic after 350. Even 400 is an observation window. With no damping, waves keep reflecting from the cut surfaces. Late reversals might disappear in a whole skull with energy loss.

## Which shape reaches a given strain first?

Take the UNC strip with rim stiffness 800. Each of the 32 rear elements keeps its highest tensile strain so far. The statistic is the 95th percentile of those 32 cumulative peaks. Both curves can only rise or stay level, yet their order changes three times across these four observations.

| Time | Original | Projected | Illustrative cutoff | Only shape to reach cutoff by then |
|---:|---:|---:|---:|---|
| 150 | 0.002111 | 0.001949 | 0.00200 | Original |
| 200 | 0.003228 | 0.003481 | 0.00335 | Projected |
| 250 | 0.005355 | 0.004974 | 0.00515 | Original |
| 350 | 0.005420 | 0.006206 | 0.00600 | Projected |

The ordering holds at both time steps. I chose these cutoffs after seeing the curves to illustrate the reversals. None is a measured threshold for injury. The statistic combines peaks that may have occurred at different times. [Simultaneous strain clusters](BROWPATCH.md) ask a separate question.

## What a force measurement could miss

On UNC at stiffness 800, the impactor's peak force fell by 4.8% with end support and 4.2% with rim support. The rear changes had opposite signs. On Halle with rim stiffness 800, the rear percentile fell 3.1% while the largest individual rear peak rose 4.0%. Which feature predicts damage is consequential.

A [whole-head validation study, section 2.4.4](https://doi.org/10.3389/fbioe.2022.831595) compared simulated and measured contact force against deflection at several skull locations. That is a useful independent check for a future whole-skull version. For this question we also need the local strain history and the location and time of damage. A similar peak force can accompany different internal loading.

## Model and boundaries

I used the [UNC CT](https://graphics.stanford.edu/data/voldata/) courtesy of North Carolina Memorial Hospital and Thomas Kirchner’s [Halle micro-CT](https://zenodo.org/records/6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [reconstruction](BROWSECOND.md) uses the half-occupied Halle mask at level 52. Both scans receive the same [volume-preserving shear](BROWPROJECT.md) with a maximum forward shift of three model units. A flat impactor of mass 250 approaches the centre along the scan depth axis. Its 45 contact springs have combined stiffness 8 and can push only.

I compared free motion with springs to ground on the two lateral ends, on the top and bottom rims, or on their union. An edge node in the union counts once. Springs act in all three directions around each shape's unloaded position. Total stiffness per direction is 8, 80 or 800 divided equally among selected nodes. These values span one to a hundred times the contact stiffness. They have no anatomical calibration. Changing edges changes both the number of nodes and stiffness at each node. A stationary support omits motion and inertia of the remaining skull.

Both shapes, ten support settings, two scans and two time steps give 80 extended runs. Halving the time step from 0.1 to 0.05 changed the reported rear percentage differences by under 0.24 percentage points across the eight windows. The solver checks impulse balance including the supports. The largest absolute energy discrepancy relative to unit normalized input was below 0.000018. These checks cover integration and bookkeeping. Mesh resolution, material variation, tissue damage and anatomical correspondence remain open.

## Reproduce

Run `sh replay_browrest.sh` here with curl, uv and elan on Linux. An optional argument supplies the archived Halle segmentation. The UNC archive is fetched separately. Both inputs are hash checked. [Replay](replay_browrest.sh) regenerates the [runs](browrest.txt), [paired changes](restsummary.txt) and [chart](restmap.py) from the [experiment](browrest.py) and [solver](browproject.py). [Tests](test_browrest.py) check symmetry, earlier free results, cutoff order and both time steps. [Lean](BrowRest.lean) checks the selected switches exceed 7% allowing one last printed unit of error, and proves the crossing implication for a monotone comparison curve.
