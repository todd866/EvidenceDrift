# Could one early encounter explain ancestry in Neanderthals thousands of kilometres apart?

> **Working reanalysis · open for review.** AI-assisted comparison of published estimates and a spherical distance model. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Neanderthal%20contact%20geography).

[What changes when routes go around the inland seas?](CONTACTLAND.md)

**A human population could have contributed ancestry to Neanderthals around 100,000 years ago in Southwest Asia and left a genetic trace in both Croatia and Siberia.** Several other locations work too. At a hypothetical 117,000 years ago, even a rule that favours the least movement gives exactly the same score to all five starting points below. The distance between the later finds determines the score.

This matters for the [Southwest Asian hub hypothesis](OOAHUB.md). A place where populations met, a place where their descendants expanded and a place where technologies accumulated could have had very different histories. An early coastal population could matter through contact even if its own descendants contributed little to the later expansion. Neither tool transmission nor maritime activity is measured here. The [80/20 ancestry fit](COBRAAFIT.md) concerns a much earlier event.

## Which ancestors could have met?

[Li and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12885488/) modelled gene flow **from early modern humans into Neanderthals**. In addition to an older contribution, their best extra contribution was 0.5% at 100 ka for Vindija and 0.5% at 120 ka for Chagyrskaya. A ka is a thousand years before present. The [dating audit](NEANDRETURN.md) shows why the two best dates alone give weak grounds for claiming two encounters. Both dates already fall between the 90 and 140 ka splits in their simulation setup.

Suppose the additional contribution entered one ancestral population after the older Altai lineage D5 separated and before the ancestors of Chagyrskaya 8 and Vindija 33.19 separated. Assume a branching tree and no later migration. This gives ancestry a path to both, without requiring that anyone sampled actually inherited a detectable segment.

[Massilani and colleagues](https://doi.org/10.1073/pnas.2534576123) fitted a different history that includes much older gene flow. Place the extra event on their tree as a thought experiment. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/pnas.2534576123.sapp.pdf#page=62) gives the following split times in ka.

| Table | Younger split | Older split | At 100 ka | At 120 ka |
|---|---:|---:|---|---|
| S24 | 83.509 | 121.066 | inside | inside by 1.066 |
| S25 | 81.986 | 119.504 | inside | outside by 0.496 |

At 140 ka both exclude that particular path. The decimals show how close 120 is to the boundary. The younger split also approaches its 80 ka lower limit in S23. These related fits use overlapping evidence. We have neither refitted them with an extra event nor combined their likelihoods.

![Branch windows under different assumptions](contactmap.png)

Wide teal bars use central estimates. The dark segment moves both boundaries inward to the reported marginal limits. Pale extensions move them outward. Orange lines mark the three dates in the shared settings from Li's Table S12. These endpoint exercises have no joint confidence level.

## The western samples expose a problem

For each of 14 later Neanderthals A in [Supplementary Table 8](https://www.nature.com/articles/s41586-026-10625-1), ask whether one event could also reach A. Its age must exceed both A–Chagyrskaya and A–Vindija split times and fall below A–D5. Ties are set aside. These pairwise estimates use sites heterozygous in the reference and add its sampling age. They need not fit a single tree. The script checks all 168 age additions across 56 comparisons, including the unused Denisovan reference.

* The eight samples with at least 1,000 sites in each Neanderthal comparison share an 86–143 ka interval. Moving the endpoints inward leaves 98–134 ka. Substituting Li's reference ages of 80, 52 and 122 ka for 60, 45 and 120 respectively moves the central interval to **106–145 ka**, losing 100. This changes only the arithmetic offsets.
* Lowering the threshold to 300 adds AR-30 from France. Its Vindija split estimate of 131 ka (82–195) moves the common central interval to 131–143 ka, entirely outside both joint windows. The authors discuss possible ancestry from a divergent population. Only 349 sites support its sparsest comparison. A real exception and estimation noise both deserve consideration.
* Including the five remaining Goyet samples leaves no common central interval. Using outward limits leaves 82–148 ka for all 14. The study flags coverage and contamination concerns for these five. The thresholds here are sensitivity choices. The chart shows the nine rows above 300.

## How geography loses its ability to distinguish origins

Use the findspots of [Chagyrskaya](https://pure.mpg.de/rest/items/item_3329032/component/file_3329041/content#page=2) and [Vindija](https://cukur.hr/wp-content/uploads/2025/10/Monografija-spilja-Vindija.pdf#page=19) as approximate endpoints. Let the common population move from a proposed contact point to an unknown location at the younger split. Each descendant branch then moves to one cave. For each of the three legs divide great-circle distance by available generations of 25 years. Search for a split location that makes the largest rate as small as possible.

| Illustrative starting point (°N, °E) | S24 at 100 ka | S25 at 100 ka | S24 at 117 ka | S25 at 117 ka |
|---|---:|---:|---:|---:|
| Carmel (32.67, 34.97) | 2.75 | 2.75 | 2.29 | 2.44 |
| Zagros (33, 48) | 2.42 | 2.51 | 2.29 | 2.44 |
| Gulf basin (27, 51) | 2.61 | 2.68 | 2.29 | 2.44 |
| Caucasus (43, 43) | 2.29 | 2.44 | 2.29 | 2.44 |
| Central Asia (40, 68) | 2.37 | 2.46 | 2.29 | 2.44 |

Entries are achievable net kilometres per generation on a sphere. Each pair of endpoints sets a lower bound equal to their distance divided by the sum of their two leg durations. At the cave pair's bound, the split must sit on their short arc, dividing it in proportion to the durations. Compute how much earlier contact must occur to reach that point at the same rate. The latest threshold across the five origins in the direction of increasing age is 116.452 ka for S24 and 112.985 for S25. Hence the illustrative choice of 117. This uses mean ages throughout and exceeds the inward older limits of both fits.

The [full output](contactmap.txt) reports the lower bound and a numerical witness separately. They can differ at 100 ka. Only equality certifies optimality here. The split coordinates are mathematical constructions. Some paths cross water. The calculation ignores habitat, topography, changing coastlines, population ranges, genetic drift and the journey by early humans to the meeting place. Findspots need not be birthplaces. No estimated dispersal rate or probability of occupation enters the calculation.

A more informative observation would be an early, geographically located Neanderthal genome on one side of the proposed split with enough coverage to distinguish older from additional human ancestry. Even that would constrain where ancestry had arrived by a date, leaving room for earlier movement.

## Reproduce

Run `sh replay_contactmap.sh` here with curl, uv and elan. The [script](replay_contactmap.sh) downloads three public supplements, checks hashes via [Python](contactmap.py) and [the Li reader](neandreturn.py), compares output and chart, runs [tests](test_contactmap.py) and checks [two Lean lemmas](ContactMap.lean). Lean verifies the pair bound given the triangle inequality and the effect of shifting a split on elapsed time. The empirical inputs and spherical calculation remain outside the proof.
