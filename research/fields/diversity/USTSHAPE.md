# Does a simulated match survive a change of scale?

> **Working reanalysis and simulation · open for review.** AI-assisted comparison using published marker positions, coordinates from a published graph and synthetic genomes. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20distance%20windows).

**Follow-up.** [The same checks also miss repeated contact](USTPOWER.md). Across six simulated histories, the all-or-nothing comparison gives little basis for choosing among them.

Our [previous example](USTJOINT.md) made one episode of Neanderthal contact look like two on several measures. **That example fits the long-distance estimates remarkably closely and fails at short distances.** This limits how much historical weight we can put on the match.

![The published curve and simulation 1652 give rates of 91 at 10 cM and diverge to 249 and 1 at 1 cM.](ustshape.svg)

We varied the upper distance limit while keeping the lower limit at 0.02 centimorgans (cM). Each point estimates a single decay rate per Morgan with a free constant and amplitude. The lines connect separate fits. These are uncorrected rates. Reading them as generations requires a demographic model.

| Upper limit in cM | 1 | 2 | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| [Diploid Ust’-Ishim graph, Figure S2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=30) | 249 | 144 | 161 | 124 | 103 | 91 |
| Single-event simulation 1652 | 1 | 120 | 143 | 122 | 102 | 91 |

The 1 is the search floor. Over a short range an exponential can approach a straight line as its rate falls and the amplitude and constant compensate. Fitting two rates freely over the full curve gives 15 and 161 for this simulation versus 22 and 209 for the observed curve. A different simulation, 904, comes close on those two rates at 24 and 204 but gives a single rate of 129 over the full range.

## A check on fresh simulated histories

We revisited the original 2,000 draws and generated three new batches of 2,000 with different seeds. All use one event at 111 generations, the [same public marker positions](https://github.com/priyamoorjani/Neanderthal_dating/blob/2ad9e49c051091fe6c1a977294aa2500cdb354a2/examples/ascertainment0_Hinch_Smap.snp) and the [same simulated allele and segment model](USTJOINT.md). New random draws check how often the result recurs under these assumptions. They add no ancient individuals.

We retained segment rates of 103.69–118.34 with twice the log likelihood gain from a second rate at most 1.63. We then required the improvement in explained variance from fitting rates 21.8 and 206 over the best single rate to reach the observed 3.63 percentage points over 0.2 to below 10 cM. These are the earlier curvature and segment checks, motivated by [Sümer et al., Tables 13.1–2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=107).

| Which conditions hold? | Original 2,000 | Fresh 6,000 |
|---|---:|---:|
| Segment checks | 977 | 2,898 |
| Segment checks and curvature | 11 | 35 |
| Both plus 10 cM rate in 80–105 | 5 | 4 |
| Both plus 1 cM rate at least 249 | 0 | 3 |
| Both plus both rate conditions | 0 | 0 |

The 1 cM comparison was chosen after seeing the original simulations. The upper limit matters even within the real graph. At 0.75, 1, 1.25 and 1.5 cM the fitted rates are 107, 249, 198 and 153. Among the four fresh cases passing the other checks including the full rate band, the counts reaching those respective thresholds are 1, 0, 1 and 1. The zero rests on very few opportunities. These one-sided checks also accept overshoots. They do not measure closeness to the entire curve.

The original eleven span the observed fraction of variance explained by a fixed two-rate fit and the observed correlation measure for adjacent residuals. The short-distance disagreement stands out because it affects the apparent dates. Marker spacing alone can reproduce some summaries. We have limited evidence for how often a single event could mimic the whole pattern, or how often genuine mixtures would pass the same checks.

## Where the history enters

[Fu et al.](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2014_Fu_Nature_UstIshim_1.pdf#page=1) describe a femur eroding from alluvial deposits along the Irtysh, with uncertain precise provenance and possible freshwater foods in the diet. This gives a concrete inland connection to aquatic resources. Neither the river setting nor these fitted rates place earlier encounters on a particular route out of Southwest Asia. Connecting a coastal population network to this individual would require additional geographical evidence.

## Replay

Run `sh replay_ustshape.sh` here with curl, uv, a C++ compiler and Lean via elan. The [code](ustshape.py) searches single rates 1–900 in unit steps and reuses the [continuous two-rate fit](USTPLOT.md). The [output](ustshape.txt) reports the variance explained by the fixed pair and the sum of neighbouring residual products divided by total squared residuals. The [figure](plot_ustshape.py) uses the first batch. [Tests](test_ustshape.py) include a direct least-squares comparison. [Lean](UstShape.lean) checks only the minimum symmetric tolerance for a common value to cover the two rounded observations.
