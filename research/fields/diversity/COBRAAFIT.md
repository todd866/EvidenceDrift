# How much of the 80/20 ancestry result survives a change of model?

> **Working reanalysis · open for review.** AI-assisted check of published tables and vector graphics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cobraa%20figures). The most useful additions would be the plotted numerical estimates before rounding and held-out comparisons against models with continuing migration.

[How can ancestry be detectable without sharp boundaries?](CLINES.md)

**All 26 tests on a second person favour deep population structure over the paper's freely mixing alternative. The order of the fitted ancestry fractions is much less stable.** Among pairs separated by more than half a percentage point in both analyses, 73 of 223 reverse order when the authors change how they estimate a scaled mutation parameter.

This distinction matters for the Out of Africa debate. [Cousins, Scally and Durbin](https://www.nature.com/articles/s41588-025-02117-1) fit two populations separating around 1.5 million years ago and mixing around 290,000 years ago. The model describes a long period of isolation followed by a pulse. Its smaller contribution, called γ here, is often summarised as 20%. The fit gives no coordinates for the split or reunion. A [Southwest Asian centre of expansion](OOAHUB.md) tens of thousands of years ago could have drawn on descendants of both populations.

## The strongest check uses different people

The authors fitted one genome per 1000 Genomes population and tested the fitted models on a second genome from each. I checked the identifiers in [Supplementary Tables 6 and 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1/41588_2025_2117_MOESM1_ESM.pdf#page=17). The 52 identifiers are distinct. The log likelihood gain for the structured model has a median of 1,106.1 in training and 1,092.1 in testing. It falls in 12 pairs and rises in 14. Even the smallest test gain is positive at 391.9. The training AIC differences agree within one unit with twice the gain minus eight, the penalty for four extra parameters.

This helps answer whether the fit depends on peculiarities of one sampled person. Both people come from the same labelled population. They can share ancestry, technical biases and features missing from both models. The comparison does not pit the isolation-and-pulse model against [interacting ancestral populations with continuing gene flow](https://www.nature.com/articles/s41586-023-06055-y). It also never tests an African location against a Eurasian one.

## The same genomes under different assumptions

I extracted marker centres and axis ticks from [Figure 4c](https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1/PMC11985351.1.pdf#page=5) and [Supplementary Figures 7, 10, 11 and 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1/41588_2025_2117_MOESM1_ESM.pdf#page=7). Each mean below weights the plotted points equally. These are descriptive summaries of fits to individual genomes. The ranges measure variation across points, with no confidence level.

| Analysis | Positive likelihood gains | Mean γ | Range of γ |
|---|---:|---:|---:|
| Main 1000 Genomes fit | 26/26 | 22.2% | 20.8–24.3% |
| Human Genome Diversity Project | 19/19 | 21.3% | 19.9–23.6% |
| Remove missing observations | 26/26 | 22.2% | 20.7–24.2% |
| Estimate scaled mutation parameter θ from data | 26/26 | 20.5% | 15.6–26.3% |
| Hold population A's effective size constant during separation | 18/26 | 28.8% | near zero–39.8% |

The article describes a 79/21 split. The simple mean of the main panel is closer to 78/22 and matches its horizontal reference line. I cannot identify the precise averaging rule behind the prose from the figure alone. Both support the rough 80/20 description. Dropping any single main-panel point moves its mean by less than 0.09 percentage points, without refitting the shared dates.

The main fit fixes θ at 0.0008 to align time intervals across populations. Estimating it separately also changes those intervals. The median absolute change in γ is 3.14 percentage points and the largest is 6.84. Eleven changes exceed the entire 3.51-point spread of the main figure. The joint change in scaling and time intervals prevents isolating the effect of mutation alone.

| Minimum gap in both fits | Pairs reversing order after removing missing observations | Pairs reversing order after estimating θ |
|---|---:|---:|
| Any nonzero gap | 3/325 | 122/325 |
| More than 0.1 percentage points | 0/307 | 108/298 |
| More than 0.5 percentage points | 0/231 | 73/223 |

For each pair we ask which point lies higher, then repeat under the alternative analysis. The rows use different eligible pairs. The 325 comparisons reuse 26 people, so they cannot be treated as independent trials. No ordering here establishes differences between populations. Holding A's size constant produces eight negative gains and a particularly wide range. That deliberately restricted model shows how much the history of population size matters to the comparison. It does not merit equal weight simply because it is an alternative.

## A small discrepancy and a larger geographical question

For 25 of 26 training scores the main plot agrees with Table 7 within 0.2 log likelihood units. At the STU position I read about 1,196.7 against 1,202.3 in the table. The full-data points repeated in Supplementary Figure 11 agree with all 26 tabulated values within 0.2. I use the table for the training comparison. The discrepancy leaves its direction intact.

[A closer look at Figure 5](ARCHAICLINK.md) measures the archaic distance contrast and checks how sorting sites could affect it.

The paper's Figure 5 links higher inferred A ancestry to lower divergence from Neanderthals and Denisovans. The authors interpret this as evidence that the archaic populations descend from the majority branch A. Assigning the minority 20% to Eurasia on the strength of the known Eurasian archaic fossils would therefore require another argument. Related populations could have changed ranges repeatedly. The [habitat assignment problem](ROUTES.md) also arises in models with continuing migration.

The historical questions come apart here. Deep structure concerns which lineages met. A later dispersal concerns which populations expanded. The history of a coastal technology concerns who learned from whom. A meeting place could be central to all three at different times, but the genetic comparison above tests only the first question.

## Replay

Run `sh replay_cobraafit.sh` here with curl, uv and elan. [Code](cobraafit.py) verifies both PDF hashes, checks label order and tick spacing, reads the vector plots and joins the tables in memory. [Output](cobraafit.txt) retains aggregate results. [Tests](test_cobraafit.py) check the reference line, repeated panels, AIC and pair counts. [Lean](CobraaFit.lean) checks the penalty arithmetic and why a reversal with both gaps over half a point survives independent reading errors of up to a quarter point per marker. That bound is conditional. It does not quantify statistical uncertainty. No genomes were downloaded or models refitted.
