# Does the part of the brow that touches first carry more load?

> **Working simulation · open for review.** AI-assisted static analysis of one archived CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20pairs). All displacements and forces are relative. This model cannot estimate injury risk.

**The first contact can give way enough for the other side to carry more force.** In one example, the leading patch took 48.9% of the total after both patches engaged. Moving the same material forward under the same surface raised its share to 51.6%. Adding compliant padding instead raised it to 53.2%. The differences are small. The interesting result is how little the outline alone settles about which patch takes more.

For a coastal community in which physical contests remained important, at least three questions arise. Did a projecting rim [intercept contact before the eye](RIM.md)? How was that load shared as contact continued? What happened [behind the wall](SINUSLOAD.md)? A form that helps with one task could impose costs elsewhere. Equipment, posture and the rules of competition could change those costs without a change in inherited shape.

## Pairing positions on a single forehead

I used the [UNC cadaver head CT archived by Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. The [reader](rim.py) checks the archive hash. The strip spans files 29–36, zero-based columns 70–146 and rows 30–85, with relative spacing 1 × 1 × 2. At a raw threshold above 1,500 the largest face-connected component contains 4,483 bricks. I made a second strip by packing the occupied voxels on every front-to-back line against its first occupied position. This preserves the front and material count on each line. It changes the inner boundary and can remove a second wall. It is an artificial control.

Each patch applies uniform forces along the scanner depth axis at 45 front nodes, nine columns by five slice positions. I paired local column nodes x and 77 − x for x from 10 to 34. These are equal distances from the crop edges. They need not be anatomical mirror points. The patches overlap across comparisons. The 25 pairs all describe the same person.

At the central settings the lower-numbered patch was farther forward on average in 22 pairs. It was easier to displace under the same force in all 25. **Orientation matters.** Subtracting a plane with slope 0.04 across the strip from the measured lead leaves only eight positive leads. This is a geometric sensitivity check. I did not rotate the loads or realign the skull. The side difference cannot establish a human left–right pattern.

## What changes during contact?

Consider two linked pads with a small initial gap at the second patch. Measure pad travel from first touch in units of that gap. The pads can only push. Each constrains mean patch displacement and distributes force evenly. They do not model local pressure under a rigid object. Using a ratio lets the assumed gap be arbitrarily small. The measured mean lead selects the order, with no attempt to drive the mesh through several voxels of deformation.

I chose nodes 26 and 51 after examining the sweep. The first patch leads by 0.64 grid units at the central settings. Equal sharing occurs later in the packed strip in all five checks.

| Setting | Travel at equal sharing, CT | Packed | First share at travel 4, CT | Packed |
|---|---:|---:|---:|---:|
| Central | 3.47 | 4.96 | 48.9% | 51.6% |
| Threshold 1,300 | 3.40 | 5.59 | 48.5% | 52.8% |
| Threshold 1,700 | 3.15 | 5.44 | 48.6% | 51.6% |
| Move supports four columns inward | 3.21 | 4.66 | 48.1% | 51.3% |
| Five columns per patch | 3.72 | 5.18 | 49.5% | 51.8% |

At travel 4 the same switch occurred in 14 of the 22 leading pairs at central settings. At travel 3 only two switched. The travel choice is exploratory. For the selected pair, giving each pad additional compliance equal to that of the first CT patch moves both first shares above half at travel 4. That choice illustrates sensitivity to the contact material. There is no calibration to skin, gloves or fists.

## Calculation

The [elastic brick model](voxel.py) uses unit Young's modulus and Poisson ratio 0.3. Both lateral ends are held fixed and the other cut surfaces are free. The diagonal compliances a and b are the mean displacements at each patch under its own unit force. The cross term c measures how much the opposite patch moves. It can be negative when the other side moves outward. Under simultaneous contact the two displacements are t and t − 1. Inverting the symmetric two-by-two matrix gives forces proportional to

```
first    b t − c (t − 1)
second   a (t − 1) − c t
```

Until the second expression becomes positive the first patch takes everything. At the example pair the second pad starts to carry force at t = a/(a − c), about 0.94 for the CT and 1.01 after packing. Forces match at (a + c)/(a − b) when a exceeds b and both pads engage. Identical padding adds to both diagonal terms. If pads start together and impose equal displacements, the first share is (b − c)/(a + b − 2c), reported as fitted share in the output.

Run `sh replay_browpairs.sh` here with curl, uv and Lean 4.36.0 via elan. The [simulation](browpairs.py) checks equilibrium and reciprocity. [Full sweep](browpairs.txt) · [Symmetry, contact and direct solve tests](test_browpairs.py) · [Lean comparison at travel 4](BrowPairs.lean). The proof checks algebra given rounded coefficients. The strip has no fracture, inertia, whole-head motion or living tissue. It cannot tell us whether selection favoured fighting, swimming or any particular social arrangement.
