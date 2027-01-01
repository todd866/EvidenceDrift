# Can the released ancestry decoder find an archaic affinity without two modern stems?

[A comparison using five independently fitted histories](STEMDECODE.md) checks whether recurrent exchanges can produce similar assignments.

> **Working simulation · open for review.** AI-assisted control using pinned cobraa-path functions on synthetic genomes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cobraa%20decoder%20control). A full calibration would fit the demographic parameters separately to every simulated history before decoding.

**Yes. With one ancestral population on the modern human side, the decoder still labels some regions as less likely to come from A. Those regions differ more from the simulated archaic genome.** Yet a second comparison favours the authors' interpretation. Giving the archaic genome a real connection to A comes closer to reproducing both the prevalence and divergence of those regions than connecting it to B.

The [80/20 paper](https://www.nature.com/articles/s41588-025-02117-1) compares the divergence of modern human DNA from Neanderthal and Denisovan DNA across regions assigned different probabilities of ancestry from A. In the [earlier reading of Figure 5](ARCHAICLINK.md), about 18% of the plotted regions scored below 0.60 for A and 59% scored at least 0.90. Their mean divergence differed by 8.70 and 9.08 differences per 10,000 bases, respectively. The figure is subsampled, so the plotted shares are approximate comparison targets.

My first control forced the same proportion of simulated windows into each group by sorting them on the number of differences between the two human DNA copies. **That shortcut mattered.** With a fixed genealogy and 30% variation in local mutation rate, the shortcut produced a gap of 9.17. With the released decoder and the same type of fixed genealogy, only 114 of 4,096 windows scored below 0.60. A large gap among such rare windows misses a major feature of the graph.

## Let the family tree change along the chromosome

I simulated recombining chromosomes with [msprime](https://academic.oup.com/genetics/article/220/3/iyab229/6460344). Each comparison uses 4,096 windows. Every history includes an archaic lineage. Only the last two histories in the table give the modern population two ancient sources. The decoder always assumes there were two. Its low and high groups emerge from the observations.

| Simulated history | Low A | High A | Low minus high divergence | Fresh mutation gap |
|---|---:|---:|---:|---:|
| One modern stem | 10.7% | 57.2% | 5.11 | 3.52 |
| One stem, 20% rate variation | 11.0% | 57.8% | 6.21 | 4.96 |
| One stem, 30% rate variation | 10.6% | 58.3% | 7.76 | 6.56 |
| Two stems, archaic joins A | 17.4% | 57.1% | 7.19 | 6.46 |
| Two stems, archaic joins B | 16.8% | 58.0% | −0.81 | −1.42 |

The last column draws independent mutations on the same local trees at the same rates to measure divergence. This removes reuse of particular mutations. It retains the fact that a region where the two modern copies have unusually deep ancestry can also have deep ancestry relative to the archaic. The one-stem gap therefore survives even with a constant mutation rate and independent mutations.

The one-stem run with 30% variation gets closer to the plotted gap than the A run does, yet produces far fewer low-A regions. The B run gets close to the group sizes but misses both the direction and the absolute distances. Its mean divergences are 20.49 and 21.31, compared with about 20 and 11 in the graph. The A run gives 17.49 and 10.30. The histories are illustrative, with no optimisation or probability assigned to any of them.

## What changes in the historical reconstruction?

I give the A connection more weight than I did after the direct sorting exercise. At three assumed recombination settings, the constant-rate one-stem gaps range from 4.48 to 5.41, the A gaps from 6.81 to 7.51 and the B gaps from −0.81 to −0.52. This comparison still depends on the specified bottleneck and source sizes. Other histories with repeated contact deserve the same test. A wholly separate [held-out comparison](COBRAAFIT.md) favours structure over a freely mixing population. The one-stem control here deliberately applies a structured decoder to a history which might lose that prior comparison.

The lesson for Out of Africa is narrow. Relative affinity to archaic genomes can help order population separations. Assigning a continent to either ancestral branch still requires geographical evidence. A much later [Southwest Asian staging region](OOAHUB.md) could have connected descendants of both.

## What was actually run?

* **Decoder.** The [v1.1 release](https://github.com/trevorcousins/cobraa/tree/a7747a642f8022db087c13fbc1df3440ee093ff3) supplies the transition matrix, stationary distribution, emission probabilities and scaled forward and backward functions. We combine the state probabilities with weights 1 for AA, 0 for BB and ½ for AB. Following the [workflow](https://github.com/trevorcousins/cobraa/blob/a7747a642f8022db087c13fbc1df3440ee093ff3/reproducibility/inference_realdata/Snakefile), we use 32 time bins, spread parameters 0.075 and 50, boundaries 13 and 21, 100-base observations and every tenth posterior position. Each 10 kb score averages ten such positions.
* **Inputs we chose.** We approximate A's effective sizes by the median of the seven matching coloured step curves in Figure 4b, rounded to hundreds. Six curves cover the first interval. We carry the last visible value forward one interval. We use 39,200 for B, 0.21 for its contribution and 0.0008 for scaled mutation. The decoder's scaled recombination inputs per bin are 0.025, 0.05 and 0.075, with 0.05 in the table. These are sensitivity settings. We did not recover individual fits, optimise parameters, apply genomic masks or rerun variant calling.
* **Genealogies.** Sixteen independent 2.56 Mb blocks per history contain two modern copies and one archaic copy sampled 2,500 generations ago. Recombination is 10⁻⁸ per base per generation. In the one-stem model, the modern population of effective size 16,000 joins the archaic lineage 20,000 generations ago in a root population of size 19,000. In the two-stem models, tracing backwards, modern copies choose A or B at 10,119 generations, the archaic joins the chosen source at 20,000, and the sources meet at 51,436. A has size 16,000 until 41,000 generations back and 2,000 thereafter until reunion. B has size 39,200. The fixed-tree comparison follows the preceding note.
* **Mutations.** The midpoint tree approximates each 100-base bin. We use independent Poisson counts on the shared and exclusive parts of the two comparison paths. The expected rate is 1.25 × 10⁻⁸ per base per generation, multiplied by an independent lognormal factor per 10 kb window with the indicated coefficient of variation. That variation is hypothetical. One modern copy is compared with the archaic throughout. The original paper randomly samples alleles and uses widely spaced windows. Our adjacent windows are correlated. The [report](pathcontrol.txt) gives ranges after dropping each independent block in turn, not confidence intervals.

## Replay

Run `sh replay_pathcontrol.sh` here with curl, sha256sum, uv and elan. The script downloads five hash-checked upstream modules into temporary storage and executes their numerical routines. [Code](pathcontrol.py) uses the [PDF check](cobraafit.py) for the plotted sizes. [Checks](test_pathcontrol.py) compare the posterior to an independent unscaled recursion on short inputs and check state emissions, stationarity and transition sums. [Lean](PathControl.lean) checks only the shared-path arithmetic and a count inequality. All genomes are synthetic.
