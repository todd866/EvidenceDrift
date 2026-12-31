# How much could one misplaced cave change the history of climate?

> **Working reconstruction · open for review.** AI-assisted comparison of published climate estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Climate%20rank%20comparison). The unrounded midpoint file used for the published tests would help resolve the differences below.

[Did the sea provide more when the land provided less?](HARVEST.md)

A household could depend on visitors for news of rain far inland while knowing exactly when the local tide would turn. Another could find plenty of food in an average year but be stranded when flood, surf and poor hunting coincided. For either household, it matters whether alternatives fail together. A regional average tells us only part of that story.

After finding a [location discrepancy at Bizmoune](RANGES.md), I asked how much that cave could influence the contrast between eastern and northwestern African Middle Stone Age occupations. **Changing all five of its climate estimates for each variable to any values whatsoever cannot reverse the direction of any of the five full-sample rank comparisons.** That leaves considerable uncertainty about the cave itself and about conditions at a particular time.

## What survives a change of location?

[Timbrell and colleagues](https://doi.org/10.1038/s41598-025-95573-y) compare climates modelled at the midpoint dates of 59 eastern and 106 northwestern occupations. Compare every eastern value with every northwestern one. Score one when the eastern value is higher and half for a tie. Equal rank corresponds to 3,127 of 6,254 points.

| Modelled quantity | Published S2 | Recount from S1 | Possible recount after replacing Bizmoune |
|---|---:|---:|---:|
| Mean annual temperature | 4,425 | 4,423 | 4,179–4,474 |
| Annual precipitation | 5,954 | 5,957 | 5,666–5,961 |
| Temperature seasonality | 72 | 94 | 65–360 |
| Precipitation seasonality | 2,689 | 2,635 | 2,535–2,830 |
| Net primary productivity | 6,246 | 6,246 | 5,951–6,246 |

For the last column I hold every other printed value fixed. Bizmoune can affect only 5 × 59 = 295 comparisons. Even starting from the S2 scores alone, the closest one to equality is 438 points away. This argument assumes the same sample and a location change affecting only those five rows. It protects the direction, leaving the size, significance and local ecology open. I could not retrieve the underlying climate grid from Zenodo during this check. These bounds require no estimate of the climate at the alternative location.

## Where the recount differs

I matched all 223 [occupation entries](https://osf.io/download/g3x6w/) in order to [supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11971293.1/41598_2025_95573_MOESM1_ESM.docx), allowing three spelling variants. I used the occupation file's regions throughout, including one Contrebandiers row labelled V in S1. The [archived R code](https://osf.io/download/mb4gd/) keeps the first record for each site and rounded younger age endpoint. That gives the published sample sizes. Using the site and both exact endpoints instead gives 174 entries.

Eight groups under the script's rule contain different printed climate values. I let any member be first, separately for each variable. Taking the lowest eastern and highest northwestern values minimises the score. Reversing those choices maximises it. The resulting intervals for precipitation, temperature seasonality and precipitation seasonality still exclude S2. None of those three has a cross-region tie at the printed precision in the original order. For annual temperature alone, breaking printed ties can bridge the difference.

For precipitation seasonality the article reports p = .091. The recount gives approximately .095 using the continuity and tie corrected two-sided normal approximation. Substituting S2's 2,689 into that calculation with the same tie correction gives .137. All three are above .05. Different intermediate files or decisions about which occupation to retain could matter. The discrepancy does not identify a cause, and I would keep the broad regional findings.

## Which landscape is relevant around 100,000 years ago?

The table shows the share of comparisons in which the eastern estimate is higher, splitting ties. Each site pair receives equal weight, averaging over retained rows within that pair. Each row keeps its own modelled midpoint climate throughout.

| Included occupations | Eastern / northwestern sites | Annual rainfall | Rainfall seasonality | Temperature seasonality | Productivity |
|---|---:|---:|---:|---:|---:|
| Full retained set | 36 / 21 | 93.6% | 45.4% | 2.5% | 99.9% |
| Age range touches 95–105 ka | 12 / 9 | 94.1% | 55.1% | 2.7% | 100% |
| Midpoint inside 95–105 ka | 2 / 6 | 75.0% | 73.6% | 0% | 100% |

The middle row can include climate estimates well outside the window. The last row depends entirely on Mumba and Omo on the eastern side. I would give little weight to the apparent reversal in rainfall seasonality. These subsets change geography and sampling along with time. They cannot establish a historical reversal.

**For a reconstruction of attractive habitats, I would separate terrestrial productivity from the security of a food supply.** The strong productivity contrast gives a reason to take rich inland alternatives seriously. It tells us little about the value of a rocky shore when terrestrial foods failed, how far people could travel or whose permission they needed. Neither region corresponds to a single habitat. A sharper comparison would pair an inland catchment with an accessible shore and ask how often the two could support the same households through a bad season.

## Reproduction

Run `sh research/fields/ecology/replay_climate.sh` with Python 3.10+, curl, sha256sum and Lean 4.36.0. [Replay](replay_climate.sh) pins the input files including the R script for inspection. [Python](climate.py) implements the selection and comparisons directly. [Output](climate.txt) numbers quantities from zero in table order. [Tests](test_climate.py) check scoring and extrema. [Lean](Climate.lean) checks the conditional direction bound in half-points. The climate extraction and age permutations are outside this reproduction.
