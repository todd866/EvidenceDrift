# Can ancestry be easy to detect without sharp population boundaries?

> **Working reanalysis · open for review.** AI-assisted check of aggregate table counts and a mathematical example. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Population%20structure%20and%20labels).

[How much does a geographic barrier add to a gradual change?](GRADIENTS.md)

[What does 92% label agreement tell us about one allele?](LABELSHIFT.md)

**Yes. A label can carry considerable information about ancestry in one sample and still be a poor description of how human variation is organised worldwide.** The historical question is how the association arose and where it stops working.

[Lujan and DiCarlo's 2024 editorial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291859/) defines race in terms of self-identification. It warns against treating broad social categories as genetically uniform or substituting them for ancestry. That caution holds. Its appeal to the predominance of variation within groups does little to settle how strongly group labels and ancestry can correlate. Nor does an observed correlation establish shared physiology or explain the cause of an outcome difference.

## What one frequently cited sample actually shows

We re-counted [Tang et al. 2005, Table 2](https://med.stanford.edu/content/dam/sm/tanglab/documents/GeneticStructureSelfIdentifiedRaceEthnicityAndConfoundingInCase-ControlAssociationStudies.pdf#page=4), a separate study from the [2006 ancestry-block paper](https://doi.org/10.1086/504302) cited by the editorial. The 2005 study examined 326 microsatellite markers. At four fitted clusters, matching each broad category to its predominant cluster gives **3,631 agreements among 3,636 participants** with one of four broad labels (99.86%). The matches are in the data used to describe the clusters. This is no estimate of prediction in a new population.

* The table includes another 12 participants in an other category. For example, 411 of 412 people in cluster D with a major label identified as Hispanic. Including the other row gives 411 of 421. Neither denominator measures genetic homogeneity.
* The Asian recruitment network required four grandparents of the reported origin. The Hispanic sample consisted of Mexican Americans from one Texas location. Other networks recorded identity differently. Removing the Chinese and Japanese rows from the existing table still gives 3,064 of 3,069 matches. This check leaves the original fitted clusters in place.
* All 567 Chinese and Japanese participants fall into one cluster at this scale. Fitting the subset alone, the authors report 561 of 567 matches to the two finer labels. The pooled cluster alone could recover at most the larger group, 407 of 567, if forced to give everyone in it the same label. The analysis changed resolution while the people stayed the same.

The authors themselves discuss underrepresentation of recent mixed ancestry. [Bryc et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4289685/) show considerable variation within self-described groups and across US regions. Geographic barriers can leave measurable discontinuities on top of smooth gradients, as [Rosenberg et al.](https://doi.org/10.1371/journal.pgen.0010070) found. The global distribution need not be perfectly smooth for any particular set of boxes to be inadequate.

## Why the variance argument cannot decide this

Imagine a coast with locations from −1 to +1. A binary marker has frequency 0.50 + 0.05 times position. There is no break anywhere. At the two ends the frequencies are 45% and 55%. With equal sampling at the ends, the pooled variance of a single draw is 0.25, the mean within-end variance is 0.2475 and the between-end component is 0.0025. **99% of variation is within endpoints.**

Now take 1,001 independent draws at a single location and let the majority indicate the side of the midpoint. The binomial model gives these chances of getting the side right.

| Sampling location | Probability |
|---|---:|
| Either endpoint | 99.92% |
| Halfway from centre to endpoint | 94.33% |
| One tenth of the way from centre to endpoint | 62.42% |
| Uniformly over the whole coast | 87.41% |

![Frequency gradient and majority agreement along a hypothetical coast](clines.png)

This construction assumes known direction, equal gradients and independent markers. The side label is our choice. The example uses no human genotypes and makes no estimate of real classification rates. The similarity to the table's percentage is incidental. [Witherspoon et al.](https://doi.org/10.1534/genetics.106.067355) examine related questions about individual similarity and population assignment in empirical data.

## Which things have histories?

Marriage networks, travel routes, legal categories and local adaptations each have a history. They can coincide for centuries and separate again. [Moorjani et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3769933/) inferred extensive mixture in South Asia followed by increased marriage within groups. That is one way social organisation can leave a genetic signature. Conversely, [Tishkoff et al.](https://doi.org/10.1038/ng1946) found that adult milk digestion evolved through different variants in populations with similar subsistence practices.

For a coastal reconstruction, imagine a fishing network that exchanges tools often, spouses occasionally and visitors seasonally. A neighbouring inland population might share more ancestry with one harbour than two distant harbours share with each other. A technological map, a map of ancestry and a map of political obligations could all differ. Genetic data alone cannot choose among those maps. The same issue arises when interpreting [deep shared ancestry](COBRAAFIT.md) and a [later centre of expansion](OOAHUB.md).

Run `sh replay_clines.sh` here with curl, uv and elan. The [replay](replay_clines.sh) retrieves the published PDF and checks its hash. [Python](clines.py) parses the aggregate table, checks the reported subset count and evaluates the example. [Tests](test_clines.py) verify totals, direct binomial sums and numerical integration. [Lean](Clines.lean) checks the scaled variance identity. [Results](clines.txt) are rounded. No individual records enter this calculation.

[What would make an ancestry category travel across communities?](LABELMAP.md) reconstructs the EPIGEN Brazil tables.
