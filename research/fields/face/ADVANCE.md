# Does a projecting brow still help if the eye moves forward too?

[One bridge or two arches?](ARCHES.md)

[Which inherited differences could change the eye’s exposure?](AXIS.md)

> **Working simulation · open for review.** AI-assisted comparison of two reconstructed surfaces. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20eye%20advance). All changes are hypothetical and all outputs are mechanical model quantities.

**A more projecting brow can help locally even while the eye becomes more exposed overall.** This matters for the [large difference between seven fossil brows](BRIDGE.md). The reference for the fossil measurement is on the forehead. What a blow encounters depends on where the eye sits relative to the surrounding face.

In the [earlier paired-contact comparison](TRANSFER.md) the upper rim moved forward and the eye stayed still. Here I also advance the eye, leaving the rest of the face in place. This represents two possible anatomies at the time of contact. The eye is not moving out of the socket during the impact.

## What changes the answer?

For each anatomy I summed the reduction in eye spring compression over 126 equally weighted approaches. Positive means less compression than in the unedited anatomy. Both rows use the same spherical eye model, a vertical pair of rounded contacts and the middle energy setting. The upper patch advances by up to four grid units. Each column gives the forward movement of the eye in the edited anatomy.

| Surface | 0 | 0.25 | 0.5 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Anatomical atlas | 60.21 | 55.36 | 50.38 | 39.46 | 19.13 | −4.61 | −30.60 |
| Reference CT | 5.76 | −0.88 | −7.19 | −19.45 | −43.76 | −66.47 | −89.15 |

A useful comparison is at **one unit**. Advancing just the eye costs nearly the same on both surfaces. The difference comes from how much the upper patch can do for that more exposed eye.

| Surface | Eye advance alone | Add patch at new eye position | Combined change | Paths better / worse / unchanged |
|---|---:|---:|---:|---:|
| Atlas | −24.06 | +63.51 | +39.46 | 46 / 26 / 54 |
| CT | −22.99 | +3.54 | −19.45 | 13 / 64 / 49 |

Differences use unrounded values. All 13 improved CT paths at this setting are among the 36 highest approaches. In that band alone, the CT gain at half a unit of advance is still +2.43, while the other 90 paths give −9.62. A society where most serious contacts arrive high could face a different tradeoff from one with the same number of blows spread across the face. The model supplies no historical frequencies.

On the atlas the total changes sign between two and three units. Using the atlas eye surface in place of the sphere gives the same bracket. Turning the contact pair sideways moves the atlas bracket to one to two units. In all three CT segmentations the vertical pair loses its total benefit by half a unit. The CT and atlas differ in shape, scale, registration and sampling. **A quarter grid unit here is a numerical sensitivity check, not a measured anatomical threshold in millimetres.**

## Why the eye position deserves its own evidence

A [CT study of 58 people](https://doi.org/10.1007/s00414-026-03768-3) reports a standard error of estimate of 2.9 mm for a mean-based estimate of anterior eye position and 2.4 mm for a regression using a simplified orbital volume. Its measured orbit volume had a weak correlation with protrusion (r = 0.33, p = 0.14). That study illustrates reconstruction uncertainty. It does not measure the change in eye position per unit of fossil brow projection. The [upper rim depth summaries](RIMDEPTH.md) likewise lack the required pairing with the fossil measurement.

I would keep protection in the historical reconstruction where three conditions coincide. The bone gains a lead over the eye, enough force is taken by the rim before the eye is compressed, and the common contacts reach that part of the face. Fighters, hunters and people falling on rock might all benefit under those conditions. Public contests could preserve exposure after lethal weapons changed. An alternative history is that the entire orbital region came forward during growth. If the eye and every contacting surface advance equally, the relative geometry and every simulated compression stay exactly the same. Display could change even with no gain in mechanical protection.

## Mechanics and limits

The [source model](TRANSFER.md) uses frontal paths with lateral offsets −8, 0 and 8, seven vertical offsets from −12 to 12, contact radii 12, 16 and 20 and two sides. High means a pair centred at +8 or +12. The two lobes are 18 units apart. I use the upper patch centred at +25. Its shift tapers across the sampled bone. The spherical eye radius is 12. The middle energy setting D = 4 would compress the isolated eye spring by four units.

Let g be the original travel to engage a bone spring relative to eye contact. A patch advance m and eye advance s change the gap to g − m + s. At fixed eye compression c, the bone spring now compresses by max(0, c − g + m − s). Increasing s can only reduce the work absorbed by bone at that c. At fixed energy the eye compression therefore stays the same or rises. The code checks monotonicity on each path and each energy setting. Moving every surface together is a separate numerical control. The local patch cannot win at s = 4 because no bone point was moved farther than four.

The spring array ignores tissue covering the brow, head movement, fracture and load spreading. A sum of compression changes gives equal weight to small changes anywhere on the grid. It cannot predict blindness, brain injury or selection. These surface edits do not model growth or establish that a living orbit can accommodate every position. The two sides of one reconstruction are related. Two reconstructions cannot establish population differences.

## Replay

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Follow the [atlas instructions](ATLAS.md#replay) for /tmp/bp3d.zip. The existing loaders verify selected meshes and the CT digest. No source images are distributed here.

~~~sh
set -eu
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python advance.py /tmp/bp3d.zip > /tmp/advance.out
diff -u advance.txt /tmp/advance.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_advance test_transfer test_compliant
lean +leanprover/lean4:v4.36.0 Advance.lean
~~~

[Source](advance.py) · [all scenarios](advance.txt) · [tests](test_advance.py) · [Lean](Advance.lean). Tests check translation, an analytic spring case, the two-part comparison and all 30 fixed-eye totals against the earlier output. Lean verifies monotonicity of the sum of squared compressions on an integer grid with equal bone spring weights. It does not certify the floating-point solver or the anatomical assumptions.
