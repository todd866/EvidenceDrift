# What happens after a blow meets the brow?

> **Working note · open for review.** AI-assisted mechanical simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Compliant%20orbital%20contact). One CT, hypothetical eyes and uncalibrated springs. No injury predictions.

[Contact with atlas eye surfaces](ATLAS.md)

In a model where the striking surface can compress, a projecting brow can **reduce loading on the eye while increasing the total force on the face**. In one scenario, eye compression fell on 563 of 3,402 straight paths. Total reaction rose on 497 of those 563. Only 36 paths switched from positive eye compression to none.

The [earlier geometry experiment](OFFSET.md) found 107 paths where projecting the upper orbital rim made bone intercept a rounded object before the eye. At the energy used above, **none of the 36 came from those 107**. In all 36, bone already intercepted the object. The projected rim let the contact surface store more energy before the object reached the eye.

That distinction matters for the [fighting hypothesis](https://doi.org/10.1111/brv.12112). An [artificial orbit experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC1771996/) found that even soccer balls much larger than the socket entered it by 7.5–8.7 mm at 18 m/s. Ball measurements motivate allowing deformation. They do not calibrate a fist or any of the values below.

## Changing the energy

The reference depth D labels the energy it takes to compress a flat patch of area 100 by D grid units. Doubling D quadruples input energy. All rows reuse the same paths. This table uses an eye spring with the same stiffness as that reference patch.

| D | Eye compressed before projection | Compression avoided | Of those, first contact changed | Less compression | Less compression and greater total force |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 1,071 | 89 | 41 | 181 | 70 |
| 1 | 1,209 | 72 | 20 | 215 | 127 |
| 2 | 1,461 | 57 | 4 | 297 | 236 |
| 4 | 1,890 | 36 | 0 | 563 | 497 |
| 8 | 2,595 | 14 | 0 | 1,175 | 1,109 |
| 12 | 3,003 | 11 | 0 | 1,732 | 1,653 |

At D = 4, 207 paths reduced eye compression by over half a grid unit. Of those, 139 increased total reaction by over 5%. The force is the sum of axial spring reactions at arrest. It cannot tell us whether brain motion, bone strain or injury increased. There are no independent human observations in these counts.

## What changes the result?

* **Eye position and resolution.** Of the 36 avoided compressions at D = 4, 34 occurred with the deepest assumed eye position. The three bone thresholds contributed 2, 13 and 21. Sampling every second column and row with four different starting offsets and rescaling the cell areas gave 19–39 avoided compressions. The exact count is sensitive to anatomy and sampling.
* **Eye stiffness.** At D = 4, changing the eye spring from a quarter to four times the reference stiffness changed the count with less compression from 773 to 402. The 36 complete avoidances stayed the same because the eye spring exerts no force until contact.
* **Local support.** I also reduced the effective spring stiffness of every moved patch cell after projection. With half the original support, 21 compressions were avoided at D = 4. With a quarter, four were avoided and two paths increased compression. At D = 12 and quarter support, 1,437 paths reduced compression and 295 increased it. These ratios test assumptions about the combined support of the contact surface and underlying structures. The scan does not estimate them.

With unchanged springs, earlier engagement can only increase the work stored at a given advance. Reduced or unchanged eye compression at fixed energy therefore follows from the model. The useful outputs are the size and distribution of that change, when the total reaction rises, and where a change of support defeats the prediction.

## How the calculation works

I reused the straight approaches, globe positions, three probe radii, segmentation thresholds and tapered upper rim displacement of up to four units from the [offset analysis](OFFSET.md). The [CT reader](rim.py) checks the [UNC head scan archived by Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. Grid proportions are 1:1:2. No absolute calibration is assumed.

Treat the rounded contact surface as independent compressible columns attached to a common moving support. Each frontal CT cell has area two. For a bone point at depth y and transverse distance b from the path, a probe of radius R reaches it at y − √(R² − b²), provided b ≤ R. Subtract the coordinate of first eye contact to obtain gap g. Negative gaps engage before the eye. Represent the eye and its contact interface by a separate axial spring at zero.

At advance t, each engaged cell stores half its stiffness times max(0,t−g)². Sum these terms and the eye term and solve for the first t where stored work equals input energy. The script sorts the gaps and solves a quadratic on the active interval. The positive part of t is the eye spring compression. It is a proxy for contact loading, with no anatomical mapping to globe deformation. The reaction is the derivative of stored work with respect to advance.

The head is fixed. The model omits sideways coupling between columns, tissue flow, shielding of deeper points by soft tissue, damping, bone failure and head rotation. The most energetic scenarios permit large formal compression and are stress tests. Projecting the surface does not conserve bone mass. The natural next experiment would measure contact force, globe deformation and rim strain together under matched energy, then compare the approach distributions of fights and accidents.

## Reproduce

[Simulation](compliant.py) · [Aggregate output](compliant.txt) · [Independent root and threshold tests](test_compliant.py) · [Lean checks](Compliant.lean). The script checks energy and reaction against direct sums, recovers the 107 first-contact changes and verifies the eye-contact threshold. The tests compare the quadratic solver with 300 numerical roots. Lean checks the equal-stiffness capacity inequality in integer units and a simple example of increased force with less eye compression.

```sh
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python test_compliant.py
OPENBLAS_NUM_THREADS=1 uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python compliant.py > compliant.tmp
diff -u compliant.txt compliant.tmp
lean +leanprover/lean4:v4.36.0 Compliant.lean
```
