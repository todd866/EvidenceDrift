# Does the part of the brow that sticks out most do the most work?

[How do twin maps of the visible face compare with the contact areas?](CURVATURE.md)

[What happens when the head can recoil and turn?](RECOIL.md)

[How observers grade a brow](SCORES.md) · [One bridge or two arches?](ARCHES.md) · [Which blows remain dangerous?](TAILS.md)

> **Working simulation · open for review.** AI-assisted comparison of two reconstructed surfaces. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20contact%20maps). Changes in shape and encounters are hypothetical. All distances, work, compression and reactions are model quantities.

Imagine a young member of a fishing crew who boxes at public gatherings. Losing sight in one eye could change the work that person can do for years. If we want to know whether a projecting brow helped, it matters where the eye sits, where the blow lands and which parts of the face take up the load. A bystander's impression of a heavy brow may be a poor guide to all three.

**The most useful location for extra projection differed between the two reconstructions.** On the atlas, the part that projected farthest lay toward the nose. A patch selected by its contribution to reducing eye compression sat much closer to the vertical line through the eye. On the reference CT the two locations were closer together. Moving the atlas pattern onto the CT lost most of its benefit.

## Pick the area before changing the contact

I reused the [paired contact model](TRANSFER.md). Two linked round surfaces approach the face straight on. I first put the pair side by side or one above the other and calculated the benefit of a tiny advance at every sampled point above the eye. I used the middle work setting and a spherical eye at reference depth for this step. I then froze the rankings and rotated the pair to the two diagonals. These are new layouts on the same faces and aim grid. They are not independent observations of people fighting.

For each eye give the model the same amount of forward displacement in five different ways. Advance the frontmost fifth of the region by one unit, choose a fifth using the earlier contacts, spread a fifth of a unit everywhere, or use one of two smoothed maps. Both smoothed maps pool the two sides after reflecting them to the same orientation. One comes from the same reconstruction and the other from the other reconstruction. The table gives **summed reductions in eye compression across 252 diagonal paths** at the middle work setting. Larger means more relief.

| Surface | Initial compression | Frontmost | Earlier contacts | Uniform | Own smoothed map | Other smoothed map |
|---|---:|---:|---:|---:|---:|---:|
| BodyParts3D atlas | 480.51 | 4.01 | 10.67 | 2.94 | 8.33 | 5.52 |
| UNC CT, threshold 1500 | 556.38 | 5.18 | 6.35 | 1.40 | 5.55 | 1.42 |

The large relative differences between strategies translate into small fractions of total compression. The earlier contacts yielded about **2.2% on the atlas and 1.1% on the CT**. On the atlas, the average centre of the frontmost selection was 14.08 units inward from the eye axis, compared with 2.90 for the contact selection. Both were about 25 units above the eye. On the CT the corresponding inward offsets were 16.09 and 13.92, at heights 19.65 and 17.64. These are centres of distributed edits. A single prominent point need not have either coordinate.

## When does the conclusion change?

* On the CT, increasing the budget to 40% of the region reverses the middle-setting result. The frontmost area then gives 8.14 units of relief and the contact selection 7.34. An area helpful at the margin can be a poor place to concentrate a large change.
* Moving the model eye forward four units on that CT reduces both middle-setting gains at the original budget to about 0.1. On the atlas, using its own eye surface instead of the reference sphere gives 3.86 versus 11.03. The atlas sphere shifted backward four units intersects the sampled surface, so that configuration is excluded.
* The smoothed map from the same reconstruction outperformed the transferred one in all 36 reported settings. This compares two geometries repeatedly. Thresholds 1300, 1500 and 1700 segment the same scan. Registration by eye centre alone may explain some of the transfer loss. The model also selects its map separately on each target surface, which gives it more information than the imported map.
* With the original budget, reference sphere and middle work, the contact selection reduced compression on 49 atlas paths and 51 CT paths. Total reaction at arrest **increased on 26 of those 49 and all 51**, respectively. The model does not resolve bone failure or brain motion. It cannot say whether the exchange was favourable overall.

## How to read the map

Each surface sample acts as a linear spring with stiffness equal to its grid cell area. The eye spring has stiffness 100. At fixed work, differentiate the sum of spring energies with respect to the forward advance of a cell. While the eye is engaged, the marginal reduction in eye compression equals **the cell's reaction divided by total reaction**. If the eye is already spared, forward advance cannot reduce its compression further. The point that hits first may bear little of the final load, and an early interception that already spares the eye earns no further credit.

The calculation sums those fractions over the training paths separately for each eye. Equal scores at the cutoff share the remaining budget. The smoothed rankings use Gaussian weights of width three in lateral and vertical coordinates. The transfer uses the atlas for all CT thresholds and CT1500 for the atlas. The finite edits are solved again at fixed work. They can recruit new cells. The best linear prediction in the output is an upper bound for the marginal problem only.

The region extends 20 units either side of the eye axis, 10–29 above it and at most 27 behind the reference apex. It can include neighbouring forehead and nasal structures. Each layout uses two eyes, lateral offsets −8, 0 and 8, seven vertical offsets from −12 to 12 in steps of four, and radii 12, 16 and 20. The contact centres are 18 apart. No path frequencies were fitted. The model fixes the head, ignores soft tissue over the bone and allows isolated cells to advance independently. The volume proxy is integrated surface displacement. Growth would impose constraints that these edits ignore.

## What this changes in the historical reconstruction

A community could keep boxing while changing how often a blow reaches the eye. It could also keep the same rules while faces change through growth, diet or ancestry. If eye protection affected who could keep working, the relevant inheritance might involve several dimensions of the orbit together. A study of prominent brows alone could miss that relationship. The opposite error would be to use a model built to reward added projection as proof that selection favoured it.

For the next comparison I would pair actual contact locations and gaze with eye position and the shape of the surrounding bone. I would also ask whether injured people kept their place in the crew. A society that supports an injured navigator changes the long-term cost of a blow without changing a single anatomical measurement.

## Reproduce

Follow the [atlas download instructions](ATLAS.md#replay) and run `sh replay_contactmap.sh /tmp/bp3d.zip` in this directory with curl, uv and Lean 4.36.0 via elan. The [runner](replay_contactmap.sh) uses the digest-checked [atlas](atlas.py) and [CT](rim.py) loaders. [Simulation](contactmap.py) · [output](contactmap.txt) · [tests](test_contactmap.py) · [Lean](ContactMap.lean). The tests compare marginal calculations with small finite edits and the existing solver with independent roots. Lean verifies the elementary ordering and force-share inequalities. It does not derive the mechanical model.

Output rows give surface, eye depth (None for the atlas eye), budget fraction and reference compression D. Next come baseline total, marginal gain for advancing the whole region, best marginal gain at budget using the test paths, then five values each for predicted relief, finite relief, paths helped, and paths helped with higher reaction. Strategy order follows the table. The centre rows give inward, upward and rearward offsets.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Only aggregate simulation results and code are distributed.
