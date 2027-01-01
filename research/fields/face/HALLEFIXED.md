# Which bone did we measure?

> **Working simulation · open for review.** AI-assisted comparison using one open micro-CT scan. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Matched%20brow). The results concern static strain under model forces.

**Changing the measurement sites alone reversed 125 of 231 comparisons** in one reconstruction of the Halle skull. Most of those changes occurred before including any directly stiffened bone. The measurement choice matters even if the question is limited to the effect on surrounding material.

The [previous comparison](HALLEFRONT.md) found that the apparent benefit of distributed brow reinforcement changed with the threshold used to recognise bone. Each reconstruction had a different set of gaps between front and rear bone. Following a ray to the last occupied brick beyond a gap could lead to different bone or no qualifying measurement at all.

## One structure, four ways to take the reading

Take the strictest threshold, with four faces held at common support nodes. Keep the structure, force and reinforcement exactly the same throughout. Split one unit of force among three brow patches in every combination of five-percentage-point increments. Each column of counts below describes the same 231 hypothetical load splits. They have no assigned probability.

| Rear sites included | Bricks | Splits with lower strain after reinforcement | Changed signs since previous row |
|---|---:|---:|---:|
| Same sites on all reconstructions, outside every distributed plan | 33 | 54 | — |
| All sites on this reconstruction outside every distributed plan | 76 | 119 | 65 |
| All sites outside the plan actually applied | 83 | 139 | 20 |
| Include directly stiffened sites too | 95 | 179 | 40 |

The first 85 switches came from adding unmodified sites. The last 40 came from adding 12 directly stiffened sites. Each switch favoured reinforcement. With only the end faces held, the change from the first to last reading affected just 11 splits. The table describes one order of adding sites. A different order could assign a switch to a different step.

## What remains when the sites stay fixed?

For the same 33 rear bricks, distributed reinforcement reduced strain in the following numbers of force splits. I used the same loaded nodes, stiffened bricks and support locations across thresholds within each row.

| Supports | Keep ≥ 3/8 bone | Keep ≥ 1/2 bone | Keep ≥ 5/8 bone | Reduced in all three |
|---|---:|---:|---:|---:|
| Ends | 227 | 228 | 220 | 218 |
| Four faces | 192 | 195 | 54 | 54 |

At 25% of force on each side and 50% in the middle, fixing four faces gives changes of −0.45%, −0.60% and +2.06% in order of increasing threshold. With only the ends held the same changes are −0.77%, −1.34% and −1.67%. The threshold can change the conclusion even when the observer follows exactly the same material. How that material connects to the supports matters too.

One other choice has a large effect. Let each reconstruction select its own 323 bricks to reinforce while continuing to measure the same 33. At the middle threshold with four faces fixed, the count of reductions barely moves, from 195 to 193. Yet **74 force splits change sign**. A stable tally can hide substantial disagreement about which contacts benefit.

## How to reproduce the comparison

Use Thomas Kirchner's [Halle skull segmentation](https://doi.org/10.5281/zenodo.6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [previous level 52 alignment](HALLEFRONT.md). Each reconstruction uses the same micro-CT scan and a different minimum fraction of occupied fine voxels in a coarse brick. The three models contain 14,409, 11,012 and 7,903 bricks. The main reinforcement adds 20% to elastic modulus in the 323 bricks selected on the strictest model by average strain energy share under three original patch loads. Only 88 bricks appear in all three independently selected patterns.

I retained the 104 front nodes found at identical coordinates in all three models, with 37, 30 and 37 per patch. Divide each patch force equally over those nodes. I held only nodes present on the corresponding cut faces of the strictest model, 471 on the ends or 1,487 when including the other two faces. This leaves some additional boundary nodes free on the denser models. These choices allow exact matching at the cost of a new contact and support model. The pressure pattern is imposed throughout. The earlier linked pads allowed redistribution and used 135 nodes. This experiment cannot apportion the earlier pad result among individual causes.

The outcome is the root mean square of positive maximum principal strain at brick centres. I combine the strain tensors from the three unit loads before calculating principal strains. Negative changes indicate a decrease relative to the same reconstruction without any extra stiffness. In every case, displacement weighted by applied force decreased. That is expected from adding stiffness under a prescribed force and does not guarantee a decrease in local extension.

The [script](hallefixed.py) computes the [full table](hallefixed.txt). Run `sh research/fields/face/replay_hallefixed.sh` with curl, uv and elan. The [runner](replay_hallefixed.sh) also accepts an absolute path to the original segmented NRRD and verifies its hash. [Tests](test_hallefixed.py) cover force normalisation, strain superposition, sampling and counts. [Lean](HalleFixed.lean) checks when adding measurement sites can reverse a comparison of sums of squares and the minimum number of sign changes implied by two counts. It does not certify the CT model.

These are alternative descriptions of one prepared skull. The common sites need not cover the same anatomical structure across people. The experiment measures neither fracture nor the condition of an eye or brain. For an evolutionary account of fighting, a useful next distinction is whether an observed change lowers deformation in an independently identified vulnerable region or merely lowers the average over the structures that happened to be measurable.
