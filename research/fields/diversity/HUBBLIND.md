# Which hub predicts a missing region?

> **Working reanalysis · open for review.** AI-assisted comparison of ancient population summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Predicting%20missing%20regions). An independently assembled southern sample would be especially useful.

[Which missing southern groups could change the map?](HUBSOUTH.md)

**The Iranian uplands predict a typical sampled group better. The Levant predicts a typical occupied region better.** In twelve ways of dividing the map, the uplands lead eleven times under the first rule and the Levant leads eleven times under the second. Both rules score exactly the same predictions. Giving regions equal influence during fitting as well puts the Levant first on all twelve grids.

This changes how much weight I would put on the [apparent Gulf advantage](HUBTIME.md). [Vallini and colleagues](https://doi.org/10.1038/s41467-024-46161-7) propose a Persian Plateau hub between roughly 70,000 and 45,000 years ago. Their evidence also includes environmental modelling. Here we test one geographic interpretation of their genetic summaries. The oldest group mean in this analysis is only 35,208 years. A later dispersal can produce a real geographic pattern at a different location.

![Centres chosen without one region fall south of the sampled groups. Equal weighting of regions changes the ranking of prediction errors.](hubblind.png)

## What changes when a region gets one vote?

We use 54 ancient groups with estimated West Eurasian component above 75%. Each group has a corrected measure of allele sharing with Kostenki14, called KB. We hide one occupied block, estimate KB from the other groups and predict the hidden values. We repeat until every group has been held out once. Lower root mean squared error is better. Units are standard deviations of KB across all 54 groups.

| Predictors on the unshifted 10° grid | Equal groups | Equal regions | Equal regions during fitting too |
|---|---:|---:|---:|
| Age | .735 | .932 | .903 |
| Age and latitude and longitude | .652 | .886 | .874 |
| Age and distance from a newly selected centre | .608 | .924 | 1.018 |
| Age and distance from Iranian uplands | .594 | .891 | .993 |
| Age and distance from Hormuz | .620 | .923 | 1.007 |
| Age and distance from Levant | .686 | .818 | .864 |

One block at 30–40° N and 30–40° E supplies 15 of 54 groups. Seven of the fourteen occupied blocks supply one group each. A singleton has fifteen times the influence of a group in the largest block under regional scoring. In the block at 50–60° N and 40–50° E, one group accounts for about **42%** of total squared prediction error for the uplands (8.042 of approximately 19.08 standardised units). The Levant also struggles there (5.960). Equal regional weighting gives sparse areas a voice and amplifies individual outliers. Neither scheme recovers actual population density or the missing coast.

## How far does the map reach?

On that same grid all fourteen fitted centres lie south of the southernmost ancient group (30.42° N). The nearest training group is 578–1,751 km away, depending on the fold. The circles in the figure grow with repeated selection. The dotted line marks the southern limit of observations.

Forbidding the search from going south of that limit raises group error only from .608 to .618 and improves regional error from .924 to .893. This sensitivity uses the full sample's latitude limit, so it is descriptive. A fitted point in Arabia can summarise the direction of a gradient seen from the north even if no sampled group lived nearby.

The geographic information is useful. With groups weighted equally, searching for a centre beats a latitude–longitude plane on all twelve grids. With regions scored equally, the plane often does better. For a history of exchange between coastal and upland communities, the missing observation is how the gradient behaves **across** the proposed centre. Does it reverse on the other side, continue in one direction, or break into several local patterns? A northward sample alone can leave those histories close together.

## Choices and limits

- These are new prediction tests. We reuse [the input reader and route model](oahub.py) on Supplementary Data 2 and 11, with a −80 m sea threshold, fivefold water cost and half-degree grid. The three fixed examples come from [our earlier comparison](HUBPOWER.md) and benefited from prior inspection of these data. Only the free search selects its centre afresh in each fold, among land cells within 2,000 km of a training group.
- We fit an intercept and log(1 + age in millennia). The plane adds latitude and longitude. Each radial model instead adds distance with a nonnegative coefficient. We choose the free centre by greatest reduction in training squared error after accounting for age. Alternative linear age and four age bands retain the upland versus Levant reversal on the main grid. Omitting age removes it. Age adjustment can also absorb a genuine expansion through time.
- We use 5°, 10° and 15° blocks with zero or half-block shifts independently in both directions. Each region's loss is its mean squared error. We average losses before taking the square root. Balanced fitting gives each training group weight inverse to its block's group count. Blocks differ in area. Nearby groups can straddle boundaries. The twelve layouts reuse observations and provide no independent replication.
- The held-out quantities are published group summaries. Their upstream ancestry estimates, reference choices and sample selection remain fixed. This cannot tell us where technology originated, how many people lived on exposed shelves or whether one population controlled exchange.

## Reproduce

Run `sh replay_hubblind.sh` here with curl, uv and Lean via elan. The [script](replay_hubblind.sh) fetches both inputs and [the reader](oahub.py) verifies their hashes. [Code](hubblind.py) · [all folds on the main grid and sensitivity results](hubblind.txt) · [tests](test_hubblind.py). [Lean](HubBlind.lean) checks when a positive slope improves the scaled training loss. The tests check that hidden outcomes cannot influence fitting, the distance filter uses training locations, and weighted regression agrees with repeated observations.
