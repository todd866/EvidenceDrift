# Did Bahrain's population change with its rulers?

> **Working source audit · open for review.** AI-assisted reanalysis of published summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Tylos%20sampling). Genomes spanning periods within a cemetery or linking contemporary cemeteries would help separate place from time.

[How many independent observations connect a millennium on Soqotra?](SOQOTRA.md)

**All three late genomes come from one site. The single earlier genome comes from another.** We can estimate a difference between the two sets. We cannot apportion that difference between a political transition and pre-existing differences between communities. [Martiniano and colleagues](https://doi.org/10.1016/j.xgen.2024.100507) explicitly consider both possibilities. Their tables let us measure the problem.

This is real ancient evidence from an island in the [southern gap in the hub map](HUBSOUTH.md). The Tylos burials are tens of thousands of years too recent to locate the first Eurasian dispersal. They offer a separate way to ask what political control of a Gulf port might leave in the genetic record.

## Who survives into the comparison?

[Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943591.1/mmc2.xlsx) lists 25 skeletal samples. Four yielded genomes. Madinat Hamad supplied three of six, Abu Saiba one of eight. Saar, Shakhourah and Jari al-Shaikh supplied none of eleven combined. For scale, only 3,134 of the 12,650 possible sets of four samples cover two sites or fewer. That is about one in four under uniform sampling. Concentration alone gives little evidence of a particular preservation mechanism.

The earlier assignment rests on the Abu Saiba cemetery chronology, 200 BCE to 300 CE. Two Madinat Hamad individuals have direct dates of 432–561 and 577–647 cal CE. The third has a contextual late assignment. Even the late group spans time. With the published assignments a regression gives exactly the same predictions if we add any amount to a late-period effect and subtract it from a Madinat Hamad effect.

## How large is the difference?

[Table S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943591.1/mmc7.xlsx) reports the same 20 pairs of reference populations for all four people. For each pair we compare the earlier individual's estimated first-source share to the mean of the three late estimates. Taking the absolute difference makes the result invariant to swapping the two sources. We also compute the range among the late estimates.

In the Pre-Pottery Neolithic Levant and Caucasus hunter-gatherer model, the earlier Levant estimate is **38.69%** and the late mean **40.01%**. The late range spans **16.20 percentage points**, against a difference of **1.31 points**. Reference weights describe genetic relationships and cannot count arrivals from the named locations.

![Within the late group the range usually exceeds the absolute difference between the earlier estimate and the late mean.](tylos.png)

The dotted line marks equality. Teal denotes p ≥ .05 for every individual. Orange denotes a minimum p between .01 and .05, within the authors' Figure 3 tolerance. Circles also pass every S6 weight flag. Crosses miss at least one. All plotted weights lie between zero and one.

- The range exceeds the difference in 14 of 15 pairs at .01 and 10 of 10 at .05. Requiring all four weight flags leaves five of six and four of four respectively.
- **The range has an inherent advantage.** Give all four people the same true share and add independent normal errors using each reported standard error. Across 100,000 draws per pair the range wins about 79% of the time on average. These comparisons reuse people and sources. Counting them as independent votes would exaggerate the evidence.
- For the Levant–Caucasus pair, a separate 200,000 draws give a range at least as large as observed in 5.93% of simulations. With pairwise error correlation .5 that falls to 0.50%. No draw reaches it at .9. These are illustrative correlations. The reported marginal errors cannot determine them. The simulation leaves estimates unbounded and holds the selected pairs fixed.

## Could a genetic fit identify the trading partner?

[Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943591.1/mmc8.xlsx) reports single-source models. Both Late Bronze Age Nemrik in Iraq and Chalcolithic Azerbaijan clear .05 for all four people and the collective Bahrain target. Hellenistic Lebanon clears .01 across all five. A model can fit through shared ancestry with an unsampled group. Archaeological contacts with Mesopotamia give a reason to consider that connection. These genetic tests alone cannot identify the route or direction of movement.

Pooling also matters. [Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943591.1/mmc6.xlsx) lists 243 distinct pairs, only 12 with rows for all four people and the collective target. Of those 12, ten clear .05 for all four individuals and only three of those ten also clear .05 collectively. All twelve clear .01 throughout. For Levant–Caucasus the smallest individual p is .0772 and the collective p is .0197. This is threshold sensitivity within the published rows. Missing rows cannot be assigned rejection probabilities.

A change in rulers can redirect trade, taxation or recruitment without replacing the families who know how to navigate local waters. A port can also attract migrants under stable government. These histories can coexist. A better comparison would pair overlapping burial dates across sites with independent evidence for changing cargo origins, local production and administrative control.

## Reproduce

Run `sh replay_tylos.sh` here with curl, uv and Lean via elan. The [script](replay_tylos.sh) downloads four workbooks into temporary storage. [Python](tylos.py) checks their hashes and regenerates the [results](tylos.txt) and chart. [Tests](test_tylos.py) check source reversal, period labels and published estimates. [Lean](Tylos.lean) verifies the exact confounding identity in integer units. It makes no historical inference.
