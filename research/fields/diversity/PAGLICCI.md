# Did families at Paglicci change how they moved?

> **Working reanalysis · open for review.** AI-assisted check of published tooth summaries and terrain. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Paglicci%20mobility). Dated local baselines and links between teeth from the same person would help.

**The isotope shift survives a change in how we count the evidence. Its social explanation remains open.** Three later baby teeth from southern Italy have higher average strontium ratios than every earlier tooth in the study. But much of the rise began among the earlier groups. A community that changed where it obtained food, a shift in where families lived and the arrival of new families could all change the record.

[Lugli and colleagues](https://doi.org/10.1038/s41559-019-0900-8) propose that Gravettian people sent parties from a relatively stable camp and that later Epigravettian families moved camp more often. They also describe a rise over time and variability along individual teeth. Our comparisons below isolate the period averages. A step at the cultural boundary is our simplified benchmark.

## What was measured together?

The [study, Tables 1–2 and Fig. 2](https://flore.unifi.it/retrieve/84420575-7142-4286-83e5-c522acc6b841/Lugli%20et%20al%202019%20Strontium_and_stable_isotope_evidence_of_human_mob.pdf#page=3) gives three distinct sources of evidence.

* Paglicci 25 had marine shells at burial. Both Paglicci 12 and 25 have collagen carbon and nitrogen measurements compatible with several protein sources. An [early mitochondrial study](https://pmc.ncbi.nlm.nih.gov/articles/PMC164492/) reports sequences for both. [Our archive comparison](HUBARCHIVE.md) includes genome-wide evidence for PA12.
* None of the 14 strontium teeth carries either burial ID. Their crowns record periods spanning parts of pregnancy and infancy. The study also measures collagen from PA85 and PA89, neither listed among the 14.
* A shell can travel through gifts or exchange, food can arrive from a distant catchment, and families can move. We cannot assign one person's lifetime route from those three records.

## The statistical result holds up

The 61 laser measurements come from 14 teeth. The authors flag possible shared individuals within layers 20d and 21c. We gave each tooth equal weight, then averaged teeth within each of 11 layers. Using published tooth means, counts and twice the standard deviation, we reconstruct F = 20.275 for the original four-period comparison, close to the printed 20.3.

| Unit | Early Gravettian | Evolved | Final | Early Epigravettian | F |
|---|---:|---:|---:|---:|---:|
| Laser spot | 0.70808 | 0.70847 | 0.70890 | 0.70927 | 20.28 |
| Tooth | 0.70807 | 0.70844 | 0.70880 | 0.70926 | 20.66 |
| Layer | 0.70807 | 0.70841 | 0.70880 | 0.70926 | 33.83 |

Rounding the input means can change the last digit. The nominal tooth and layer ANOVA probabilities are about 0.00013 and 0.00015. Temporal dependence and unequal spreads limit this interpretation. Under exchangeable labels only one of 165 possible sets of three layers has a mean as high as the latest three. Restricting the comparison to the two immediately adjacent periods leaves just five layers and one such set in ten. That difference shows how much the earlier record contributes.

## Is there a distinct break?

We held out one layer at a time and fitted four regressions to the remaining ten. Errors are in units of 0.00001 in ⁸⁷Sr/⁸⁶Sr. Ordered ranks give equal spacing to successive sampled layers regardless of elapsed years.

| Predictors | Root mean square error | Mean absolute error |
|---|---:|---:|
| Constant | 49.43 | 43.69 |
| Cultural boundary alone | 28.41 | 20.62 |
| Layer rank | 18.14 | 15.68 |
| Rank and boundary | 19.06 | 14.17 |

Rank improves both errors over the boundary alone. Adding the boundary helps one metric and hurts the other. The best single split fitted to all layers falls between 20d and 19a, within the Gravettian. These tiny comparisons cannot date a transition. A change in the variability within teeth could still matter even if means changed gradually.

## Would more seafood suffice?

The authors' broad local interval of 0.7080–0.7088 includes 10 of 11 earlier tooth means and none of the later three. The observed modern plant range includes eight earlier means, the observed rodent range five. Those narrower reference sets serve as sensitivity checks.

Taking 0.70920 as an illustrative seawater value, mixing it with the local interval cannot reach the three later means of 0.70921, 0.70928 and 0.70930. Weights here represent contributions of ⁸⁶Sr, so they cannot be read as dietary shares. **All three reported two-standard-deviation bands include 0.70920.** They describe within-tooth spread. Seawater is approximate and actual foods can differ. This limits a simple mixing story at the printed means and leaves marine use possible. The paper itself discusses other geological sources and considers marine input for earlier people.

## How long was a shell trip?

The paper estimates approximately 100 km to the Adriatic. We tested one-way paths from the rounded [archive location](HUBARCHIVE.md) across the Gargano region using [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) at 15 arc seconds. Nearest modelled water shifts from east today to north under the tested low stands.

| Sea level | Direct to marine cell | Path to dry shore, 20% grade limit | Path, 10% limit |
|---|---:|---:|---:|
| Present | 24 km | 26 km | 26 km |
| −100 m | 55 km | 58 km | 59 km |
| −120 m | 68 km | 70 km | 72 km |
| −140 m | 77 km | 80 km | 81 km |

The last scenario follows the paper's Fig. 3 map. We flood from the Adriatic by shared cell edges. Paths use eight directions over dry cells, forbid cutting diagonally across water and add elevation change to each segment by Pythagoras. The map is regional. A shorter route elsewhere would strengthen the conclusion that 100 km one way is unnecessary in this model. Modern topography misses ancient drainage, fine slopes, sediment change, barriers and productive shell beds. A return journey can easily exceed 100 km.

For the [Southwest Asian hub question](OOAHUB.md), Paglicci provides a caution about later analogues. A signal in early childhood and evidence of long-distance acquisition can coexist. Inferring a travel party, permanent settlement or a centre of innovation requires additional evidence. These Italian layers are thousands of years younger than the proposed hub.

## Reproduce

Run `sh replay_paglicci.sh` here with curl, uv and Lean via elan. The [analysis](paglicci.py) uses a manual transcription of numerical summaries, [shared terrain functions](ostunishore.py) and a hash-checked tile. The [replay](replay_paglicci.sh) compares [results](paglicci.txt) and runs [tests](test_paglicci.py). [Lean](Paglicci.lean) checks only the conditional mixing ceiling. No raw laser measurements were reconstructed.
