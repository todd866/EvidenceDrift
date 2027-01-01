# Does the projecting side of a brow cover more empty space?

> **Working simulation · open for review.** AI-assisted analysis of one public CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20gap%20mapping). Independent anatomical labels of the air spaces would help most.

In one head, the more projecting of two patches covered more dark gaps in **23 of 25 comparisons**. That looks like a strong clue about what lies under the surface. But a small change in how we measure projection cuts the count to 12. Requiring a longer dark gap instead cuts it to 13. The apparent relationship depends on both the viewing direction and the kind of space we count.

This matters for interpreting a fossil brow as an adaptation to fighting. A projecting arch could [intercept contact before the eye](RIM.md) while enclosing a relatively fragile outer wall. In [physical impact experiments](BROWSINUS.md), the presence of a frontal sinus under the contact patch was associated with higher estimated fracture risk. Applying that result to a fossil would require locating the cavity and the contact. Here I ask how much the surface and an intensity threshold can tell us about the interior.

## Two measurements on the same scan

I used the [UNC cadaver head CT archived by Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. The [previous paired contact model](BROWPAIRS.md) uses files 29–36, columns 70–146 and rows 30–85, with spacing 1 × 1 × 2 in grid units. I retained the largest face-connected component above 1,500 in the raw scan. On each of 616 front-to-back lines I looked for at least three consecutive samples below 500 bracketed by retained material. This flags 280 lines. A flag can reflect several kinds of gaps or imaging effects. There is no independent segmentation of the frontal sinuses here.

I paired local surface node columns x and 77 − x for x from 10 to 34. These are geometric reflections about the crop centre, with no anatomical registration. A patch covers five slice nodes and a variable number of column nodes. Its projection is the mean forward position. Its gap score averages the four adjacent lines at each node, so edge lines get less weight. A tie counts toward neither direction.

| Patch width in nodes | More projecting patch covers more gaps | After correcting for slope 0.04 | More compliant patch covers more gaps |
|---:|---:|---:|---:|
| 5 | 25 / 25 | 11 / 25 | 23 / 25 |
| 9 | 23 / 25 | 12 / 25 | 21 / 25 |
| 13 | 21 / 25 | 11 / 25 | 21 / 25 |

The slope check subtracts 0.04 times the distance between patch centres from the lower-column patch's lead. It changes only the reference plane for projection. The loads, tissue geometry and gap scores stay fixed. With a five-sample minimum gap at width nine, the corresponding counts are 13, 22 and 11. The apparent effect of the slope itself changes direction. All these patches overlap extensively within one head.

## Keep the front and the bone budget fixed

I moved the retained voxels on selected depth lines forward until they formed a continuous stack behind their original front. Every layout preserves the material count on **each** line and the position of every front node. This changes rear boundaries and can remove a second wall. It is an artificial rearrangement. It does not simulate how a sinus grows.

The static model applies one unit of force uniformly across a patch along the scanner depth axis. Compliance is mean displacement in that direction per unit force. Lower compliance means less displacement. For each of 50 patches at width nine I compared three changes with the original geometry.

| Lines packed | Newly occupied voxels | Median change in compliance | Patches with increased compliance |
|---|---:|---:|---:|
| Flagged only | 686 | −19.26% | 7 / 50 |
| Remaining only | 333 | −17.67% | 0 / 50 |
| All | 1,019 | −29.98% | 0 / 50 |

Packing changes 415 of 616 lines. The remaining group includes shorter and less dark gaps, and many lines already continuous. Its effect approaches that of packing the flagged lines even though it relocates fewer voxels. Group locations, spans and proximity to supports differ. Dividing by voxel count would give a poor estimate of the effect of moving one voxel.

The effects also interact. At each patch I took the change after packing every line and subtracted both separate changes, all relative to the same original compliance. The largest absolute difference was **11.88 percentage points**. This calculation uses each patch separately before summarising. It cannot be recovered by subtracting the medians in the table.

The mechanical ranking changes with segmentation. With a bone threshold of 1,300, packing flagged lines had the larger absolute effect at 36 of 50 patches. At 1,500 it did so at 28 and at 1,700 at 18. The central result therefore gives little reason to treat the darkest gaps alone as the mechanically important part of the brow.

## Implications for reconstructing a face

A conspicuous brow might indicate the point that first meets an object while giving little information about the arrangement that resists the next increment of load. In this example even a perfect record of the outer surface and local material budget would leave room for several mechanical responses. A reconstruction of social competition from skeletal remains would also need evidence about contact direction, frequency, injury consequences and alternative developmental histories. This static calculation cannot identify a history of fighting, predict fracture or establish that a lighter skeleton improved swimming.

## Reproduce

Run `sh research/fields/face/replay_browair.sh` from the public root. [Replay](replay_browair.sh) pins dependencies. The [reader](rim.py) checks the source hash. The [solver](browpairs.py) uses eight-node bricks with unit Young's modulus and Poisson ratio 0.3. Central supports fix column nodes at or outside 1 and 76. The wider support check uses 3 and 74. Each solve checks force balance, free-node residuals and reciprocity.

The [analysis](browair.py) combines unit loads on individual columns by linear superposition. [Tests](test_browair.py) compare against direct patch solves on a synthetic slab, check corner weights and require two walls around a gap. [Lean](BrowAir.lean) checks that selecting either of two equal-count layouts on each line preserves the total. The code checks the count and front invariants on the actual arrays. [Results](browair.txt) include all nine settings. No CT images are redistributed.
