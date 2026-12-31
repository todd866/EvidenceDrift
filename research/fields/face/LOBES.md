# Does rotating a pair of rounded contacts change the value of a brow?

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Linked%20contact). One edited anatomy. No injury estimates.

[What carried over to a second skull?](TRANSFER.md)

[What changed in seven fossil brows?](LINKED.md)

**Turning the same pair of rounded contacts upright increased the number of paths compressing a model eye from 60 to 90 out of 126. Extra brow projection then prevented compression on 16 paths, up from four with the horizontal pair.** The direction of travel, midpoint of aim and input energy stayed fixed within each comparison.

The [fighting hypothesis](https://doi.org/10.1111/brv.12112) raises a question about the shape of the striking object. [Measurements of pressure during boxing](https://pmc.ncbi.nlm.nih.gov/articles/PMC8703349/) show how the centre of pressure can move during a punch. Two linked rounded lobes let us isolate the effect of orientation. Their spacing and radii are experimental choices. A real fist can roll and the fingers can move relative to one another.

## Contact frequency and compression can move in opposite directions

At spacing 18, all 60 paths that compressed the eye with the horizontal pair still did with the vertical pair. Yet **22 of those 60 compressed it less**. Across all 126 paths, compression increased on 54, decreased on 22 and stayed within tolerance on 50. Counting eye contacts alone loses this distinction.

The table uses the finer bone grid and middle energy. Each row repeats the same 126 aim and radius combinations. The final two columns sum the reductions in eye compression across the entire grid for equal projection allowances above and below the eye. Larger values mean a greater model benefit. These sums weight each path equally and depend on the chosen grid.

| Spacing | Alignment | Initially compressed | Spared by brow | Summed gain above | Summed gain below |
|---:|---|---:|---:|---:|---:|
| 12 | Horizontal | 78 | 2 | 15.78 | 3.87 |
| 12 | Vertical | 98 | 10 | 48.26 | 10.07 |
| 18 | Horizontal | 60 | 4 | 12.19 | 3.92 |
| 18 | Vertical | 90 | 16 | 57.72 | 14.13 |
| 24 | Horizontal | 41 | 2 | 9.45 | 3.72 |
| 24 | Vertical | 78 | 25 | 64.20 | 23.61 |

Halving bone grid spacing from 1 to 0.5 left both count columns unchanged in all six rows. At spacing 18 the vertical pair gave a larger summed brow gain at all three energies. There is a tradeoff. At middle energy the brow reduced eye compression while increasing total reaction on 19 vertical paths and seven horizontal paths. The model cannot convert reaction into head motion or injury.

## What if one contact stays on target?

Holding the midpoint fixed moves both lobes. In a separate comparison one lobe stays at the original aim point and the other sits 18 units away. This changes where the pair is centred. Adding the neighbour towards the nose reduced initial eye compressions from 108 to 14. Towards the temple the count stayed at 108. A broader object can let other structures absorb energy before the eye is reached.

Putting the neighbour above the aim point favoured the brow, with summed gains of 59.33 above versus 2.59 below. Putting it below reversed the ranking to 11.89 versus 44.23. This reversal combines the change in contact location with the presence of the second lobe. It cannot be attributed to rotation about a fixed midpoint.

Adding the upper neighbour actually increased eye compression on 14 paths, including two new contacts. How can adding another support make things worse? Each bone spring engages at the same position or earlier, so the object can only stop earlier or at the same position at fixed energy. But the new lobe can also reach the eye earlier. Compression can increase if eye contact advances more than the stopping point does. The [Lean check](Lobes.lean) bounds that increase given the ordering of the two positions in fixed point coordinates. The [simulation](lobes.py) checks the bound numerically for each added neighbour at middle energy.

## What would distinguish histories?

Two communities could have the same frequency of facial blows and the same directions of approach, yet different returns to brow projection if contact geometry differed. To connect that possibility to fighting, we would need measurements of where the striking surface loads the face relative to the eye, how it rotates and how often the same patterns occur in accidents. A wound near the brow does not supply these quantities. The strongest comparison here concerns mechanical opportunity. It leaves the historical frequency and evolutionary importance of that opportunity open.

## Reproduction

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [atlas instructions](ATLAS.md#replay) download the archive as /tmp/bp3d.zip and explain part selection and hashing. No meshes are included. The [upper and lower edits](JOINT.md) use the same geometric allowance as before. Both eyes belong to the same reconstruction.

Each path uses one of two eyes, lateral offsets −8, 0 or 8, seven heights from −12 through 12 in steps of four, and radii 12, 16 or 20 in atlas units. All approaches are straight from the front. Angles run from the outward horizontal towards the top of the head. The [output](lobes.txt) uses radius 0 for pooled rows. D = 2, 4 and 8 label energy by the corresponding compression of a flat patch of area 100. D = 4 is the middle condition.

The first arriving lobe on each sampled ray engages one spring even where lobes overlap. The earliest eye contact on a 0.125 grid engages a single spring of weight 100. Both lobes advance together under one shared energy budget. The [solver](compliant.py) checks energy and total reaction against direct sums. Differences below the numerical tolerance of 0.0000001 have no interpretation here. The setup omits soft tissue over bone, fracture, head rotation and active defence. No frequency distribution of human punches was used.

From this directory with the archive available, run the [tests](test_lobes.py) and compare the entire output.

```sh
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_lobes test_joint
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python lobes.py /tmp/bp3d.zip > /tmp/lobes.out
diff -u lobes.txt /tmp/lobes.out
lean +leanprover/lean4:v4.36.0 Lobes.lean
```
