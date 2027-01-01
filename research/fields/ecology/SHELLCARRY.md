# A shell sample can miss a food and still make a harvest look more varied

> **Working reanalysis · open for review.** AI-assisted calculations from [Bird and Bliege Bird (1997)](https://www.sciencedirect.com/science/article/abs/pii/S0305440385700957), Table 1. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Meriam%20shells). A check against a typeset copy of the cowrie row would be welcome.

**Six Meriam households in the Torres Strait left no Tridacna shells in the residential sample, though researchers recorded 6.15 kg of flesh from that genus on gathering trips by household members.** The shells missed one of the nine genera. Yet they made the remaining harvest look so evenly divided that its effective number of genera rose from 3.44 to 5.25.

The comparison catches a distortion before any beach is submerged. Opening a heavy clam near the water can leave a meal at one place and its most durable trace at another. Even if the residence survives intact, someone excavating it might underestimate how heavily the harvest depended on a few foods.

## Two meanings of variety

Between 24 March and 4 July 1994 the researchers asked six households to put shells from animals brought home whole into containers. They compared flesh estimates based on those shells with edible mass collected during observed trips. The focal observations cover only a sample of trips. The two columns cannot be divided to estimate the proportion of each catch brought home. Sharing, household recording and the timing of observations may also affect the comparison.

| Basis for edible mass | Genera present | Hippopus and Tridacna together | Effective genera |
|---|---:|---:|---:|
| Residential shells, reported estimates | 8 | 9.8% | 5.25 |
| Residential shells, recomputed from ratios | 8 | 10.2% | 5.30 |
| Observed gathering by household members in the same period | 9 | 62.0% | 3.44 |
| All 91 focal follows in the paper | 9 | 67.0% | 3.45 |

The effective number is one divided by the sum of squared mass fractions. Four equally abundant genera score four. If one supplies almost everything the score approaches one. Removing both giant clam genera from each calculation still leaves 4.50 effective genera at home versus 2.02 on the household follows. The difference extends beyond the missing shells of Tridacna.

The two observed harvest compositions differ by 9.3 percentage points in total variation distance. The residential reconstruction and household follows differ by 53.6 points. That is the minimum percentage of a common total one would have to move between categories to match the two compositions. The larger set of follows includes the household sample, so the first comparison is descriptive and partly overlapping.

## Check the conversion

I transcribed the [available table text](https://www.researchgate.net/publication/248579161_Contemporary_Shellfish_Gathering_Strategies_among_the_Meriam_of_the_Torres_Strait_Islands_Australia_Testing_Predictions_of_a_Central_Place_Foraging_Model). Multiplying shell mass by the flesh-to-shell ratio reproduces eight rows to within 5 grams. For Cypraea, 10.55 kg times 0.278 gives 2.933 kg against 3.46 kg reported. The ratio also appears in Table 2. Text extraction, a different conversion or a transcription issue could matter. Recalculating all rows moves the clam estimate just above 10%. The household follow rows sum to 31.792 kg compared with a printed 31.788 kg. I used the row sums throughout.

## How large a change would erase the ordering?

Allow every positive mass to vary independently in each of the two household columns, keeping zeros at zero. At ±30%, the least diverse residential reconstruction still scores 4.245 against at most 4.136 for the observed harvest. At ±35% the ranges overlap. These are deliberately chosen stress tests. Missing a genus entirely or systematically overlooking a class of trips lies outside this exercise.

For the minimum I checked every combination of low and high endpoints. Holding the other masses fixed, the effective number has no interior minimum as one mass varies. For the maximum, free masses share a common level equal to the sum of squares divided by total mass. Clip this level to each allowed interval. The code checks every possible split into lower, free and upper values, including the case where all positive masses can be equal. The tests independently recover the maxima by bisection.

## Implication for the Cape around 100,000 years ago

At [Klasies River](CAPEHARVEST.md) the surviving deposits differ in how strongly two taxa dominate. One possible history involves a group switching where it opens particular foods as tides, travel and camp locations change. Another involves changes in prey availability and gathering itself. Both can occur within the same community. A group that knows many reefs could concentrate on one harvest yet leave a fairly even residential deposit. A narrow shell list and an even distribution of mass can coexist.

The Torres Strait observations give a direction of bias worth checking, with no numerical correction transferable to the Cape. Klasies counts and shell weights measure different quantities from flesh mass. Neither assemblage identifies how many specialists gathered the food, who ate it, or who held rights to the shore. A much later [Red Sea example](BURIEDSHORE.md) adds a separate filter when the processing place itself is buried.

## Reproduce

Run `sh replay_shellcarry.sh` here with Python 3 and Lean 4.36.0. [Code](shellcarry.py), [output](shellcarry.txt), [tests](test_shellcarry.py) and [replay](replay_shellcarry.sh) use aggregate inputs. [Lean](ShellCarry.lean) checks the original ordering and a clam fraction bound at ±25%. The replay cannot independently check the manual transcription.
