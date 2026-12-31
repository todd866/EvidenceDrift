# Which blows can a projecting brow intercept?

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Atlas%20orbital%20contact). One edited anatomy, no injury estimates.

[Sharing projection between the upper and lower rims](JOINT.md)

[Flat ground and rounded strikes](PLANE.md)

For a straight blow aimed high on the socket, extra projection above the eye can take up enough energy to spare the eye entirely in this model. **Aim lower and the advantage switches sides.** This makes the distribution of impact locations important to any [fighting account](https://doi.org/10.1111/brv.12112). The model cannot distinguish a punch from an accidental collision with the same contact geometry and energy.

The [previous CT calculation](COMPLIANT.md) placed spherical eyes in a skull. Here the corneas, sclerae and bones come from the same [MRI-based atlas with manual anatomical editing](https://pmc.ncbi.nlm.nih.gov/articles/PMC2686534/). This changes both the skull geometry and how the eye sits in the socket. The two sides share one reconstruction.

## Moving the point of aim

At reference depth D = 4, 47 of 126 paths compressed the eye initially. Each row gives counts out of 18 paths at a given height. Positive heights are above the eye centre. Each intervention pushes a patch of the front surface forward by up to four atlas units. The lower patch mirrors the upper patch in height. The amount of bone under each patch can differ.

| Height | Less compression with upper patch | Compression eliminated with upper patch | Less compression with lower patch |
|---:|---:|---:|---:|
| −12 | 0 | 0 | 6 |
| −8 | 0 | 0 | 4 |
| −4 | 0 | 0 | 2 |
| 0 | 2 | 0 | 0 |
| 4 | 2 | 0 | 0 |
| 8 | 9 | 3 | 0 |
| 12 | 6 | 4 | 0 |

Total reaction rose in 10 of the 19 upper-patch reductions and all 12 lower-patch reductions. The lower patch never eliminated compression. In all seven cases where the upper patch eliminated compression, bone already made contact first. At D = 1, two of six eliminations involved a switch in first contact. The [full results](atlas.txt) include six energies. These counts describe the chosen grid. We have no frequency weights for prehistoric impacts.

## Which results survive uncertainty in eye position?

At D = 4 the upper patch eliminated compression on six paths with finer sampling, six with shifted sampling, five with a spherical eye anchored at the corneal apex and four with the patch centred six units lower. All four variants reduced compression on 19 paths by count.

Moving the eye fore or aft by up to one unit leaves **two** of the original seven paths with guaranteed elimination throughout that interval. At two units **none** qualify, even though each endpoint by itself gives at least four eliminations. Those offsets are sensitivity scenarios. The atlas supplies no error distribution here.

For a fixed path, work stored before eye contact increases or stays constant as the eye moves back. Each engaged spring then compresses at least as far. To guarantee elimination, input energy must exceed the original capacity at the rearmost position and stay at or below the modified capacity at the foremost position. [Atlas.lean](Atlas.lean) checks this endpoint argument assuming ordered capacities in discrete work units. It does not certify the floating-point geometry.

## Replay

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html) licensed under [CC Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Use the [4.0 IS-A 99% reduction archive](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html) and [part identifiers](https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_element_parts.txt). No meshes included. From this directory run

```sh
curl -fL https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_BP3D_4.0_obj_99.zip -o /tmp/bp3d.zip
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python atlas.py /tmp/bp3d.zip > /tmp/atlas.out
diff -u atlas.txt /tmp/atlas.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_atlas
lean +leanprover/lean4:v4.36.0 Atlas.lean
```

[Code](atlas.py) checks the combined SHA-256 of 18 OBJ members in numeric order. It drops 18 opposite-side triangles from FJ1340 and four from FJ1368 before centring each path grid on the scleral bounding box. It samples anterior triangle intersections every 0.125 units for the eye and 1 × 2 for 14 bones. The upper patch centres 25 units above the eye, near the anterior rim on the central ray. The comparison uses 0.5 × 0.5 sampling or a half-unit shift in both axes. [Tests](test_atlas.py) check triangulation and occlusion.

Two eyes × three lateral offsets × seven heights × three sphere radii give 126 paths. The [spring solver](compliant.py) checks force and energy on each run. D is the compression of a flat reference patch of area 100 at that input energy. The eye spring has that patch's stiffness. Independent springs make extra projection mechanically favourable for eye compression by construction. The informative quantities are where it matters, by how much and what happens to total reaction. Tissue motion, fracture, head rotation, development and reproductive consequences remain outside this calculation.
