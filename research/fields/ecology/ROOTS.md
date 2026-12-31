# What did the hearth add to a coastal camp?

[Could a family return to the same camp in both seasons?](DIGGING.md)

[When the reef is out of reach](TIDES.md) · [Water and possible bases](REACHES.md) · [Keeping teachers nearby](REFUGE.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of an open modern Cape field survey. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20plant%20access). The ancient camp is conjectural.

Imagine a family on the southern Cape about 100,000 years ago. A high sea has kept people off the rocks. Someone knows the way to two places where a child can recognise edible plants even in late summer. The family can walk to both. Can they turn what they bring back into a meal? Who has dry fuel, who can stay with the fire, and who can expect a share when the collectors return?

**Access to two habitats can protect a household against losing one food while leaving it dependent on a single skill.** That possibility shows up unusually clearly on one day in a modern South African survey. It helps explain why a camp where people came back together might have been as valuable to a coastal economy as a productive shell bed.

## A day when the distinction matters

On 18 March 2012, only one species bearing an edible underground storage organ registered in each of two plots. Sand Fynbos had the corm-bearing *Watsonia fourcadei*. Strandveld had the tuber-bearing vine *Rhoicissus digitata*. Every other underground food row in both plots was zero. The [survey methods](https://doi.org/10.7717/peerj.1679) include *Watsonia* species and *R. digitata* among foods requiring cooking. The survey measured visible plants. It never tested a household's ability to prepare them.

One way to read this day is that travelling between patches bought a second option. Another is that a household lacking the means to cook could cross the whole distance and gain no usable underground option from either. A family able to carry plants to a fire elsewhere could avoid that difficulty. And the survey still registers aboveground foods on that date, one species in Sand Fynbos and two in Strandveld. This is no demonstration of hunger.

## How exceptional was the pair?

I used all 18 visits to each 3.6 ha plot in [De Vynck and colleagues' raw field counts](https://doi.org/10.7717/peerj.1679/supp-2). Following their visibility rule, a species qualifies at 10% or more of its own peak count within that plot. Here the denominator is the peak of its underground-food row. A visible shoot can indicate a buried food. A dormant plant might also be found by a knowledgeable collector.

| Plot | Underground species recorded | Fewest qualifying on any visit | Qualifying on every visit | Visits with a match to the six species analysed for composition below |
|---|---:|---:|---:|---:|
| Renosterveld | 8 | 2 | 2 | 18/18 |
| Limestone Fynbos | 21 | 4 | 2 | 18/18 |
| Sand Fynbos | 5 | 1 | 1 | 0/18 |
| Strandveld | 15 | 1 | 1 | 14/18 |

Sand Fynbos and Strandveld share **14 exact underground survey dates**. Their pooled list spans 18 species. The two March foods both qualify on every matched date. I tried withholding every possible pair of species from the pooled list, once per pair, across the entire calendar.

* Of 153 pairs, 152 leave at least one underground option on every matched date. Only withholding the two March foods together creates a gap. The exercise gives equal attention to every pair. It says nothing about their probabilities of loss.
* Withhold those two foods and Sand Fynbos alone has two empty dates, Strandveld three. Pooling them leaves one. On 6 March 2011 the sand plot still offers *Gladiolus guthriei*. On 5 February 2012 Strandveld still offers a *Babiana*. On 18 March 2012 neither covers the other.
* Counting any positive observation gives the same unique pair and one pooled gap. At 25% of peak, that pair leaves two gaps. Other pairs still leave none. The mathematical reason at 10% is simple. Both foods occur throughout, and one date has exactly those two.

The two plots are a comparison selected for shared dates and low minima. Limestone Fynbos is a serious alternative. Even excluding all the underground rows for the three genera singled out as cooking examples in the methods, it retains options on all 18 of its own visits at all three thresholds. The visits fall on different days. We cannot put that plot into the March 18 observation or assume the four surveyed plots lay within reach of one camp.

## What does a visible plant buy?

A [separate southern Cape study of foraging potential](https://www.sciencedirect.com/science/article/pii/S0047248416301294) reports nutritional analyses for six local species. I matched those six names to the underground rows, treating the CSV spelling *Chasmanthe aetiopica* as *C. aethiopica*. Only an exact species match counts after this correction. The analysis includes *Watsonia meriana*. Neither of the two March species is among those six. On four of 14 shared dates the pooled underground list has no match at all. Applying the six species' energy values to these days would require extrapolation. This check concerns that one study, and leaves room for other measurements.

A single plot represents each vegetation type. Sand Fynbos had burned four years before monitoring began, potentially enhancing visibility. The same plants can recur across visits. Repeated counts cannot tell us what would remain after repeated harvesting. One aboveground *Cassine* count is blank in Strandveld on a different date. The code uses observed maxima, and that species has a recorded zero on March 18. No underground cells are missing.

## Which history would I carry forward?

[Charred plant tissue in Klasies River hearths](https://pubmed.ncbi.nlm.nih.gov/31182202/) around 120,000 and 65,000 years ago grounds the idea that cooking starch belonged in an early coastal economy. It leaves the species here, the intervening years, and the division of labour unresolved. [Intertidal experiments](https://www.sciencedirect.com/science/article/pii/S0047248416000221) show how good returns can be restricted to short windows. [Our terrain reconstruction](REACHES.md) places some now submerged working ground within walking distance of possible bases on surviving land. Drainage alone cannot establish drinkable water through late summer.

I would give more weight to a coast where households repeatedly regrouped around water, fuel and people who knew several food sources. A returning collector could feed children there while someone else watched the tide. This could let several generations practise shoreline skills even during long stretches spent eating terrestrial foods. A family with its own fire and reliable limestone ground could do much the same independently. Only where access to preparation, fuel or secure places to wait was unequal would we need to bring bargaining with hosts into that account.

The most informative comparison would follow what people actually carried home on poor tide days, how long preparation took and who ate together. A shoreline assemblage rich in shells could then be interpreted alongside the much less conspicuous food that allowed people to wait for the next tide.

## Reproduce

Run `sh research/fields/ecology/replay_roots.sh` with curl, Python 3.10+ and Lean 4.36.0 via elan. The [runner](replay_roots.sh) fetches the [archived CSV](https://pmc-oa-opendata.s3.amazonaws.com/PMC4768670.1/peerj-04-1679-s002.csv). [Python and SHA-256](roots.py) · [results by date](roots.txt) · [tests](test_roots.py) · [Lean](Roots.lean). Lean checks the shared preparation condition and the implication of an always-present pair with one two-species date. The empirical premises come from the CSV. No ancient plant map, caloric sufficiency or ownership rule is inferred.
