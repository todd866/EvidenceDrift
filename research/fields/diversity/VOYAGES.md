# What could a later crossing bring to Sahul?

> **Working reconstruction · open for review.** AI-assisted reanalysis of two published aggregate matrices. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20ancestry%20sharing). An independent set of island reference populations scored with the same method would be particularly valuable.

[A comparison from Vanuatu where stone, enamel and ancient DNA survive together](LAPITA.md)

If people were already living in Sahul 60,000 years ago, could later travellers have brought much of the Neanderthal ancestry found in New Guinea today? The question matters because a [study of ancient genomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184710/) places most shared Neanderthal gene flow around 50,500 to 43,500 years ago. A community that remained isolated after an earlier arrival would miss that exchange. The [maternal chronology](LANDFALL.md) leaves room for more than one crossing.

I tested a narrow version of renewed contact. Suppose travellers carried exactly the geographic pattern along the genome that we see in one or more of 15 sampled Eurasian populations, and it survived unchanged. **Those patterns alone cannot account for the Papuan sample in either published matrix.** The limit is much tighter for Denisovan-like segments.

| Pattern in the Papuan sample | Upper limit on the share that could retain the 15 reference patterns unchanged |
|---|---:|
| Neanderthal-like | under 63% |
| Denisovan-like | under 12.7% |

These limits concern the distribution of each type of archaic ancestry across genomic positions. **They give no percentage of people, total DNA, or ancestry that crossed by boat.** A whole population could descend from later arrivals whose pattern subsequently changed. The right ancient source might also be absent from the panel. None of the 15 represents a sampled founding crew from Wallacea.

## Why incoming population size cancels

Imagine residents who initially have no ancestry of the type under study. Newcomers contribute 5% of the parental gene pool at each of 20 exchanges. With simple proportional mixing, their cumulative share reaches 64.15%. One exchange at 64.15% gives the same expected result. A single exchange at 5% gives much less ancestry, but still the same relative pattern of peaks along the genome. Dividing local frequencies by their genome-wide mean cancels the scale. This example assumes a constant source and ignores selection and drift.

So a small amount of contact can transmit a pattern. Repeating the same exchange cannot by itself repair a mismatch in that pattern. Family size, loss of lineages, changing sources and selection could all matter. The prospect of a maritime network depends as much on who could join a community and leave descendants as on how many people a [landing party](LANDINGS.md) could carry.

## How to check the limits

I used [supplementary equation 24 and Tables 5.6–5.7, pages 168–171](https://pmc-oa-opendata.s3.amazonaws.com/PMC8556419.1/41467_2021_26503_MOESM1_ESM.pdf#page=168) from the [ArchaicSeeker study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8556419/). A profile gives local archaic frequency divided by that population's mean. A table entry is the length-weighted average product of two profiles. The 15 comparisons include five East Asian, five European and five South Asian samples. The Papuan row is one sample summary. It cannot represent all of New Guinea or Australia.

Suppose the target profile contains copies of reference profiles with nonnegative weights plus an arbitrary nonnegative remainder. The weights measure shares of the target's archaic signal. For each comparison population, the weighted sum of reference sharing scores cannot exceed the target score. This follows by multiplying the profile equation by the comparison profile and averaging. The remainder can only add to the score. This assumes comparable genomic positions and weighting across populations.

A quick check uses the mean across the 15 columns. Neanderthal-like sharing averages 3.92 for the Papuan row. Even the lowest reference average is 5.84. For Denisovan-like sharing the corresponding figures are 5.52 and 39.40. Dividing each pair already limits what can be copied. The tighter bounds above use all 15 inequalities simultaneously. They are necessary conditions. Even a mixture passing all of them might fail at specific positions.

I allowed each printed cell to move by 0.005 in the direction most favourable to copying. The [output](voyages.txt) gives integer weights for a direct arithmetic check. Multiply the named columns by those weights and sum each row. After rounding outwards in thousandths, the Neanderthal-like target score is at most 6,296,679,420 and every reference scores at least 10,000,011,460. The ratio is below 0.63. The Denisovan-like comparison gives 1,267,351,560 over 10,000,033,480. These are deterministic checks on rounded summaries. Sampling uncertainty could be substantially larger.

## What if a population looks especially similar to itself?

The full comparison includes self-sharing on the diagonal. I split each region's five samples into two potential sources and three comparison columns. Across all 1,000 assignments, the simple mean-ratio ceiling never exceeded 68.3% for Neanderthal-like or 14.5% for Denisovan-like sharing. No sample serves both roles within a split. The splits reuse data and restrict the available sources.

As a second check I treated each of the 15 as the target in turn and used the other 14, excluding the Papuan row. Every relaxed ceiling was above 96% for Neanderthal-like and 91% for Denisovan-like sharing. High ceilings permit a match without demonstrating one. The panel gives those targets nearby comparisons that the Papuan target lacks.

## Which history would I carry forward?

I would keep an early settlement followed by renewed contact in play, alongside a later founding by people who already carried shared Neanderthal ancestry. The first requires a path for that ancestry to reach residents if the younger dating holds. The second must explain the [older maternal splits](LANDFALL.md) and what happened to earlier visitors. The tables make me sceptical of taking a modern mainland profile literally in either account.

The [original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8556419/) discusses indirect transfer and fits multiple episodes. The [ancient-genome analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184710/) favours one main extended exchange and warns that some unusual Oceanian Neanderthal calls may be Denisovan. A shared ancient exchange can produce different modern profiles through drift alone. The comparison here cannot date that exchange or locate it on either side of a strait. The most informative extension would compare the same measures across multiple island populations and simulate how much the pattern changes under founder loss and subsequent contact.

Run `sh research/fields/diversity/replay_voyages.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_voyages.sh) verifies the source hash. [Code](voyages.py) reads only the two aggregate tables. [Tests](test_voyages.py) check known mixtures, repeated contact and the bounds. [Lean](Voyages.lean) checks the conditional weighted inequality, final ratios and scale identity. It does not validate the ancestry calls or source choices.
