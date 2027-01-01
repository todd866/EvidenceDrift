# How often does a two-way relationship look one-way?

> **Working reanalysis · open for review.** AI-assisted enumeration of partial views of three contemporary networks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hidden%20reverse%20links). The observation rules are hypothetical. All counts refer to recorded links.

Imagine a family that regularly receives fish and supplies labour. A survey of fish transfers alone could make the family look dependent. If labour and fish are both visible, the same relationship could look like exchange. Neither observation tells us what was owed.

In Wainwright, Alaska, two partial views each show **359 connected pairs, 49 of them linked both ways**. That leaves 310 apparently one-way pairs. In one view, 32 of those have a reverse link elsewhere in the archive. In another, 162 do. Even with the two visible counts exactly right, the fraction with a hidden reverse link could be 10% or 52%.

I chose this example for its wide gap. Three views have those counts. The two views share summary totals and may involve different partners. Here is how often similar ambiguity arises.

## Every choice of four layers

The [public networks](https://github.com/manlius/Alaska/tree/6f3803f855c8d7565076e224c33c69a6fd812067/Networks) from [Baggio and colleagues](https://doi.org/10.1073/pnas.1604401113) include households, crews and organisations. Each layer refers to an activity and resource combination. I keep all directed links in four layers and hide the rest. A pair counts as linked both ways if each direction occurs at least once, even in the same layer. This broader definition differs from the [partner swap analysis](ROLECYCLES.md), which specifically studied reversals across layers.

I grouped the 248,360 views by community, number of connected pairs and number linked both ways. For each group I measured the range of hidden reverse links among apparently one-way pairs. The fourth column counts views belonging to groups where this fraction spans at least 20 percentage points. The threshold is illustrative. The final column shows the smallest average absolute error achievable when predicting the **number** of hidden reverse links from those two counts and community alone.

| Community | Layers | Four-layer views | Views admitting ≥20 points of spread | Best mean error in pairs |
|---|---:|---:|---:|---:|
| Kaktovik | 37 | 66,045 | 58.1% | 6.82 |
| Venetie | 43 | 123,410 | 78.7% | 6.59 |
| Wainwright | 36 | 58,905 | 44.7% | 11.22 |

The range concerns possibilities. The mean error gives every view equal weight and uses the median hidden count in its group, even allowing the predictor to learn from the entire archive. Rare extremes can coexist with modest average errors. A predictor that knows which layers survived or which partners are visible has more information. These are limits on two summary counts, not on all reconstructions.

## What disappears first?

The next table pools pair appearances over all four-layer views. It gives the percentage of connected pairs detected, the percentage of fully recorded two-way pairs detected in both directions, and the percentage of apparent one-way links with a hidden reverse. The final column gives how many layers must be included to recover half the respective full counts on average under uniform sampling.

| Community | Pairs detected | Two-way pairs recovered | Hidden reverse among apparent one-way | Layers to recover half, pairs / two-way |
|---|---:|---:|---:|---:|
| Kaktovik | 20.7% | 11.4% | 31.0% | 13 / 17 |
| Venetie | 18.2% | 5.3% | 33.2% | 15 / 23 |
| Wainwright | 21.2% | 6.4% | 33.2% | 12 / 20 |

Loss can also inflate the **fraction** linked both ways if one-way pairs disappear faster. Among views retaining at least a quarter of all connected pairs, 3,341 of 19,861 in Kaktovik exceeded the full two-way fraction, compared with 143 of 26,895 in Venetie and 29 of 18,789 in Wainwright. Removing records can never create a new two-way pair.

The way evidence disappears matters. In Wainwright, keeping each directed layer record independently with probability 4/36 gives an expected 260 connected pairs and 12 two-way pairs. Keeping four whole layers gives about 258 and 19. Records in opposite directions within a layer survive together in the second calculation. Choosing the four layers with the most distinct pairs instead gives 532 and 25. None is a measured preservation process.

## What this changes on the Moroccan shore

Around 100,000 years ago, [a chain of separate meetings](TEMARAFAMILIES.md) could have linked four Moroccan Atlantic localities under one travel allowance. [The timing of visits](TEMARATIDES.md) could still prevent a reply before groups dispersed. A third possibility now deserves separate treatment. A reply could arrive on time through an activity invisible to the observer.

A one-way movement of shells, even if securely established, would fit several histories. People might have received shells for help given earlier, supplied information later or owed nothing in either direction. A change in the visibility of one activity could even change the apparent prevalence of two-way contact without any change in behaviour. The Alaska calculation shows the ambiguity in a network whose directions are already known. Archaeological traces seldom provide those directions directly. There is no basis here for applying a modern correction factor to ancient trade or for inferring why communication evolved.

## Calculation and replay

For L layers and a selection of k, a set of r layers is seen in C(L,k) − C(L−r,k) selections. Apply this to each direction and their union. Add the first two counts and subtract the union count to obtain the number seeing both. Summing over pairs gives the totals without assuming independence between pairs. A separate bitset enumeration verifies all three totals at k = 4 and finds the matched views. Link weights and links between copies of the same node are omitted.

Run `sh replay_hiddenreturn.sh` here with Python 3.10+, curl and Lean 4.36.0. [Replay script](replay_hiddenreturn.sh) downloads the pinned files into temporary storage. The [reader](crossreturn.py) checks their hashes. [Code](hiddenreturn.py) · [aggregate results](hiddenreturn.txt) · [tests](test_hiddenreturn.py) · [Lean](HiddenReturn.lean). Lean checks that any single integer estimate for the opening example misses at least one endpoint by 65 pairs or more, and that deleting layers cannot invent a two-way relationship.
