# What does 92% agreement tell us about a single variant or a health outcome?

> **Working reanalysis · open for review.** AI-assisted audit of published aggregate counts, plotted frequencies and formulas. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Aggregate%20frequency%20audit). The most useful additions would be the plotted frequencies before rounding and the event rates used in each projection.

**A large marker panel recovered broad self-reported labels surprisingly well in a US sample. The same study's four estimates of excess adverse drug reactions can be reproduced from genotype frequencies alone.** The first result has empirical support in the study. The second requires an additional assumption about how often an event occurs within each genotype class.

This bears on [Lujan and DiCarlo's editorial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291859/). They acknowledge that inherited variants matter and that social treatment can affect biology. Their caution about treating socially defined populations as uniform is well supported. The stronger reading that labels carry no information about allele frequencies fails here. The opposite inference, that an association between labels and alleles is sufficient to explain an outcome gap, also fails.

## Three different measurements

We used [Sharma, Mariño-Ramírez and Jordan (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10383154/) and no individual biobank data. The authors selected the five largest groups in each biobank and reduced the number of participants identifying as White. They explicitly discuss differences in the categories between countries, variation within each group and the limits of individual prediction.

**1. From many variants to a label.** We transcribed the two [Figure 3 matrices](https://pmc-oa-opendata.s3.amazonaws.com/PMC10383154.1/PMC10383154.1.pdf#page=7) and checked all ten row sums against Table 1, accounting for the different orders. The diagonal counts reproduce the headline percentages. Giving each category equal weight changes the result.

| Analysis | Markers | Matching labels | Overall | Mean across five categories |
|---|---:|---:|---:|---:|
| All of Us | 6,311 | 59,985 / 65,120 | 92.1% | 80.2% |
| UK Biobank | 5,966 | 29,591 / 31,396 | 94.3% | 91.2% |

For the US category covering people who chose multiple groups, only 602 of 3,571 matched (16.9%). The UK Mixed category uses different rules. These are separate within-study results. They cannot establish transfer across countries or centuries. We have checked the published counts without retraining the models.

**2. From a label to one allele.** We read all 100 bar heights from the [embedded Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10383154.1/PMC10383154.1.pdf#page=9). The authors deliberately chose 20 divergent examples. Their distribution cannot estimate a genome-wide average.

![Comparison of single-allele variance shares under sample and equal weights](labelshift.png)

For a random allele copy let p be its alternate frequency in a group and m the weighted mean frequency. Divide the weighted variance of p by m(1−m). This gives the fraction of total binary variance accounted for by differences in group means. Equivalently it is the relative reduction in mean squared prediction error from using each group's frequency in place of the pooled frequency, treating the plotted frequencies as known. This is a descriptive calculation within the sample.

Weighting by Table 1 participant counts, the estimated shares span **0.8% to 29.5%, with a median of 7.9%**. The orange dots give every group equal weight. Neither weighting accounts for possible marker-specific missingness. The study's colour key lists White before the multiple-group category, while the bars put pink before orange. We followed colour. The allele plotted for rs9694958 is the complement of the one used in the example below.

The scale is about 129.5 pixels per unit frequency. Allowing every bar to move independently by two pixels, clipped to valid frequencies, places the median inside 5.7–11.7% and every upper bound below 36%. We bound the numerator using the sum over unordered pairs of group weights multiplied together times squared frequency differences. We bound the denominator separately. This sensitivity check covers small reading errors only. The results illustrate the [distinction between many markers and one marker](CLINES.md).

**3. From an allele to an event.** Section 2.5 uses the Hardy–Weinberg proportions p² for two copies and 2p−p² for at least one copy. These require assumptions about how alleles pair within groups. Applying the formulas to the frequencies in the results text gives these absolute differences.

| Marker | Model in paper | Published excess reactions per 1,000 | Calculated difference in people meeting genotype criterion per 1,000 |
|---|---|---:|---:|
| rs4646437 | At least one | 726 | 725.4 |
| rs9923231 | At least one | 332 | 332.0 |
| rs1801133 | At least one | 377 | 377.7 |
| rs9694958 | Two | 735 | 735.5 |

The text gives 33.8% for the White group at rs9923231. The orange bar reads about 38.6%. Seven of eight frequencies in the four comparisons agree within one percentage point after aligning alleles. We use the text for the arithmetic above and flag the discrepancy for checking.

Suppose the probability of an event among treated people is a with the specified genotype and b without it, the same in both groups. If fraction g meets the criterion, the group event rate is ga + (1−g)b. Consequently the genotype-frequency gap must be multiplied by **a−b** to get the event-rate gap. The paper's numerical conversion uses the full gap. In this simple model that requires every person meeting the criterion to experience the event and no one else to experience it, up to rounding.

For example, the first row with a hypothetical 10 percentage point risk difference gives 72.54 extra people experiencing an event per 1,000. With equal rates it gives zero. Neither scenario estimates actual risk. Different exposures or group-specific event rates introduce further unknowns. A dominant or recessive association alone does not determine the size of the effect. These calculations provide no treatment guidance.

## Implication for population history

An association between a present-day social label and thousands of markers is evidence about the population sampled under a particular recruitment and labelling system. It cannot tell us whether a specific adaptation arose along a coast, spread through marriages between communities or appeared independently in multiple places. Those questions require evidence at the scale of the trait, its inheritance and its history.

Run `sh replay_labelshift.sh` here with curl, uv and elan. [Replay](replay_labelshift.sh) checks two source hashes, [results](labelshift.txt), chart and [tests](test_labelshift.py). [Python](labelshift.py) reads the aggregate tables and chart. [Lean](LabelShift.lean) verifies the mixture identity in scaled integers. Neither the formal proof nor the tests validate the underlying biological associations.

[Does earlier diabetes imply faster ageing?](LIFETEMPO.md) separates age-specific risks and life history claims.
