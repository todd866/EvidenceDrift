# Does brow protection carry over to a second skull?

[What if the eye moves forward with the brow?](ADVANCE.md)

[How much stiffness can the projected brow lose?](BACKING.md)

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Two%20orbital%20surfaces). Two reconstructions, hypothetical edits and no injury probabilities.

[What did video coders see over 115 sparring rounds?](SPARRING.md)

**The brow helped most for high blows on both skulls. Across the whole grid the preferred location for extra projection reversed.** A patch above the eye gave more total relief on the atlas. A patch below it gave more on the CT. A general claim that a projecting brow is the best place to spend additional bone would miss that reversal.

The [fighting hypothesis](https://doi.org/10.1111/brv.12112) gains a specific mechanism here. An upper rim can catch part of a rounded impact before it compresses the eye. A fall or collision with the same geometry could do so too. To reconstruct a population living with frequent fights we need the distribution of blows it faced and the anatomy it started with. Less frequent fighting in a coastal settlement could relax one pressure while falls on rock or boat accidents maintained another. The model supplies no historical frequencies.

## Same paired contact, different geometry

Each row covers 126 straight paths, using a vertical pair of rounded contacts 18 units apart, the middle energy D = 4 and a sphere of radius 12 at reference depth. Each edit moves the front surface by up to four grid units. Within each orbit the two patches have equal integrated displacement. Gain is the sum of reductions in model eye compression. Spared counts paths where an initially compressed eye spring no longer engages.

| Surface | Patch height above or below centre | Initially compressed | Upper gain | Lower gain | Spared upper / lower |
|---|---:|---:|---:|---:|---:|
| Atlas | 25 | 91 | 60.21 | 15.43 | 16 / 1 |
| CT at threshold 1500 | 25 | 99 | 5.76 | 75.44 | 0 / 8 |
| Atlas | 19 | 91 | 40.42 | 9.93 | 5 / 3 |
| CT at threshold 1500 | 19 | 99 | 12.96 | 103.19 | 0 / 12 |

At height 25 the CT brow reduced compression while **increasing total reaction on 37 paths**. Zero paths spared can coexist with partial protection. No conversion to fractures, blindness or head acceleration is available. The CT ranking persisted at segmentation thresholds 1300 and 1700 for both heights in this comparison.

With the atlas's own eye surface, the corresponding height 25 comparison spared 18 paths above and two below. The [earlier paired simulation](LOBES.md) spared 16 and two. Here I move sampled front points directly on both skulls. The earlier edit moved mesh vertices before sampling. The difference shows sensitivity to how projection is implemented.

## How high would impacts have to land?

For the CT at 1500 and patch height 25, split the seven aim heights into the top two (+8 and +12) and the other five (−12 through +4). Give the top band share p and weight paths uniformly within each band. This split was chosen after seeing the results to describe the reversal.

Across the top two heights the upper patch beat the lower by 5.47766 summed units. Across the other five it lost by 75.15956. Each height contributes 18 paths. After cancelling that common factor the upper patch wins when

    p × 5.47766 / 2 > (1 − p) × 75.15956 / 5.

The crossover is **84.59%**. Across the three CT thresholds and two patch heights it ranges from 75.21% to 86.37%. On the atlas the upper patch won in both bands at both patch heights, even though several individual low aims favoured the lower rim. These are conditional weights, far from an estimate of fighting behaviour. [Recorded injury locations](PAIRED.md) also depend on tissue vulnerability and who enters the sample.

## What changed between the reconstructions?

The [UNC head CT, courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/) uses 1:1:2 sampling and the [previous CT landmarks](RIM.md). The reference apex is at depth coordinate 50 and the orbital centres at x = 79 and 135, z = 92. The [atlas](ATLAS.md) uses the scleral bounding box centres in the frontal plane and each corneal surface's foremost depth. The comparison holds the numerical contact setup fixed. Skull scale, registration, landmark choices and grid resolution still differ. Absolute units lack cross-source calibration. These are two examples, with two related sides each.

The [output](transfer.txt) also shows horizontal pairs, D = 2 and 8, and spheres moved forward (−4) or back (+4). **Discard the atlas +4 rows for anatomical interpretation.** The contact screen found 25 sampled bone points inside the sphere there. I retained those rows to expose the failure. Zero intersections on the sampled front cannot certify a fit throughout the socket.

Patch weights taper with lateral distance, height and bone depth. The integrated shift bounds the extra volume swept along the rays. It cannot measure bone mass or the cost of growth. Each path combines a lateral offset of −8, 0 or 8, one of seven heights and contact radius 12, 16 or 20 on one of two sides. The [spring solver](COMPLIANT.md) uses one eye spring of weight 100 and independent surface springs weighted by sampled area. The [script](transfer.py) checks energy, reaction and engagement against the work needed to reach the eye on each path. The model omits soft tissue over the rim, fracture, head motion and active defence.

## Replay

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Follow the [archive instructions](ATLAS.md#replay) to place the ZIP at /tmp/bp3d.zip. The code checks the selected mesh digest and fetches the CT into memory with a separate digest check. Only aggregate outputs are included.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python transfer.py /tmp/bp3d.zip > /tmp/transfer.out
diff -u transfer.txt /tmp/transfer.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_transfer test_lobes test_compliant
lean +leanprover/lean4:v4.36.0 Transfer.lean
```

[Tests](test_transfer.py) recalculate the band comparisons from the aim rows. [Transfer.crossing](Transfer.lean) checks that the reference CT result changes sign between 84.5% and 84.6%, allowing rounding of each printed height total. Transfer.persists checks that increasing the high share preserves an existing win. Both take the mechanical outputs as assumptions.
