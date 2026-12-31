# Can the brow intercept a horizontal blow?

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Off-centre%20contact). One CT, hypothetical eyes, rigid contact.

[What happens when the contact surface compresses?](COMPLIANT.md)

**Yes, when the path passes high enough.** Our [first experiment](RIM.md) aimed every probe through the eye centre. On that grid only approaches from above gained bone-first contact from a more prominent upper rim. Allowing parallel paths that miss the centre changes the interpretation. Even a horizontal blow can reach bone first after the rim moves forward.

## Same direction, different height

For each straight frontal path, I compared the scanned skull with the same skull after projecting the upper orbital rim forward by up to four grid units. The last column counts changes from eye first or simultaneous contact to bone first. Each row has 486 comparisons, including three lateral offsets.

| Height above eye centre | Bone first originally | Bone first after projection | Newly bone first |
|---:|---:|---:|---:|
| −12 | 441 | 441 | 0 |
| −8 | 404 | 404 | 0 |
| −4 | 357 | 357 | 0 |
| 0 | 339 | 339 | 0 |
| 4 | 330 | 339 | 9 |
| 8 | 321 | 360 | 39 |
| 12 | 336 | 395 | 59 |

There were 107 changes in 3,402 straight comparisons. In 42, the eye led by more than one unit before projection and bone led by more than one afterwards. Of the 107 changes, 75 involved probe radius 20, 32 involved radius 35 and none involved radius 60. The largest probe already met bone first in 1,125 of 1,134 comparisons. The two sides of the same skull yielded 72 and 35 changes. These are counts on a chosen grid, with no known frequencies in fights or falls.

## A deeper eye can give the same result

I also kept each probe on the exact same line and moved the model eye back four units with the original skull. For straight paths this covered all 107 gains and another 235. This overlap follows from the geometry. Moving a bone point along the path leaves its distance from the line unchanged, so the first bone contact can advance at most four units. Moving the eye back delays eye contact by exactly four. [Lean](Offset.lean) checks the finite maximum bound for integer contact coordinates. The script checks the inequalities on the floating-point grid.

Angled paths break that equivalence. A small motion across the path can bring a point close enough to meet a curved surface much earlier. Across all 30,618 paths, projection gained 1,751 bone-first contacts. In 191 the deeper eye failed to do so. In 157 of those 191, projection increased clearance by more than four units. In 180, eye recession gained less than four. Both occurred in 146. No physical point moved more than four units.

## What does a fight record tell us?

A [boxing and mixed martial arts study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8664317/) recorded 896 video-verified impacts. Its front zone spans 90 degrees of azimuth. The location vector runs from the head's centre of gravity to the estimated impact location. That classification cannot recover the incoming path relative to the eye. A high straight punch and a descending punch could both register as frontal. Assigning the study's frontal frequency to our centred paths would erase the distinction that changed the result.

For reconstructing past violence, the most informative comparison would measure the path relative to the moving skull, the eye's position and deformation during contact. A fall against a rounded object could exploit the same geometry. The [hospital data](ORBITAL.md) establish neither protection from injury nor a selection coefficient. These results leave the frequency of fighting in coastal and inland populations open.

## Calculation

The [script](offset.py) imports the [CT reader and bone contact calculation](rim.py). It repeats the earlier 1,458 configurations at each of 21 offsets. In the plane orthogonal to the outward path direction d, right is the normalized vector (1, sx, 0) and up is right crossed with d. Positive height points toward the forehead for a straight frontal path. The path origin O is the original eye centre plus a lateral offset of −8, 0 or 8 and the listed height along these axes. The probe approaches from positive infinity along this line.

For eye centre C, set a = (C − O) · d and b² = ‖C − O‖² − a². First eye contact occurs at a + √((probe radius + eye radius)² − b²). All lines intersect the enlarged eye sphere for both eye positions. Clearance is first bone coordinate minus first eye coordinate. Only a strictly positive value counts as bone first. No tissue compliance, velocity, force or injury response is modelled.

[Aggregate output](offset.txt) lists straight paths before oblique paths in the two strict-margin checks. Reproduce in this directory with network access to the [source archive](https://graphics.stanford.edu/data/voldata/).

```sh
OPENBLAS_NUM_THREADS=1 uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python offset.py > offset.tmp
diff -u offset.txt offset.tmp
lean +leanprover/lean4:v4.36.0 Offset.lean
```
