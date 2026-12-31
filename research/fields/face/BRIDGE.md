# Can the rest of the face predict the fossil brow?

> **Working reconstruction · open for review.** AI-assisted reanalysis of archived measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fossil%20brow%20prediction). A larger series with reconstructed landmarks and independent measurements would be especially valuable.

[Did the whole face become more gracile together?](RIMS.md)

**The earlier fossils average 13 mm of projection over the eye. The largest value in the entire male reference sample is 11 mm.** A model using skull size, facial proportions and forehead shape comes close to the later fossil mean of 8 mm. It misses the earlier mean by about 5 mm.

This is why I would keep the arch itself in a reconstruction of facial evolution. It is tempting to explain the contrast by saying that larger faces simply needed more bone above the eyes. The relationships in this reference collection do little to support that account for these seven fossils. The earlier and later faces both combine dimensions that lie outside the reference data, so a different relationship during growth remains a serious possibility.

## How this changes the history

Imagine two communities whose members increasingly depend on crews, allies and specialised skills. One allows young men to earn standing through navigation or mediation. The other still requires a public fight. The incentives to protect the eye could differ even with similar diets, technology and overall body size. [Who actually takes the blows](ESTEEM.md) matters. Equally, a change in facial growth could alter both appearance and protection without any change in fighting.

I would keep three explanations in play.

* **Impact protection.** [Carrier and Morgan](https://doi.org/10.1111/brv.12112) connect facial reinforcement with fighting and changes in striking power. A conspicuous arch gives us a location to investigate. In [two surface models](TRANSFER.md), extra projection helped particularly for high contacts. Here the measurement is relative to the forehead. It cannot tell us how far the bone stands in front of the eye, how thick it is or how much force it transmits.
* **Display and social assessment.** A brow could affect how others respond to a person even if confrontations seldom become physical. [Work on Kabwe](https://doi.org/10.1038/s41559-018-0528-0) examines spatial and biting constraints and proposes a social role. Biting loads cannot settle the impact question. An association with social tolerance would also require evidence beyond facial measurements.
* **Growth and spatial accommodation.** The frontal bone has to connect the face to the vault. The distances used below leave out three-dimensional orientation, internal structure and developmental timing. An earlier growth pattern could require more projection at similar measured dimensions. The failure of a modern linear rule cannot exclude that possibility.

The fossil comparison spans places as well as time. None of these fossils tells us whether its owner swam regularly or who controlled access to a productive shore. My leading political distinction remains whether people could gain standing without personally taking blows. A local anatomical difference makes that question interesting. It cannot answer it.

## What the archive predicts

I used the [seven archaeological matches](LINKED.md) in the [Howells archive](https://volweb.utk.edu/~auerbach/HOWL.htm). The earlier three are from North Africa and the Levant, the later four from Europe and East Asia, following the [published grouping](https://doi.org/10.1086/677209). All are recorded male. Casts, restoration and uncertain links matter. I use the Skhul V original first and repeat the calculation with its cast. These are exploratory comparisons of a selected subset.

I fitted separate linear predictions for arch (SOS) and midline (GLS) projection using 1,368 records marked male from 30 collections in the main file. Sex assignment from the skull can select on the features under study. The seven targets come from the separate test file. Positive gaps mean greater earlier projection, in millimetres.

| Predictors | Predicted arch gap | Arch gap left over | Predicted midline gap | Midline gap left over |
|---|---:|---:|---:|---:|
| Observed gap | 5.00 | — | 3.17 | — |
| Size | −0.13 | 5.13 | −0.45 | 3.61 |
| Add face | −0.03 | 5.03 | −0.11 | 3.28 |
| Add forehead | −0.12 | 5.12 | −0.13 | 3.29 |
| Add profile and radii | −1.17 | 6.17 | 0.01 | 3.15 |

Size is the geometric mean of NOL, XCB and BBH. The face adds orbital height and breadth, interorbital breadth, cheekbone breadth and upper facial height. The forehead adds maximum frontal breadth, frontal chord and frontal subtense. The last row adds BPL, BNL, NAR, SSR, PRR, DKR, FMR and EKR. Each model has an intercept. Nearby measurements can share landmark errors.

For the forehead model, omitting each reference collection in turn leaves 5.06–5.18 mm of arch difference. Dropping one earlier and one later fossil leaves 3.77–7.18 mm. Using the cast leaves 5.16 mm with all seven. Even supplying the actual midline projection leaves 4.47 mm using the original. The pooled error when predicting held-out reference collections is 1.20 mm root mean square for the arch. That error cannot be transferred directly to fossils outside the training range.

## Could any mixture of reference faces match?

I allowed every reference record a nonnegative weight, with weights summing to one. For each fossil I asked how closely a weighted average could match all predictor dimensions simultaneously. With size alone all seven can be matched exactly. Adding the five facial dimensions leaves **zero exact matches**. Even the best match among the seven requires moving at least one predictor by 0.98 mm after rounding. More dimensions make exact matching harder.

I then matched the two **group means** separately on the nine size, face and forehead dimensions. The smallest possible maximum errors are 1.45 and 1.74 mm. At each tolerance below I deliberately chose weights to minimise or maximise arch projection. These are extreme possibilities within this archive, not estimates of sampling uncertainty.

| Allowed error per predictor | Earlier mean arch | Later mean arch | Possible earlier minus later |
|---|---:|---:|---:|
| 2 mm | 5.26–8.41 | 4.92–8.34 | −3.08 to 3.49 |
| 3 mm | 4.52–9.41 | 4.19–9.60 | −5.08 to 5.22 |

At 3 mm we can reproduce a 5 mm difference by making the later comparison unusually low. **We still cannot reproduce the actual pair of means, 13 and 8.** Even removing all matching restrictions leaves the earlier mean beyond the reference maximum. The tolerances are sensitivity choices, not estimates of measurement error. The procedure allows the same reference record in both groups and imposes no ancestry or developmental model.

## Reproduce

From this directory with curl, uv and Lean installed, run

~~~sh
set -eu
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python bridge.py > /tmp/bridge.out
diff -u bridge.txt /tmp/bridge.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_bridge
lean +leanprover/lean4:v4.36.0 Bridge.lean
~~~

[Source](bridge.py) · [aggregate results](bridge.txt) · [tests](test_bridge.py) · [Lean](Bridge.lean). [Input checks](archshare.py) pin both CSV digests. [Selection checks](linked.py) distinguish the Skhul entries. The optimiser checks its extreme scores against a separate bound computed from the fitted dual slopes. Lean verifies the weighted ceiling for rational mixtures and the rounded 2 mm gap bound conditional on the supplied limits. It does not certify the solver, measurement validity or any evolutionary explanation.
