# When the same partners meet across several activities

> **Working reanalysis · open for review.** AI-assisted analysis of three public Alaska networks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Alaska%20partner%20overlap). Only aggregate counts are reported. Simulated partnerships are hypothetical.
[What survives a partial record?](HIDDENRETURN.md) holds partnerships fixed and varies which activities an observer sees.


At a landing, some of the people who share a catch may also help repair equipment, provide fuel or join a later hunt. If people repeatedly work with the same partners, many pairs may have something flowing both ways even when each mostly plays the same role.

**Wainwright had 195 pairs linked both ways across different activities or resources. Reassigning partners while preserving each participant's counts gave about 158. Yet among pairs with an opportunity for this pattern the observed fraction was lower, 34% against 38%.** Inland Venetie showed the same combination. Coastal Kaktovik had fewer such pairs than in the simulation. These three networks give little basis for a simple coastal gradient.

## Who had the opportunity?

[Baggio and colleagues](https://doi.org/10.1073/pnas.1604401113) studied subsistence networks including households, crews and organisations. The [supplement](https://www.north-slope.org/wp-content/uploads/2022/04/Baggio_et_al._2016_PNAS_Sharing_Networks_Arctic_Alaska_Multiplex_Social_Ecological_Networks_Alaska_2016.pdf) describes contributions, sharing and cooperation. Each layer combines a resource and a relationship type. A change of layer can mean a change in either. The numeric files do not establish that one particular fishing crew paid a particular supplier in food.

Start with pairs connected in at least two layers. Exclude any pair linked both ways within even one layer. Of the remaining eligible pairs, count those with a link in one direction in one layer and in reverse in another. No date establishes a sequence. Each pair counts once regardless of weight.

| Community | Observed both ways / eligible | Observed fraction | Mean counts after swaps | Pooled swap fraction |
|---|---:|---:|---:|---:|
| Kaktovik | 68 / 297 | 22.9% | 76.5 / 277.2 | 27.6% |
| Venetie | 88 / 267 | 33.0% | 69.9 / 181.4 | 38.5% |
| Wainwright | 195 / 572 | 34.1% | 157.6 / 412.7 | 38.2% |

At the simulated fraction, 572 eligible pairs would give about 218 reversals in Wainwright. The observed 195 sits below that benchmark even though it exceeded every simulated raw count. This arithmetic separates how many partners overlap across layers from how often their roles reverse. Eligibility itself changes with the partnerships. The fractions do not estimate the effect of working together on repayment.

## What changes if we keep the actual partners?

An [earlier calculation](CROSSRETURN.md) gave each occupied one-way layer a fair coin flip for direction. That ignores the possibility that some participants consistently supply a resource while others receive it. Here we retain each node's incoming and outgoing counts within each layer and leave every within-layer mutual pair intact.

First hold the undirected partners fixed too. A one-way link can reverse only if a directed path leads back from its recipient to its sender in that layer's one-way graph. To see why, the set of flipped links must lose and gain the same number of outgoing links at every node. Such a set decomposes into directed cycles. Conversely reversing an entire cycle preserves the counts.

| Community | Fixed directions / one-way layer links | Pairs forced both ways by fixed links | All feasible counts of pairs linked both ways across layers | Configurations |
|---|---:|---:|---:|---:|
| Kaktovik | 1,523 / 1,537 | 68 | 68, 70, 72 | 12 |
| Venetie | 1,243 / 1,261 | 83 | 85–90 | 20 |
| Wainwright | 2,414 / 2,433 | 191 | 194–199 | 60 |

The third column counts specific pairs guaranteed to have opposing directions. The minimum total can be higher because some other pair must also qualify, even if its identity changes. I enumerated all balanced subsets of the reversible links in each layer and combined the layer choices. In Wainwright there are only 19 reversible links. This near certainty follows from what we held fixed. Those partnerships and role counts could themselves have arisen through exchange, geography, kinship or survey design.

## Let partners change

For the first table, within each layer replace A → B and C → D with A → D and C → B. Reject self-links, unchanged proposals, duplicates and new mutual links. Existing mutual ties stay put. Count rejected proposals as steps. Each of three walks starts at the observations, attempts 20 swaps per one-way link, then records 50 states spaced by two more attempts per link. Seeds are 17, 43 and 91. Fractions pool counts over the 150 states.

This gives a comparison with feasible rewired networks. Draws within a walk can be correlated. We have no proof of mixing or access to every configuration. Swaps ignore amounts and may join partners separated by real social or geographic barriers. Results describe the recorded network, including any omissions.

## Why this matters for a lost shore

A person deciding whether to help land a catch might already know the crew from several other activities. A public distribution could update expectations across all of them. A second history could produce the same overlap through proximity and repeated specialisation, with little deliberate signalling. Even a detailed map of opposite flows leaves both possibilities open.

The useful distinction is between the reach of a catch, the set of relationships through which it travels and the decisions it changes. [Households outside the hunt](../diversity/WHALESHARES.md) can distribute food. [A visible transfer](RECEIVERCHANGE.md) can help someone forecast later behaviour. These are separate observations. None identifies who held authority at an ancient landing.

## Replay

Run `sh replay_rolecycles.sh` here with CPython 3.12, curl and Lean 4.36.0. [Replay](replay_rolecycles.sh) fetches the [pinned archive files](https://github.com/manlius/Alaska/tree/6f3803f855c8d7565076e224c33c69a6fd812067/Networks) into temporary storage. The [shared reader](crossreturn.py) checks hashes and discards links connecting a node to itself across layers. [Analysis](rolecycles.py) · [output by seed](rolecycles.txt) · [tests](test_rolecycles.py) · [Lean arithmetic](RoleCycles.lean). Tests exhaust all four-node orientations with missing edges and check swap invariants. Lean verifies the count and fraction comparisons given pooled totals.
