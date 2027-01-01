# Which inference survives when population boundaries are fuzzy?

> **Working reanalysis · open for review.** AI-assisted check of a published regression and figure. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Gradients%20and%20barriers).

**Gradual change with distance and an extra difference across a barrier can coexist.** Both can arise in a single history of travel, isolation and marriage. That history can be real even if a map dividing everyone into five regions loses much of it.

[Lujan and DiCarlo](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291859/) move from the observation that groups “are not genetically discrete” to a passage calling biological race “a myth”. What follows depends on which proposition is at stake.

| Proposition | What would bear on it? |
|---|---|
| A few inherited types have sharp, coincident boundaries across traits. | Overlap, mixture and different geographical patterns across traits count against this. |
| Some populations have more shared ancestry than others. | Measure genetic similarity across places and time. Continuity permits large differences over distance. |
| A particular social label carries information about ancestry. | Measure the association in that population, then check recruitment, alternative labels and transfer to new samples. |
| A label explains why a trait differs. | Establish the causal history of that trait. The label alone cannot distinguish inheritance, environment or social treatment. |

The editorial explicitly recognises inherited effects and consequences of social treatment. Its objection to assuming genetic uniformity is well founded. The first proposition can fail while the second and third hold. Conversely, observing clusters leaves the first and fourth unsettled.

## What changes when a route crosses a barrier?

[Rosenberg et al. (2005)](https://doi.org/10.1371/journal.pgen.0010070) addressed the gradient argument of [Serre and Pääbo](https://doi.org/10.1101/gr.2529604), a source cited in the editorial. Their Figure 6 compares population pairs using microsatellite genetic distances and geographic routes that avoid large bodies of water. From the reported nested regressions we get the following.

| Quantity | Value |
|---|---:|
| Fraction of variation in pairwise genetic distance explained by geographic distance | 69.0% |
| With a single indicator for crossing an ocean, the Sahara or the Himalayas | 72.9% |
| Gain on the original scale | 3.9 percentage points |
| Fraction of previously unexplained variation removed | 3.9 / 31.0 = 12.6% |

The denominator is variation across the selected population pairs. These percentages say nothing directly about the fraction of variation within individuals, ancestry prediction accuracy or how much biology a racial label explains.

At the printed slopes, crossing a barrier adds 0.0153 to fitted genetic distance. Each thousand kilometres adds 0.0049. Dividing gives about **3,122 km** of equivalent distance, consistent with the authors' estimate. Thus two populations 5,000 km apart on the same side have a slightly larger fitted difference than two 1,000 km apart across a barrier. The three types of barrier share a single coefficient. The fit alone cannot tell us whether any transition is abrupt or spread across a sparsely sampled region.

Allowing half a unit in the last printed decimal puts the equivalent distance between 3,080 and 3,165 km and the residual reduction between 12.2% and 12.9%. These are rounding checks only.

## Where the figure supports comparison

![Medians and interquartile ranges of visible marks at comparable route distances](gradients.png)

In [Figure 6](https://journals.plos.org/plosgenetics/article/figure/image?size=original&id=10.1371/journal.pgen.0010070.g006), within-cluster marks and Eurasia–East Asia marks both appear in seven retained 1,000 km bins. The median visible height is greater for the latter in all seven. For Africa–Eurasia only four bins overlap the within-cluster marks. For East Asia versus Oceania or the Americas only three do. Much of the long-distance end has no comparable same-cluster series.

We calibrated five horizontal and seven vertical ticks, separated the four marker colours and summarised the vertical distribution of visible colour in each bin containing at least 100 pixels of that colour. Bars show the central half of that distribution. Small horizontal offsets separate series. We discard spillover to negative geographic distance. The direction persists across the overlapping bins for three colour tolerances, three widths and two alignments. These are repeated views of one picture. Symbol sizes, overlaps, clipping and omitted black numerals affect the result. Pixels cannot recover the number of hidden observations or furnish independent statistical tests.

The [methods and discussion](https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.0010070&type=printable#page=9) matter here. The figure limits comparisons to the same or selected neighbouring clusters. The authors omit Maya, Karitiana and Surui and exclude comparisons involving Hazara, Kalash or Uygur from the reported regression. They describe Hazara and Uygur as examples of continuous transitions and Kalash as unusually differentiated. Those histories are central to explaining how permeability varies. The reported fit cannot tell us what would happen with them restored. Population pairs also reuse the same populations.

## A coastal implication

For two groups on opposite sides of a strait, a crossing may inhibit intermarriage in one period and become a regular route in another. Fishers may transmit equipment designs more often than households move. A useful reconstruction asks when the crossing became routine, who controlled passage and whether the same people travelled for food, trade and marriage. The contemporary genetic pattern alone cannot assign those historical roles. See the [Red Sea crossing scenarios](MANDEBGAP.md), [label agreement check](CLINES.md) and [single-marker analysis](LABELSHIFT.md).

Run `sh replay_gradients.sh` here with curl, uv and elan. [Replay](replay_gradients.sh) downloads and hashes the article and TIFF. [Python](gradients.py) extracts the printed coefficients and measures the figure. [Results](gradients.txt) report the matched bins, positive gaps, overlapping quartile intervals and median gap. [Tests](test_gradients.py) check axis calibration within one pixel, arithmetic and binning. [Lean](Gradients.lean) checks the fitted ordering for whole kilometres and a bound on the residual reduction. We did not refit the regression on genotypes.

[Compare diversity across ancient and recent genomes](EARLYDIV.md).
