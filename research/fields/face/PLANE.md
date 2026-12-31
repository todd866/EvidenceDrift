# Does a projecting brow help more against a rounded strike than flat ground?

> **Working note · open for review.** AI-assisted geometry study. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Flat%20and%20rounded%20contact). One edited anatomy. Rigid first contact only.

A [forensic study of photographs after flat-ground falls](https://doi.org/10.5114/amsik.2015.58158) identified the brow among exposed parts of the face. So a brow wound alone gives little basis for inferring a punch. A sharper question for the [fighting hypothesis](https://doi.org/10.1111/brv.12112) is whether extra projection can intercept something that would otherwise reach an eye first.

In the [BodyParts3D anatomy](ATLAS.md), **a rigid plane from any direction already meets bone first**. Extra projection increases the minimum clearance. A rounded object can enter the socket first on some paths. Projecting the upper patch by up to four atlas units changes that order on six paths, all aimed above the eye centre.

| Sphere radius | Paths | Eye first initially | Eye first after projection | Switched to bone first |
|---:|---:|---:|---:|---:|
| 20 | 42 | 22 | 20 | 2 |
| 35 | 42 | 7 | 3 | 4 |
| 60 | 42 | 0 | 0 | 0 |

These are straight approaches to two eyes on one head, with three lateral offsets and seven heights. The middle radius produced the most switches. A small object can pass under both brows. A large one often reaches other bone first. Counts depend on aim and do not estimate prehistoric frequencies. The eye means the targeted cornea and sclera, compared with 14 bones. Other anatomy could intercept a sphere sooner.

## A stable effect can move between paths

Move an eye forward or back by up to two units. For radius 35, at least one path per eye still switches at **every** depth in that range. Yet no single path keeps its switch even across the smaller range of ±1. The table gives conservative open intervals for the shift in eye depth that produces each switch, rounded inward. Positive shifts move the eye back. Both paths aim eight units outward.

| Aim above centre | Right eye | Left eye |
|---|---|---|
| 8 | (−3.20, 0.79) | (−3.28, 0.71) |
| 4 | (−0.05, 3.94) | (−0.12, 3.87) |

The two intervals overlap on each side. That supports the existence of an interception opportunity throughout the range. Actual benefit would require impacts on the relevant paths. An edge or stone could provide rounded contact in a fall. A compliant fist could wrap around the brow. The [spring study](ATLAS.md) shows that first contact and compression can give different answers.

## Flat contact from all directions

| Minimum plane clearance in atlas units | Right | Left |
|---|---:|---:|
| Original | 2.045 | 2.042 |
| Patch moved forward by up to 4 | 3.534 | 3.530 |
| Patch moved back by up to 4 | 1.403 | 1.294 |
| Omit frontal bone entirely | 1.086 | 0.448 |

These are distances along the plane normal at the closest orientation. The original minimum is oblique on both sides. Omissions check sensitivity to geometry and have no anatomical interpretation as living variants.

A moving plane first meets whichever surface projects farthest toward it. Enclose the bone vertices in their convex hull. Every eye vertex lies inside. For each hull face, take the slack between its plane and the most outward eye vertex. The smallest slack is the largest radius by which we could expand the eye in every direction while keeping it inside the hull. Thus every plane direction has at least that clearance and the minimizing face attains it. Extra fixed bones can only increase or preserve this lower bound. The same argument does not apply to a sphere entering a recess.

## Numerical checks and replay

For spheres, [the code](plane.py) brackets first contact on the actual mesh triangles. A vertex hit gives an upper bound on the centre's arrival coordinate. To get a lower bound, inflate squared radius by one third of each triangle's squared longest edge. At a contact point with barycentric weights w, the weighted mean squared distance from centre to vertices equals squared contact distance plus the sum over vertex pairs of wᵢwⱼ times squared edge length. The pair weights sum to at most 1/3. At least one vertex therefore lies within the inflated radius.

Subdivide unresolved triangles until each arrival bracket is at most 0.001 units wide. The original eye, bone and modified bone comparisons all separated at that tolerance. The patch acts on mesh vertices before interpolation. [Tests](test_plane.py) cover a cube, a triangle interior missed by all original vertices and an edge. [Lean](Plane.lean) checks pruning, order and overlapping intervals in common integer units. Hull construction and floating-point bounds remain numerical.

Use the [atlas download and member checks](ATLAS.md#replay). BodyParts3D, © The Database Center for Life Science licensed under [CC Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The calculation uses filtered and displaced geometry. No meshes distributed. Run from this directory and compare [the full output](plane.txt).

```sh
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python plane.py /tmp/bp3d.zip > /tmp/plane.out
diff -u plane.txt /tmp/plane.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_plane
lean +leanprover/lean4:v4.36.0 Plane.lean
```
