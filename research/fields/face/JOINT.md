# Where does extra bone projection help the eye most?

> **Working note · open for review.** AI-assisted contact simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Joint%20rim%20simulation). One edited anatomy. The model predicts compression in atlas units. It has no injury thresholds.

[What changes when two rounded contacts rotate together?](LOBES.md)

**The brow gave the largest total reduction in eye compression for a fixed projection allowance. Splitting the allowance above and below the eye gave more paths with at least a tiny improvement.** The ranking changed with the minimum size of improvement that counted. It also changed with the direction of travel.

I compared the upper rim with a patch on the lower rim and upper cheek. The comparison matters for the [fighting hypothesis](https://doi.org/10.1111/brv.12112) because a lighter skeleton could still concentrate material around the eye. The [injury comparison](PAIRED.md) cannot tell us how often the upper rim took a direct hit. Here I vary that exposure explicitly.

## The same allowance in three places

Both eyes of the same [BodyParts3D anatomy](https://pmc.ncbi.nlm.nih.gov/articles/PMC2686534/) face the same grid of rounded objects. Of 630 paths, 247 compress the model eye initially at the middle energy and eye stiffness. The last row gives both patches their full allowance and therefore costs twice as much by the geometric measure below.

| Forward displacement | Reduction above 0.0000001 | Compression eliminated | Summed reduction | Reduction with higher total reaction |
|---|---:|---:|---:|---:|
| Upper | 106 | 29 | 115.10 | 59 |
| Lower | 85 | 1 | 24.24 | 80 |
| Half of each | 162 | 16 | 64.37 | 124 |
| Both in full | 174 | 30 | 139.24 | 122 |

Doubling the allowance improved just 12 paths beyond what the better single patch achieved on each path. **No path required both patches to eliminate compression.** All 30 eliminations with both in full were already achievable with one or the other. The half split never beat the better single patch on the same path and did worse than both on five. These comparisons allow the better single patch to change from path to path. An actual skull would carry one geometry throughout.

A possible reason to favour a split is uncertainty about where contact occurs. That advantage depends on counting small changes. The model has no basis for deciding which changes matter to vision.

| Reduction greater than | Upper | Lower | Split | Both in full |
|---|---:|---:|---:|---:|
| 0.01 | 101 | 60 | 133 | 155 |
| 0.1 | 88 | 41 | 91 | 130 |
| 0.5 | 66 | 15 | 53 | 81 |
| 1.0 | 48 | 5 | 24 | 53 |
| 2.0 | 23 | 2 | 0 | 25 |

The full upper patch gave the greatest summed reduction of the three equal-allowance designs for all nine combinations of three input energies and three eye stiffnesses. The split reached more paths at every combination. Increasing eye stiffness can change compression after contact. It cannot change whether contact occurs because the eye spring contributes nothing until then.

## Which direction reverses the result?

| Travel direction | Initial eye compressions out of 126 | Summed reduction above | Summed reduction below |
|---|---:|---:|---:|
| Straight | 47 | 21.31 | 2.94 |
| Rising 20° | 39 | 0.46 | 13.29 |
| Descending 20° | 34 | 23.31 | 0.0015 |
| From the temple side 20° | 110 | 60.98 | 7.43 |
| From the nose side 20° | 17 | 9.04 | 0.57 |

Restrict the comparison to rising and descending paths. The lower patch gains 12.83 units over the upper patch on the rising grid. The upper patch gains 23.31 on the descending grid. With equal weights within each grid, the lower patch wins when more than about **64.5%** of paths rise. This crossover is specific to those two angles, that eye position and that distribution of aim points. The striking difference between lateral approaches also means that a head turn could matter as much as differences in projection. The model holds the head fixed during contact.

For historical reconstruction, an institution that changed the direction or implements of violence could in principle change the value of a brow even if the number of fights stayed constant. A fall or collision with the same geometry would give the same result. Neither the distribution of ancient blows nor the reproductive cost of injuries is known here.

## How the geometry was changed

I integrated the tapered displacement weights on the unmodified frontal bone surface on a half-unit grid. Each side gets four times the smaller of the two weighted areas as its allowance. Dividing by each patch's area gives peak advances of 4 above and about 3.22 below. This matches the nominal swept volume on that surface. **Actual bone mass, cortical thickness and strength are unconstrained.** The lower patch can span several bones. It does not isolate the zygoma.

Each patch is centred 25 units vertically from the scleral centre, with a horizontal half-width of 21 and vertical half-height of 10. Projection tapers at the margins and with depth. I moved mesh vertices forward before rotating the view, then sampled the nearest triangle surface again. This differs from [shifting already sampled rays](ATLAS.md). The path axes pivot at the scleral centre's horizontal and vertical coordinates at corneal apex depth. The lateral directions mirror across sides. Each direction includes three horizontal offsets (−8, 0, 8), seven heights (−12 to 12 in steps of four) in that view and sphere radii 20, 35 and 60.

The [spring calculation](COMPLIANT.md) balances stored energy against a fixed input. Bone support springs are weighted by projected cell area. The eye spring has weight 25, 100 or 400. Twice the input energy in these units is 100 times the square of reference depth D, with D = 2, 4 or 8. The tables use 100 and D = 4. Every run checks force and energy. The model omits soft tissue sliding, lid closure, bone damage and head motion. The simulations share anatomy and deliberately chosen paths. Their counts are descriptive.

Halving the bone grid spacing from 1 to 0.5 left every elimination classification unchanged at the middle settings. The largest absolute change in compression across those paths and designs was 0.102 units. Eye spacing stayed at 0.125. This check covers sampling only.

## Replay

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [script](joint.py) transforms the [4.0 reduced meshes](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html) in memory using the [existing hash check](atlas.py). No meshes included. [Output](joint.txt) lists both grid spacings. [Tests](test_joint.py) check rotation, intersections, patch separation and the spring solver against bisection. [Lean](Joint.lean) checks the conditional weighting and threshold arithmetic in discrete units. It does not verify the geometry.

```sh
curl -fL https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_BP3D_4.0_obj_99.zip -o /tmp/bp3d.zip
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python joint.py /tmp/bp3d.zip > /tmp/joint.out
diff -u joint.txt /tmp/joint.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_joint
lean +leanprover/lean4:v4.36.0 Joint.lean
```
