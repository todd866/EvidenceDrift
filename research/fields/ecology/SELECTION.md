# Who could still enter the forager sample?

[How does counting people change the coastal comparison?](DENSITY.md)

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fecology%2FSELECTION.md). Please use public evidence only.

[Singh and Glowacki, §2.1](https://doi.org/10.1016/j.evolhumbehav.2022.07.003) identify a problem on both sides of earlier habitat comparisons. Restricting the farmers as well as the foragers to nonindustrial populations drops productive valleys and deltas from the comparison. Terrestrial net primary production also includes wood and misses aquatic returns. A null comparison can survive both mistakes.

A population can disappear from a subsistence category through adoption of farming even if its descendants stay put. Displacement can remove the population itself. Rising seas and construction can separately remove the archaeology. Estimate these processes separately. An ethnographic record may also describe earlier lifeways rather than current inhabitants.

## What survives in 339 records?

Output from [coast.py](coast.py). Each society counts once. Within 25 km of modern shore, 40/93 show occupational specialization (B034), versus 40/246 farther away. Splitting on primary aquatic subsistence (B004) changes the question.

| Primary economy | Near | Farther |
|---|---:|---:|
| Aquatic | 38/76 | 18/41 |
| Other | 2/17 | 22/205 |

The 26.8 percentage point difference becomes 6.1 and 1.0 points respectively. Aquatic reliance could mediate a coastal effect. Adjusting it away would then remove part of the mechanism. For extensive specialization the aquatic comparison is still 11/76 versus 1/41. Excluding western Canada and the northwestern US leaves 2/72 versus 0/195 across all economies. Geography and shared histories limit independent replication.

Across 27 held-out regions, society-weighted Brier loss for any specialization is 0.19044 with the training prevalence smoothed, 0.18444 with shore band, 0.16447 with primary aquatic economy and 0.16882 with both. Prediction within recorded societies cannot test missing populations. Point locations can miss seasonal territories. Farther fishing may include inland waters and coastal trips.

In the separate 20-inventory toolkit comparison across seven regions, adding proximity to log effective temperature changes held-out error for components per implement from 1.816 to 1.343 at 25 km but 1.979 at 50 km. Tool counts fare worse with the 25 km split. The geographic crosswalk and thresholds are exploratory. Appendix A's Nabesna total of 9 is below the aquatic component of 57. Binford's 40 plus 57 suggests checking 97 against the original worksheet before inferring an analysis error.

## Coverage and independent checks

Of 183 Natural Earth populated-place points with pop_max at least one million within 25 km of modern shore, 14 have a Binford point within 100 km. Farther inland it is 9/322. These are broad geographic holes in both strata. City points are neither ancient habitat scores nor independent draws. Tokyo's nearest record is about 999 km away, Shanghai's 1,490 km. [Tokyo Bay archaeology](https://junkohabu.com/wp-content/uploads/2017/04/habu_et_al-_2011.pdf) records substantial Early Jomon settlements even where shell deposits were small. [San Francisco Bay surveys](https://digicoll.lib.berkeley.edu/record/84374/files/ucas062-003.pdf) document destruction during development despite a nearby ethnographic point.

[Farasan, Table 2](https://doi.org/10.1371/journal.pone.0217596) gives a separate check on preservation. Reconstructed mean deposition rates in metres per millennium are 4.186 for ten shoreline deposits and 0.657 for five post-shore deposits. Medians are 0.723 and 0.521. Pooling shoreline periods hides the very fast main phase. Thickness per time cannot establish population size or hierarchy.

[Lean](Selection.lean) verifies a conditional bound. With inland complete, adding only nonspecialist coastal observations takes 153 to reach equality. With both incomplete, two histories adding 200 per stratum and enriching both for specialists yield opposite rankings. These are witnesses, not estimated losses.

Next compare dated former estuaries with equally productive inland waterways, matching period, preservation and search effort. Code gear production, storage and residential persistence separately before examining later land use. A maritime advantage in specialized gear after matching would distinguish the marine technology claim from predictable aquatic surplus alone.

## Input manifest

- [D-PLACE Binford](https://github.com/D-PLACE/dplace-dataset-binford/tree/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf) data.csv and societies.csv, with variables.csv and codes.csv for interpretation.
- [Natural Earth 5.1.2](https://github.com/nvkelso/natural-earth-vector/tree/v5.1.2/geojson) ne_10m_coastline.geojson as coast.json and ne_10m_populated_places_simple.geojson as towns.json.
- [Collard et al.](https://www.sfu.ca/~mcollard/documents/Collard_et_al_2005b.pdf) as tools.pdf and [Farasan XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC6561681.1/PMC6561681.1.xml) as far.xml.
