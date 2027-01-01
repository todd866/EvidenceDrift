# How early do we see low diversity in Eurasia?

> **Working reanalysis · open for review.** AI-assisted check of two published chromosome tables. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Early%20heterozygosity).

**A diversity ranking alone cannot locate a homeland. Ancient genomes add a clock.** Two people who lived in Europe about 45,000 years ago already fall below all eight present-day African comparisons in this dataset on every autosome. Historical states came too late to produce the levels observed in those two people. We lack a matching African sample of that age here, so we cannot date the emergence of the gap between continents.

## What was measured?

At how many positions do the two chromosome copies inherited from a person's parents differ? We average that rate equally over 22 autosomes, measuring differences per 10,000 positions. This captures one aspect of ancestral diversity. It does not count how many different lineages, technologies or institutions coexist in a region.

| Sample | Mean across chromosomes, or range of individual means |
|---|---:|
| Zlatý kůň | 7.43 |
| Ranis13 | 7.32 |
| Eight present-day African genomes | 9.60–10.23 |
| Thirteen other present-day genomes | 5.14–7.55 |
| Loschbour, hunter-gatherer | 5.74 |
| Stuttgart, early farmer | 7.25 |

![Chromosome rates for two early genomes and the ranges in the two modern comparison samples](earlydiv.png)

[Sümer et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11839475/) report the early pair in supplement Table 7.1. Workbook S3.1 contains counts for the comparison genomes. For transparency, we assign Dinka, Mbuti, Mandenka and Yoruba entries to the African panel. We count four distinct name stems there, although the supplement describes five African populations. The other panel includes people from several continents. Neither panel is representative.

* Dropping the same chromosome from both sides in turn leaves a minimum difference of 2.09 per 10,000 for Zlatý kůň and 2.18 for Ranis13 against the eight African comparisons. Weighting by sites gives modern ranges of 9.43–9.99 and 5.19–7.48. The early table gives rates without denominators, so the main comparison weights chromosomes equally.
* Both early means lie inside the second panel's range. On individual chromosomes the early estimates fall inside its range on only 13 and 17 of 22, respectively. Matching averages can hide differences.
* The early pair were distant relatives from a small population with long homozygous segments. These are correlated observations. Neither person stands for the ancestry of subsequent Europeans. [Ust’-Ishim in Siberia](https://doi.org/10.1038/nature13810) provides a separate early comparison at about 7.7 using that study's method.
* Stuttgart exceeds Loschbour on all 22 autosomes. [The original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4170574/) also found this ordering, with different absolute estimates of 7.4 and 4.8. The two had different ancestral histories. Their contrast cannot measure a causal effect of agriculture.

## What could political organisation change?

A network can standardise institutions and concentrate reproduction in a few families while also attracting migrants from distant places. [Central Asian pastoralists](https://www.sciencedirect.com/science/article/pii/S096098220602433X) showed lower Y chromosome diversity than comparison farmers without a matching mitochondrial contrast. [Imperial Rome](https://pmc.ncbi.nlm.nih.gov/articles/PMC7093155/) drew people of varied ancestry. A decline in paternal lineages can coexist with greater variety among residents. Each observation measures something different.

A Pleistocene coastal network could likewise have many visitors, a small set of reproducing households and only a few groups founding distant settlements. The early genomes allow that history. Equally, a small isolated inland group could produce low heterozygosity. To place the dispersal geographically we need the relationships among variants, shared stretches of ancestry and dated evidence of contact. See [929 genomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC7115999/), [the Persian Plateau sample](OOAHUB.md) and [geographical barriers](GRADIENTS.md).

Run `sh replay_earlydiv.sh` with curl, uv and elan. [Code](earlydiv.py) verifies the two files, reads 44 rates and checks 594 comparison rows. [Results](earlydiv.txt) and [tests](test_earlydiv.py) cover the numerical checks. No genotypes were recalled. [Lean](EarlyDiv.lean) checks only a simple logical example. If each daughter group can independently lose an arbitrary number of distinct ancestral lineages after a split, either site can be the source given just final lineage counts. It assigns no probabilities and does not model heterozygosity.

[How much can the reported homozygous segments explain?](TRACTGAP.md)
