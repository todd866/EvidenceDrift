# What happens to the rest of the head when the brow takes a blow?

[Follow-up on posture and the location of the centre of mass](PITCH.md)

[Where the brow carries the load](CONTACTMAP.md) · [Who was expected to fight?](BOUTS.md)

> **Working simulation · open for review.** AI-assisted comparison of two reconstructed surfaces under assumed loads. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20recoil). All magnitudes are in model units. Neither head has a measured centre of mass in this analysis.

Imagine two members of a boat crew who take part in the same public contests. A blow caught above the eye may leave more room around the eye itself. It also pushes on the head at a different height. Whether that makes the head turn faster depends on where the load passes relative to the centre of mass.

**Allowing recoil preserved the small local benefit of extra brow projection on both surfaces. Moving the assumed centre of mass reversed the typical change in rotation.** That makes me less willing to call a projecting brow head armour on the evidence of eye clearance alone.

## Keep the brow fixed between experiments

I used the [same edits](CONTACTMAP.md) selected on horizontal and vertical pairs of rounded contacts. A fifth of the candidate area above each eye advanced one unit, sharing fractional advances at tied scores. The test set contains 252 paths on each surface, with two rounded contacts arranged diagonally and moving straight toward the face. The simulated head could now move backwards and nod. I kept the original brow selection when I changed the dynamics.

At the same incoming speed, here is the sum of peak eye compressions across all paths before the edit, followed by the reduction after the edit. The freely moving model has twice the mass of the approaching object and its centre of mass lies ten units below the eye axis.

| Motion allowed | Atlas before | Atlas reduction | CT before | CT reduction |
|---|---:|---:|---:|---:|
| Fixed | 480.51 | 10.67 | 556.38 | 6.35 |
| Backwards only | 385.65 | 9.22 | 445.75 | 4.99 |
| Backwards and pitch | 383.47 | 9.22 | 443.51 | 4.99 |

Allowing translation changes the energy available for deformation. With a head twice the incoming mass, one third of the original kinetic energy remains in motion of the combined centre of mass. Raising the incoming speed by a factor of √1.5 restores the original energy available for relative motion. With pitch also allowed, the reductions then return to 10.66 and 6.34. Much of the difference from the fixed simulation comes from that energy accounting.

## The same eye result can accompany opposite rotation results

At the reference setting with pitch, the edit reduced peak eye compression on 42 atlas paths and 43 CT paths by more than 0.0001. No path had an increase above that tolerance. Among those improved paths, total peak contact force rose on 24 and 43 respectively. Peak absolute pitch speed rose on all 42 and all 43. **None of those paths showed an increase in total forward impulse above the same numerical tolerance.** A higher maximum force need not mean a larger integral of force over the encounter.

I moved the centre of mass vertically, keeping the radius of gyration fixed. Each cell below counts paths with higher peak pitch speed among those with lower eye compression. The last columns give the median paired change in peak pitch speed multiplied by the radius of gyration. The comparison set can change between rows.

| Centre relative to eye | Atlas | CT | Atlas median change | CT median change |
|---|---:|---:|---:|---:|
| 20 below | 42/42 | 42/42 | +0.072 | +0.038 |
| 10 below | 42/42 | 43/43 | +0.084 | +0.044 |
| Level | 41/42 | 43/44 | +0.085 | +0.047 |
| 5 above | 21/42 | 7/44 | +0.001 | −0.029 |
| 10 above | 16/42 | 0/44 | −0.018 | −0.048 |
| 20 above | 5/42 | 0/43 | −0.080 | −0.044 |

These are deliberately varied lever arms. They do not estimate the distribution of head mass in any population. At ten units above the eye, total relief is still 9.11 and 4.90. A change that makes little difference to the eye can dominate the interpretation of what happens elsewhere.

## What this means for an evolutionary history

[Experiments with Olympic boxers and a dummy](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037/) measured translation and rotation after impacts to the jaw. They motivate tracking both motions. They do not calibrate a brow impact. The history we want would also distinguish someone hit while grappling, someone expecting a ceremonial bout and someone surprised by a fall on rocks. Posture, restraint, contact direction and the opportunity to anticipate the encounter could all change together with the social rules.

A community that relies on skilled navigators might give injured people other ways to work, limit particular blows, or reward a display that ends before a knockdown. These possibilities change the long-term consequences of the same injury. Even a demonstrated advantage in preserving vision would leave open how often it mattered, whether other injuries offset it, and whether it influenced reproduction. I would give the greatest weight here to **local shielding as a plausible benefit with unresolved costs elsewhere**. Fighting, falls, growth and signalling remain viable parts of the wider history.

## Mechanics and checks

The incoming mass is one, its speed four and the eye spring stiffness one. Each bone spring has stiffness equal to sampled area divided by 100. Let x be relative forward travel, s be pitch angle times radius of gyration R = 55, and a be the height of a cell above the head centre of mass divided by R. With initial gap g, compression is max(0, x − g − a s). The eye uses gap zero and its own lever. For head mass M and spring forces F, the accelerations are

* x″ = −(1 + 1/M) ΣF
* s″ = Σ(a F)/M

The solver advances from first contact until separation. It checks that 1 + 1/M exceeds the largest squared scaled lever divided by M. This makes every local closing speed nonincreasing because even the most adverse product of two levers cannot offset the translational term. The solver stops only after all forces vanish and all points are separating. It holds the contact grid and lever arms fixed in a small-angle approximation. The largest simulated angle through separation was below 0.08 radians. This does not establish accuracy on steep or moving surfaces. There is no yaw, neck, soft tissue over the bone, fracture, damping or friction. Neither speed nor impulse is an injury score.

The fixed and translation-only peaks agree with independent energy solutions within 0.00005. The maximum relative energy drift stayed below 0.00002. Halving the time step from 0.004 to 0.002 in the reference pitch runs preserved every reported sign classification at 0.0001. At 0.001 one atlas path moved across the eye cutoff, changing 42 to 41. The fixed CT count here is 50 at 0.0001. The earlier static note counted 51 at 0.0000001. Tolerances resolve numerical differences only.

## Reproduce

Follow the [atlas download instructions](ATLAS.md#replay) and run `sh replay_recoil.sh /tmp/bp3d.zip` here on Linux with g++, curl, uv and Lean 4.36.0 via elan. [Runner](replay_recoil.sh) · [simulation design](recoil.py) · [C++ solver](recoil.cpp) · [aggregate results](recoil.txt) · [tests](test_recoil.py) · [Lean](Recoil.lean). Tests include a single-spring solution, reflection and a separate adaptive integration. Lean checks the fixed-force torque shift and a momentum identity. It does not validate biological assumptions or the numerical trajectory.

In the output, the first count block uses 0.0001 and the second 0.001. Light and heavy use mass ratios one and four. Lever values are positive when the eye lies above the centre of mass. Spin denotes R times peak absolute pitch speed. The matched run restores relative kinetic energy.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Only aggregate simulations and code are distributed.
