# Can long-running exchanges between populations produce an 80/20 ancestry pattern?

> **Working simulation · open for review.** AI-assisted comparison of published demographic histories through a common ancestry decoder. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Stem%20decoder). A high priority is an independently calibrated map of mutation rates for the actual callable sites.

[Did the Cape flood coincide with a southern merger?](CAPEMERGER.md)

Imagine two ancestral populations exchanging people for hundreds of thousands of years. Eventually their descendants meet in larger numbers. A genetic model that assumes a long separation followed by one reunion might still find regions of DNA that look like they come from different sources. How closely would those regions resemble the ones in the 80/20 study?

**A published history with repeated mergers comes close on how often the decoder assigns a low share to the majority branch A. It misses much of the associated difference in distance from a Neanderthal genome.** Another history with continuing movement produces few low scores. The two histories both allow migration between ancient populations.

![The merger model approaches the observed fraction of low scores. Varying mutation rates raises the divergence gap for both models.](stemdecode.png)

## Two features of one figure

I took the five main [model files](https://github.com/apragsdale/african-structure-paper/tree/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models/model_fits) from [Ragsdale and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10208968/) and simulated DNA from their MSL branch, representing a sample from the Mende of Sierra Leone. I applied the same [cobraa-path decoder settings](PATHCONTROL.md) to every simulation. The decoder assumes a 79/21 mixture. This experiment asks what its local assignments would look like under other histories. It cannot independently recover the global ratio.

The comparison uses [Figure 5a of Cousins and colleagues](https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1/PMC11985351.1.pdf#page=6). Low means an inferred A fraction below 0.60 and high means at least 0.90. The gap is mean divergence from the archaic genome in the low group minus that in the high group, in differences per 10,000 bases.

| History or comparison | Low | High | Gap |
|---|---:|---:|---:|
| Seven plotted series pooled | 18.0% | 58.7% | 8.70 |
| MSL series alone | 19.2% | 58.5% | 9.18 |
| Continuous movement, with exchange between stems | 2.0% | 77.3% | 5.23 |
| Continuous movement, without that exchange | 1.9% | 80.5% | 5.06 |
| Mergers, with exchange between stems | 16.8% | 49.5% | 3.85 |
| Mergers, without that exchange | 1.3% | 84.0% | 6.55 |
| Single origin | 0.8% | 85.0% | 4.22 |

These are separate fitted histories. Differences between rows include changes in sizes, dates and branching as well as migration. The merger file with exchange has a contradictory description line. I followed its actual migration entries, which include symmetric exchange at about 0.000126 per generation. The original paper also favours that fit over the merger without exchange on its own statistics. The Neanderthal lineage already connects to stem 1 in the two exchange models. This is no independent test of which stem it joined.

## Why the distinction matters

In the merger simulation, the decoder gives the two bands average A scores of 52.2% and 97.3%. We can inspect the simulated ancestry directly. At 560,000 years ago the proportions of the two modern copies then in stem 1 average **35.8% and 56.5%** across those same windows. At 700,000 years ago the values are **45.1% and 52.2%**. The first contrast in scores exceeds the second contrast in actual occupancy more than sixfold.

The labels in these models have different definitions. A score describes a path in a model with isolation. Stem occupancy describes where a lineage sits at one date in a model with migration. Even when the decoder separates windows well, reading its scores as the share of ancestors living in a fixed region would require additional evidence.

This matters for coastal histories around 100,000 years ago. Ragsdale and colleagues explicitly discuss sea-level rise driving people inland from the palaeo-Agulhas plain, alongside contrasting regional rainfall changes. A formerly coastal population could move, mix and later send people back towards the shore. Its descendants might retain knowledge of marine resources while losing much of the genetic distinction between settlements. The published fits leave these habitat assignments open. [A separate calculation](ROUTES.md) explores how strongly two habitats could differ under the fitted movements.

## What changes the comparison?

* **A second genealogy.** With another simulation seed the merger gives 14.4% low and a gap of 3.84. Switching the starting branch to Gumuz and changing seed gives 13.9% and 2.79. Adjacent windows share history. These are sensitivity checks, with no confidence level.
* **Mutation rates.** Holding the first merger genealogy fixed and introducing a lognormal rate multiplier with 30% variation across windows gives 16.7% low and a gap of about 7.15. Continuous movement gives a gap of 7.66 but only 3.3% low. The multiplier is illustrative. Matching two numbers by varying an unmeasured input would provide weak support for a history.
* **Shared observations.** With a constant rate and fresh independent mutations to measure divergence on the same merger trees, the gap falls from 3.85 to 1.97. Sorting and measuring partly on the same mutations can contribute to the association, as in the [earlier control](ARCHAICLINK.md).
* **Different data.** The paper's Altai comparison is subsampled, with 224 plotted MSL markers from one person. We use 2,048 contiguous windows across 16 independent blocks per run, with an archaic sampled 72,500 years ago on the model's Vindija branch. It is an imperfect proxy for Altai. No original masks, alignment filters or individual parameter estimates are used.

I would keep repeated mergers with continuing exchange in the reconstruction. They account for one feature that the continuous model misses at these settings. The [simpler A-connected simulation](PATHCONTROL.md) also produced a similar fraction and a larger gap at a constant mutation rate. Choosing among these histories requires fitting comparable data under each model, including the spatial distribution of mutations and correlations between adjacent windows.

## Reproduce

Run `sh replay_stemdecode.sh` here with curl, sha256sum, uv and elan. The [simulation](stemdecode.py) reads pinned, hash-checked models and calls the released decoder routines via [pathcontrol.py](pathcontrol.py). A bookkeeping sample two million years ago keeps local trees alive through the three census times in the exchange models. It contributes no sequence to the comparisons. We trace both modern copies at 100-base midpoints, including after their local coalescence. The [report](stemdecode.txt) gives the primary results, block deletions and expected marginal occupancy.

[Checks](test_stemdecode.py) compare the demographic solver with the exponential decay toward equal occupancy under symmetric migration. Numerical agreement is checked to within one part per million in absolute probability. The finite simulations use a much looser ten-point tolerance. In the repeated merger run, mean occupancy at 560,000 years differs from expectation by 9.2 percentage points, so fine differences in the conditional shares merit little weight. [Lean](StemDecode.lean) checks only the frequency and contrast arithmetic given rounded bounds. [Plot code](plot_stemdecode.py) reads the aggregate report. No human sequences are included.
