# Can the rules of a contest change what a brow does?

> **Working simulation · open for review.** AI-assisted sensitivity analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20posture).

A community can reward skill in public bouts while using quite different weapons in war. Even at a fixed number of bouts, a convention about stance could change the loads people experience. The [historical record of organised bouts](BOUTS.md) gives us reason to separate those activities. It supplies no distribution of head angles for early humans.

I kept the same simulated brow change and the same 252 paths relative to each eye. **Six degrees of initial head tilt reversed the average effect on rotation in one reconstruction. In the other, the effect shrank and kept its sign.** Both retained some local shielding. The comparison matters for interpreting a skull because the anatomy, the way people use it and the value of the outcome can vary together.

## What changed when the head moved?

The [earlier simulation](RECOIL.md) placed the head's centre of mass ten units below the eye in its reference case. Here the centre starts twelve units above and 85 behind the eye centre. Positive angles bring the upper face forward. Relief is the percentage decrease in the sum of peak eye spring compressions. Spin change is the mean paired change in peak absolute pitch speed times the radius of gyration, across **all** paths, in model units. Positive means faster.

| Initial angle | Atlas relief | Atlas spin change | CT relief | CT spin change |
|---:|---:|---:|---:|---:|
| −12° | 0.54% | +0.003951 | 0.002% | +0.000026 |
| −6° | 2.03% | +0.005877 | 0.20% | −0.001565 |
| 0° | 2.38% | −0.002090 | 1.11% | −0.007387 |
| +6° | 3.04% | −0.012257 | 2.65% | −0.012399 |
| +12° | 3.37% | −0.007394 | 4.53% | −0.012834 |

Suppose only level and −6° occur, with equal weighting of paths within each pose. On the atlas the rounded average spin change becomes positive once the tilted share exceeds 2090/7967, about 26%. On the CT it stays negative throughout. This is an illustration of sensitivity to the mix of encounters. The two surfaces differ in reconstruction and registration as well as shape. Neither represents a population.

The set of paths that benefits also changes. Of 42 atlas paths with less eye compression at level and 38 at −6°, only 20 improved in both poses. Eight of those 20 went from faster rotation at level to slower at −6°, **opposite** the direction suggested by the overall means. On the CT all 25 paths with local relief at −6° also improved at level, with slower rotation at both. A count restricted to successful shielding can give a misleading view of the whole event.

## How plausible is the reference pose?

* [Head measurements, Tables 13–14](https://www.researchgate.net/publication/24413682_Physical_properties_of_the_human_head_Mass_center_of_gravity_and_moment_of_inertia) put the average centre of mass in a series of 21 heads 31.3 mm above the Frankfort plane, with heights from 21.8 to 43.4 mm. I used 72 model units for the radius of gyration, guided by the reported mean principal radius of 7.18 cm.
* [Dry skull measurements, Table IV](https://www.scielo.cl/scielo.php?pid=S0717-95022025000300843&script=sci_arttext) put mean orbital heights near 35 mm. A [CT study of eye placement](https://link.springer.com/article/10.1007/s00414-026-03768-3) locates the anterior eye landmark about 1.3 mm above the orbital midpoint in its results. Taking the lower margin as zero gives roughly 19 mm, hence a difference around 12 mm. I used the relative position in the results because the article gives different absolute distances in the abstract and body.
* This assumes comparable landmarks, a level gaze and roughly one model unit per millimetre. The three series are separate. The anterior eye landmark can differ in height from the globe centre. Neither surface has measured mass properties or a verified alignment to that plane. I varied the starting height above the eye from 5 to 20 and the assumed depth from 70 to 100 at the extreme angles. These are scenarios. At level with the centre only five units above the eye the 42 improved atlas paths split evenly between faster and slower rotation.

## What the simulation holds fixed

The [original brow selection](CONTACTMAP.md) stays fixed on each head. I rotated the edited and unedited spring locations around the spherical eye centre, recomputed first contact and projected the centre of mass into the same frame. For starting height H, depth L and angle a, the eye lever is −H cos(a) − L sin(a). Mass ratio stays at two and incident speed at four. Each original surface sample keeps its spring weight. The rotated front surface can have gaps or overlapping projections. It cannot reveal hidden bone. The subsequent [recoil calculation](recoil.cpp) freezes these levers and uses small angles during the pulse. Additional rotations stayed below 0.067 radians.

The model omits neck response, tissue injury, failure of bone and active defence. There is no measured relationship here between spring compression, rotation, survival or reproductive success. A history of selection for facial protection would also need evidence about exposure across the life course, inherited shape variation and the costs of other uses of the same anatomy. Economic specialisation could raise the value of preserving sight even as the frequency of fighting fell.

## Reproduce

Follow the [atlas instructions](ATLAS.md#replay) and run `sh replay_pitch.sh /tmp/bp3d.zip` here with Linux, g++, curl, uv and Lean 4.36.0 via elan. [Runner](replay_pitch.sh) · [geometry](pitch.py) · [tests](test_pitch.py) · [aggregate results](pitch.txt) · [Lean](Pitch.lean).

Counts use a 0.0001 threshold in each outcome. Halving the time step from 0.004 to 0.002 in all ten reference cases changed no count flags and moved summed relief by less than 0.0001. Tests check rotation, the lever sign and agreement with the old frontal geometry on a synthetic surface. Lean checks the mixture arithmetic for the rounded inputs only.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Only aggregate simulations and code are distributed.
