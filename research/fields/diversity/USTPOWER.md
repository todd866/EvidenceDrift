# Do the Ust’-Ishim checks recognise repeated contact?

> **Working simulation · open for review.** AI-assisted comparison of six histories on public marker positions, using synthetic genomes and published measurements. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20power). A full simulation of segment detection would be especially useful.

**None of 5,000 histories with repeated contact passed all the checks we previously applied to single-event histories.** The one-event control also produced zero passes in 1,000 draws. Our [earlier zero](USTSHAPE.md) therefore provides little reason to move from one event to several. The more revealing result is where the measurements disagree.

Suppose a population moved through Southwest Asia over many generations. Repeated encounters might have occurred close together in time, or in widely separated episodes on different branches of the population. Both can contribute ancestry to a later individual. Two well-separated episodes in this experiment often leave a much stronger signature in segment lengths than the one reported for Ust’-Ishim, even when the average segment length looks plausible.

## Give each history the same hurdles

We simulated 1,000 diploid genomes per row. Rates correspond to generations before the individual under the idealised model. Percentages describe the younger contribution to expected Neanderthal tract length. Intervals spread that length uniformly over time. The three count columns are separate checks on the same genomes. No genome passed both the complete curve and segment checks.

| History | Reaches curve improvement | Passes all three curve checks | Passes both segment checks, uncapped fit |
|---|---:|---:|---:|
| One event at 111 | 13 | 0 | 400 |
| 21.8 and 206, 31% younger | 134 | 7 | 0 |
| 21.8 and 206, 43% younger | 122 | 5 | 0 |
| 50 and 190, 49.5% younger | 52 | 2 | 5 |
| Spread over 10–245 | 66 | 1 | 9 |
| Spread over 50–170 | 26 | 1 | 231 |

- **Curve.** We refit [Moorjani et al., Figure S2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=30). Two fixed rates of 21.8 and 206 must improve explained variance by at least 3.63 percentage points over a fitted single rate. The [distance-window checks](USTSHAPE.md) also require a single rate of at least 249 through 1 cM and 80–105 through 10 cM. The observed full rate is 91.
- **Segments.** We use the range of six estimates from [Sümer et al., Supplementary Table 13.2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=109). The fitted single rate must be 103.69–118.34 and twice the log likelihood gain from a second rate at most 1.63. These are exploratory cutoffs, drawn from different settings on one genome.

Changing the younger share from 31% to 43% brings the median segment rate from 136.1 to 112.7, inside the target range. Yet the median gain from fitting a second rate rises from 42.24 to 50.33. Matching a mean can conceal a larger disagreement about the distribution.

## What if the cutoffs are too strict?

We compared how unusual the published combination looks among the 1,000 draws from each history. We used the three curve measurements, segment rate, likelihood gain and [inferred count of segments](USTDATE.md). We kept each of the six published segment settings intact instead of mixing their limits. The table shows ranks out of 1,001 including the observation. **Small ranks mean the observation looks unusual.** Ranges span the six settings on one individual.

| History | Curve alone, neighbours | All six, neighbours | All six, marginal tails |
|---|---:|---:|---:|
| One event | 45 | 50–191 | 87–259 |
| 21.8 and 206, 31% | 831 | 2–14 | 21–225 |
| 21.8 and 206, 43% | 922 | 1–3 | 40–123 |
| 50 and 190 | 184 | 6–96 | 38–257 |
| Spread over 10–245 | 321 | 20–203 | 138–430 |
| Spread over 50–170 | 81 | 40–290 | 72–482 |

For the neighbour comparison we transform each measurement to a normal score using its average rank minus half a rank, divided by 1,001, then applying the inverse standard normal distribution. We count how many rows have an equal or greater Euclidean distance to their tenth nearest other row. This can pick up combinations in sparse parts of the simulated distribution even if each coordinate alone looks ordinary.

For the other comparison we count the fraction at or below and at or above each value, double the smaller fraction and cap it at one. We sum the negative logarithms of these tail scores and count rows with an equal or larger sum. This second measure is less sensitive to unusual combinations of ordinary values. For example, with 31% younger length one setting gives rank 225 by marginal tails and 12 by neighbours. The two measures can disagree about the strength of the mismatch.

The ranks describe each simulation separately. They are neither model probabilities nor calibrated tests of migration routes. We chose the measurements after examining this individual, share the same marker layout across draws and combine results from two studies. A broad distribution can accommodate many outcomes without predicting any one of them precisely.

## A limitation in our earlier segment fits

[Table 13.2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=110) reports a faster rate above 900 in four of six Ust’-Ishim rows. Our previous two-start fit stopped after 40 expectation-maximisation steps and capped rates at 900. This excluded some solutions available to the authors. In particular a very fast exponential can accommodate a few lengths just above the detection cutoff. Interpreting such a component as a dated encounter would be risky.

The tables above use an [uncapped refit](ustem.cpp) with three starts, retaining the best likelihood including the single-rate solution. We use the reported stopping rule of a log likelihood change below 10⁻⁸ or 1,000 updates, with a guard for empty components. Starting values are ours. Some best fits still occur at the last iteration. The segment pass count for one event falls from 490 to 400, and for the narrower sustained contact history from 307 to 231. The combined pass count stays zero throughout. The [output](ustpower.txt) gives the earlier settings first and labels the refit separately.

## Historical interpretation and replay

We should keep the time spent in a [Southwest Asian network](OOAHUB.md) separate from the span of Neanderthal ancestry contributions. For example, the 50–170 interval covers about 3,480 years at 29 years per generation. We have no estimate here for the lifetime of a settlement or maritime tradition. A population could exchange technology for much longer than it received substantial genetic contributions. This genome supplies no location for the contacts.

Each simulation reuses the [marker and ancestry model](USTJOINT.md) with 2.42% expected occupancy and perfect detection of segments longer than 0.2 cM. For a sustained interval from a to b, a segment already present at a chromosome boundary draws its rate uniformly. New segment starts draw the square root of a uniform value between a² and b². This gives faster rates more starts to compensate for shorter lengths. Actual calling errors, map uncertainty, population structure and selection could change the comparisons.

Run `sh replay_ustpower.sh` here with curl, uv, a C++ compiler and Lean via elan. The [simulation](ustpower.py) checks source digests via the previous readers. [Tests](test_ustpower.py) include a direct neighbour calculation, likelihood recomputation and the six published weighted means. [Lean](UstPower.lean) checks the count above 900 and an integer identity for the segment update. It verifies no claim about prehistoric geography.
