# Can the same ancestry stretches give both Ust’-Ishim dates?

> **Working simulation · open for review.** [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20paired%20clocks). AI-assisted comparison using synthetic DNA tract lengths. Applying both original methods to the same simulated genotypes would be a stronger test.

[How does marker spacing affect these comparisons?](USTSITES.md)

**Breaking up long DNA stretches can weaken the segment evidence for two episodes of Neanderthal contact. It also changes the predicted dates.** In [the first calculation](USTDATE.md) we could hide much of the two-episode signal by adding breaks and adjusting the mixture. When we ask what that same mixture would imply for pairs of sites, it misses the other clock badly.

This matters for histories of the early expansion across Eurasia. A distinct second encounter in the ancestry of a Siberian person would complicate attempts to date one departure from a Southwest Asian hub. The discrepancy between these two methods alone gives little basis for deciding whether such an encounter occurred, where it happened or how long contact lasted.

## What each method sees

[Sümer and colleagues, Supplementary Tables 13.1 and 13.2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=107) report two analyses of the same genome. Correlations between genetic sites give a single date of 91.7 generations before death using full genotypes and a better fit at 21.8 and 206 generations together. The lengths of detected segments give single dates of 103.69–118.34 generations and little improvement from another date.

A tract of length L contains a span of max(L − d, 0) possible starting positions for two sites separated by d. A long tract can therefore influence many pairs while appearing only once in the segment count. We use this within-tract span as a proxy for ancestry covariance. It omits pairs in different tracts, the frequencies of informative alleles, sampling noise at markers and map corrections.

For exponential tract lengths with rates y and o, let f be the recent fraction of total tract length before detection. At distance d in Morgans our expected pair curve, scaled to one at zero, is

    f exp(−yd) + (1−f) exp(−od).

The recent fraction among tracts longer than cutoff c instead weights the components by f y exp(−yc) and (1−f) o exp(−oc). The single segment rate is the inverse of the resulting weighted mean excess length. The percentages below refer to Neanderthal stretches, never to the entire genome.

## Match one clock and predict the other

Following the window in [Moorjani and colleagues, Note S1](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=9), we fit an exponential with free amplitude and constant from 0.02 to 10 cM in 0.001 cM steps. We use the segment study's 0.2 cM cutoff.

| Fit target | Recent share by length | Recent share by retained count | Predicted segment date |
|---|---:|---:|---:|
| Full genotype, 91.7 generations | 31.0% | 6.4% | 133.4 generations |
| Random allele, 86.8 generations, rates 22.8 and 203.3 | 32.7% | 7.2% | 129.2 generations |

Starting the pair fit at 0.2 cM moves the first prediction to 146.8. Omitting the constant moves it to 160.1. Working backwards from the observed segment range with the full-genotype rates requires 38.6–46.4% recent length and predicts pair dates of 56.6–71.3 generations.

Now suppose the segment caller inserts independent breaks but the underlying genetic sites remain intact. Adding 60 breaks per Morgan adds 60 to both segment rates in expectation. Keeping the segment date at 110 generations then requires 79.3% recent length. Its predicted pair date is **29 generations**, far from 91.7. The break rate is an illustration, with no estimate of the actual rate of false breaks.

## How much does a small sample change this?

We drew 4,000 independent histories per scenario, choosing the initial number of tracts to give about 125 retained before artificial breaks. We calculated the pair curve on those tracts and split them only for the segment analysis. The simulations use a 0.01 cM grid and integer fitted dates. The table counts histories passing successively stricter checks.

| History | Added breaks per Morgan | Both dates and count | Also better pair fit at 21.8 and 206 | Also small segment gain |
|---|---:|---:|---:|---:|
| Two episodes, matched to pair date | 0 | 39 | 38 | 0 |
| Two episodes, matched to segment date 110 | 0 | 31 | 30 | 0 |
| Single episode at 92 | 10 | 171 | 0 | 0 |
| Single episode at 110 | 10 | 90 | 0 | 0 |

The first check takes a pair date of 87–92 generations, a segment date of 103.69–118.34 and 111–140 retained stretches. These are descriptive ranges across methods, not confidence intervals. The second requires positive amplitudes and any reduction in squared error at the two fixed dates. The third allows twice the segment log likelihood gain up to 1.65, including rounding. It checks just one candidate mixture at those dates matching each simulated mean. A fully optimised mixture could improve further.

Widening the first check to 75–105, 95–130 and 95–160 respectively yielded up to **8 of 4,000** meeting all checks in a setting. Settings reuse draws. These counts do not give probabilities of historical events. The published fits use allele data and actual segment calls. Ancestral structure, linked tracts, marker selection and continuous contact could change the comparison. A mismatch in this simplified model cannot select among those possibilities.

## Reproduce

Run `sh replay_ustpair.sh` with curl, uv and elan. [Code](ustpair.py) reads the pinned supplement via [the earlier parser](ustdate.py). [Results](ustpair.txt) include the control histories, distributions and six settings that hold the expected segment rate at 110. [Tests](test_ustpair.py) check direct pair enumeration, both grid resolutions, length conservation and single-event limits. [Lean](UstPair.lean) checks the loss of within-tract pair positions at a cut and the effect of more retained segments at fixed total length. The latter condition can fail when fragments fall below the cutoff.
