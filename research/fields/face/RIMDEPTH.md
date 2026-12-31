# How far does the upper rim stand behind the eye?

> **Working note · open for review.** AI-assisted geometry and aggregate reanalysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Orbital%20rim%20depth). Synthetic contact scenarios. No scans, patient records or estimated injury rates.

**The upper rim sits much closer to the front of the eye than the lower rim in two small CT series.** In a simplified model this gives extra upper projection more opportunities to intercept a rounded object. Using only the average anatomy exaggerated the effect above the eye and sometimes missed it entirely below.

This helps interpret the [5 mm arch difference in seven fossil counterparts](LINKED.md). That measurement uses a line across the frontal bone. Here the reference is the corneal apex. If the rim and eye both move forward by the same amount, the intercept advantage from their relative depth is zero, even if a skull measurement changes substantially.

## What was measured?

A [CT reconstruction study](https://pubmed.ncbi.nlm.nih.gov/21242432/) reported two distances at each orbital margin. I use the superior and inferior summaries in the abstract. Depth is modelled as the distance behind the plane through the front of the cornea. Gap is measured in frontal view from the globe outline to the rim. Values are means with standard deviations in millimetres. Sample sizes refer to orbits. The two rows follow the order of the study's historical group categories.

| Orbits | Upper depth | Upper gap | Lower depth | Lower gap |
|---:|---:|---:|---:|---:|
| 15 | 4.6 ± 4.2 | 3.7 ± 2.1 | 12.6 ± 3.7 | 6.6 ± 2.2 |
| 12 | 5.0 ± 4.5 | 2.1 ± 1.2 | 11.1 ± 4.3 | 6.5 ± 1.9 |

The means put the lower rim 8.0 and 6.1 mm farther back respectively. The abstract does not give the individual pairings, covariance, or enough detail to verify the treatment of a rim anterior to the apex. I use positive depth for recession and include a separate construction where all depths are positive. Neither series estimates anatomy in an ancient population.

## A point on the rim versus a spherical eye

Move a rigid sphere straight towards the eye at six offsets from its centre, 0 to 20 mm in steps of four. Aim upwards for the upper point and mirror the paths downwards for the lower point. Treat each point separately. A switch means the eye would be reached first, but advancing that rim point makes it arrive first instead. Ties are excluded. The central example uses a 35 mm probe radius, 12 mm eye radius and 4 mm forward shift. Each synthetic orbit contributes six paths.

| Orbits and paths | Point | Repeat mean anatomy | Evenly spaced values | Squared spacing |
|---|---|---:|---:|---:|
| 15 × 6 | Upper | 45 | 19–31 | 20–33 |
| 15 × 6 | Lower | 0 | 2–3 | 0 |
| 12 × 6 | Upper | 36 | 17–22 | 20–25 |
| 12 × 6 | Lower | 0 | 6–7 | 4–7 |

For example, at 12 mm above centre the upper point in the first mean anatomy must be less than 1.36 mm behind the corneal plane to beat the eye. A shift from 4.6 to 0.6 mm suffices. For a central approach that point would have to be more than 3.71 mm **ahead** of the plane. The same change fails.

In each series I varied eye radius (11, 12, 13), probe radius (20, 35, 60), forward shift (2, 4, 6) and spacing construction. The lowest upper count exceeded the highest lower count in **51 of 54** settings for the first series and **53 of 54** for the second. All four exceptions used a 20 mm probe and 2 mm shift. For example, with evenly spaced values and an 11 mm eye the first series gave 3–13 switches above and 1–4 below. These are deliberately selected scenarios sharing the same inputs. Counting them gives no probability of a brow advantage.

## What the ranges mean

For each measurement I centred and scaled the integers from zero through n−1, or their squares, to reproduce the printed mean and sample standard deviation. Even spacing permits a few negative upper depths. Squared spacing puts all depths behind the apex. I then minimized and maximized the switch count over **all pairings** of the two constructed lists. The ranges are exact assignment limits for those lists under the numerical contact rule. Other distributions with the same moments could give different results.

An orbit keeps the same anatomy for all six paths. Optimizing each aim separately would allow incompatible pairings, widening the first upper interval from 19–31 to 17–32. A second algorithm tracks the best and worst totals for every set of already assigned gaps and checks all eight intervals in the table.

With eye radius E, probe radius R, radial gap g and aim offset h, equating the two first-contact positions gives the depth threshold

```text
T = E + sqrt(R² − (E + g − h)²) − sqrt((R + E)² − h²)
```

If the first square root has a negative argument, the probe misses the point. Otherwise depth d and relative advance s give a switch precisely when d − s < T < d. This ignores other bones, the rest of the rim, skin, rotation and deformation. The [whole atlas model](JOINT.md) includes competing bone contacts and allows compression. A high count here can coexist with little practical benefit if another structure already intercepts the object.

The comparison supports one possible mechanical benefit of upper projection. A rounded accident could produce the same result. Linking it to fighting needs the joint distribution of facial anatomy, point of aim, contact surface and loading. Fossil geography, growth and habitat remain separate questions.

## Reproduction

[Code](rimdepth.py) checks the source DOI and all eight mean and standard deviation pairs against the Europe PMC abstract for [PMID 21242432](https://doi.org/10.1001/archfacial.2010.102). [Full grid](rimdepth.txt) · [Independent assignment and contact tests](test_rimdepth.py) · [Lean](RimDepth.lean) checks relative displacement and a conditional counting inequality. It does not certify the CT measurements or the optimizer.

```sh
uv run --python 3.13 --with scipy==1.18.1 python rimdepth.py > /tmp/rimdepth.out
diff -u rimdepth.txt /tmp/rimdepth.out
uv run --python 3.13 --with scipy==1.18.1 python -m unittest test_rimdepth
lean +leanprover/lean4:v4.36.0 RimDepth.lean
```
