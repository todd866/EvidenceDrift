# How many episodes of contact can one Siberian genome resolve?

> **Working reanalysis · open for review.** AI-assisted refit of published curves. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20covariance). Chromosome-level data would let us repeat the comparison across independent stretches of genome.

[Can bounded histories also explain the segment lengths?](USTSPAN.md)

A population that lingered in Southwest Asia could have met Neanderthals repeatedly. So could people dispersing along different routes and meeting again. Can the roughly 45,000-year-old Ust’-Ishim genome distinguish two encounters from a broader history?

**Two rates fit best among three curves. A continuous spread captures 92% of the improvement over one rate when predicting missing interior distances in the diploid panel.** That leaves room for more histories than a literal reading of two dates suggests. None of these curves locates the encounters or identifies where maritime technology accumulated.

## Recovering the measurement

Nearby genetic markers tend to retain shared ancestry longer than widely separated markers as recombination breaks up inherited DNA. [Moorjani and colleagues, Note S1 and Figure S2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=30) already reported sensitivity to the distance range and considered two episodes. We ask how the fitted shapes predict missing portions of their graph.

The PDF contains 9,981 diploid point symbols at distances of 0.020 through 10.000 centimorgans (cM), spaced by 0.001 cM. Two alternative ways of calling the same genome each show 9,980 points. One bin each at 0.973 and 6.147 cM respectively is absent. We skip these bins. The script aligns symbol origins to each fitted line allowing a fixed glyph offset. It reverses the vertical coordinate and standardises within panel. A free intercept and amplitude absorb those affine changes.

| Genotype call | Rate from printed line | Refit points through 10 cM | Through 1 cM | Two rates through 10 cM |
|---|---:|---:|---:|---:|
| Majority | 90.38 | 90.88 | 322.58 | 21.54, 224.68 |
| Random allele | 92.65 | 92.46 | 253.48 | 15.48, 200.47 |
| Diploid | 91.03 | 91.03 | 248.76 | 21.80, 208.96 |

Rates are per Morgan before genetic map correction. They have a generation interpretation under the idealised pulse model. We have no raw genotypes here. Agreement with the printed diploid line checks extraction. The cause of the small discrepancies in the other panels remains open. Even for diploid calls the slow rate hits our lower bound of 1 through 8 cM. Adding the last 2 cM changes it to 21.80.

## What survives leaving distances out?

Fit by unweighted least squares with a constant plus one exponential, two exponentials, or a continuous gamma mixture. For distance d in Morgans, gamma mean m and shape h, the mixture averages exp(−rd) over rates r to give (1 + md/h) raised to −h. This is a flexible comparison curve. It allows arbitrarily recent and old contributions and its weights need not equal migration fractions. We bound individual fitted rates and the gamma mean at 1–900 and shape at 0.01–100. The two-rate search keeps positive-amplitude solutions from three starts. Optimisation can find local minima.

Hide each 1 cM interval in turn, refit on the rest and sum squared prediction errors in standardised units. The table pools the eight interior intervals from 1 to 9 cM, where data remain on both sides. Lower is better.

| Call | Single | Two | Continuous | Share of gain recovered |
|---|---:|---:|---:|---:|
| Majority | 3032.01 | 2603.60 | 2625.38 | 95% |
| Random allele | 3105.52 | 2623.48 | 2692.74 | 86% |
| Diploid | 2328.24 | 1879.22 | 1916.89 | 92% |

The diploid fraction is (2328.24 − 1916.89) / (2328.24 − 1879.22). The two-rate curve wins six of eight interior intervals against the continuous curve. **Extrapolation fails differently.** Hiding 9–10 cM favours the continuous curve in all panels. Hiding the first interval sends the fast rate to 900 in all three. Its unconstrained amplitude can grow enormous where the fast component has already decayed away at the training distances. Diploid error then exceeds two billion versus 2,833 for one rate and 1,032 for the continuous curve, itself at a mean of 900. Bounds and amplitude constraints matter greatly here.

These exploratory splits share markers, chromosomes and one individual. The three panels reuse that individual. The error ratios measure curve prediction and give no probability for a migration history. [Marker spacing simulations](USTSITES.md) give another reason to check how sites contribute. A stronger geographical comparison would need dated genomes along the [proposed hub and dispersal routes](OOAHUB.md) and a model predicting their differences.

## Reproduce

Run `sh replay_ustplot.sh` here with curl, uv and Lean via elan. The [script](ustplot.py) checks the source PDF digest and extracts coordinates locally. [Output](ustplot.txt) includes all folds, with 0 and 9 denoting the ends. [Tests](test_ustplot.py) recover synthetic rates. [Lean](UstPlot.lean) checks only the lower bound of 91% given rounding bounds on the three diploid errors.
