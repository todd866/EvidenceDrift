# Can the brow intercept contact before it reaches the eye?

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Orbital%20clearance). This is a geometric comparison using one skull and hypothetical eye positions.

**Yes, in some configurations.** I projected the upper rim of each eye socket forward by up to four grid units. In 75 of 1,458 paired comparisons the skull then contacted a rigid rounded surface before a model eye where previously it had not. All 75 involved a surface approaching from above. No straight-on comparison changed order. These counts describe the simulation grid. They cannot estimate a percentage of injuries prevented.

**Update.** All paths here pass through the eye centre. [Shifting the paths upward](OFFSET.md) also produced gains for straight horizontal approaches.

[Assault versus falls in orbital fracture series](ORBITAL.md)

## A mechanical prediction of the fighting hypothesis

A projecting brow could protect vision by intercepting contact. This is a distinct mechanism from strengthening the bone itself. A rigid object can hit the brow first and still deform around it. The [sports impact experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC1771996/) shows this problem even with balls much larger than the eye socket. [Orbital fracture experiments](https://pubmed.ncbi.nlm.nih.gov/12706141/) also distinguish loading through the eye from force transmitted by the rim. They involve the orbital floor and cannot establish how a larger upper rim changes injury risk.

The outcome here is the distance along a prescribed approach between first contact with a sampled bone point and first contact with the eye sphere. Positive values mean bone first. The object would need to continue or deform to reach the eye. Negative values mean eye first. Zero is treated as simultaneous.

| Approach | Comparisons | Bone first, scanned shape | Bone first, projected rim | Increased clearance |
|---|---:|---:|---:|---:|
| From above | 486 | 267 | 342 | 246 |
| Level, including oblique | 486 | 292 | 292 | 27 |
| From below | 486 | 435 | 435 | 0 |

Clearance increased in 273 comparisons overall. Often the bone already intercepted contact or the increase was insufficient to change order. The straight-on subset had 105 bone-first outcomes in 162 comparisons for every projection tested. On that path a projecting nose or other fixed point may already reach the object earlier than either brow shape.

Requiring a margin greater than two, four or six units instead of zero leaves 74, 54 or 24 newly qualifying configurations. These are sensitivity thresholds. I have no conversion from clearance to injury probability.

## Is extra brow the only way to get this effect?

At the middle assumed eye position, 148 of 486 comparisons lacked strictly positive clearance. Projecting the rim changed 40 to positive. Moving the eye four units deeper with the original skull changed those same 40 plus another 22. In this calculation each approach remains aimed at the eye centre, so moving the target also moves the oblique paths.

This matters for interpreting a fossil. A single measure of brow prominence cannot tell us whether the bony arch grew forward, the eye lay deeper or both. [The genetic comparison](REPLICATION.md) illustrates the further gap between head surface and underlying bone. [The swimming calculation](TRIM.md) supplies no direct evidence for or against eye shielding.

I would keep repeated fighting as a plausible reason for selection on this geometry. The same first-contact effect could matter during falls or collisions. To distinguish these histories we need independent evidence about the kinds and frequency of impacts, and the effects of alternate geometry on damage to the eye, rim and brain. A protective effect and a developmental explanation can both be true.

## Reproduction and limits

The [source archive](https://graphics.stanford.edu/data/voldata/) describes the UNC cadaver head CT provided courtesy of North Carolina Memorial Hospital. I used the stated 1:1:2 proportions. Quantities are in grid units. No absolute calibration or measured globe segmentation is assumed.

* The [script](rim.py) finds the anterior depth map of the largest connected component at raw thresholds 1300, 1500 and 1700. It uses both sockets, with assumed transverse centres 79 and 135, slice 46, globe radii 11–13 and anterior positions 46, 50 and 54. The minimum distance from a model eye surface to the sampled bone points was 2.395 units. Missing side walls and voxel spacing limit that check.
* The upper patch tapers over the bony outline near slice 36.5. I moved its surface by up to −4, 0, 2, 4 and 6 units. This changes contact geometry without attempting to preserve bone mass, sinus anatomy or growth relationships.
* Each rigid probe radius was 20, 35 or 60. The outward unit vector from the centre of the model eye is proportional to (x, −1, z), with x and z independently −0.35, 0 or 0.35. For each bone point within radius R of this axis, its contact coordinate is its axial projection plus the square root of R² minus squared lateral distance. The maximum over points minus R and the eye radius gives the travel margin. Oblique contact gains can exceed the patch displacement.
* [Lean](Rim.lean) checks a fixed-path ordering condition and a sufficient eye-recession comparison when the **axial contact coordinate** shifts by four. A four-unit displacement of the actual patch does not guarantee this change. [Output](rim.txt) separates the thresholds, orbit sides, probe sizes and eye positions. Related scenarios on one skull are not independent samples.

Run from this directory. The CT is processed in memory. The release includes only code and aggregate output.

```sh
OPENBLAS_NUM_THREADS=1 uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python rim.py > rim.tmp && diff -u rim.txt rim.tmp
lean +leanprover/lean4:v4.36.0 Rim.lean
```
