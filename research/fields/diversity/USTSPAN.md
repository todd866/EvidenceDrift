# Can repeated contact explain both Ust’-Ishim measurements?

> **Working reanalysis and simulation · open for review.** AI-assisted reconstruction. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20joint%20check). The most informative comparison would run both published pipelines on the same simulated genotypes.

**Update.** [At the published marker positions](USTJOINT.md), some single-event genomes pass both checks. The zero matches here depend on how the measurement is modelled.

People moving through Southwest Asia could have met Neanderthals over thousands of years. Two concentrations of contact might reflect different branches of a network eventually meeting in one person's ancestry. A single prolonged period could also leave a curved genetic signal. How well can either history explain what we see in the Siberian Ust’-Ishim genome?

**Matching the average length of Neanderthal DNA segments is surprisingly easy. Matching the distribution of lengths at the same time as the correlations between sites is much harder.** None of twelve simulated histories produced both features together in 2,000 draws each under a simple model for how the measurements relate. The model assumes perfect segment detection and uniformly informative sites. [Real marker spacing](USTSITES.md) gives us reason to doubt that assumption.

## Fit the average first

We used [Moorjani et al., Figure S2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=30) and the [extraction and prediction checks](USTPLOT.md) for all three genotype calls. [Sümer et al., Tables 13.1–2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=107) give two rates of 21.8 and 206 for diploid site correlations. Their six segment estimates range from 103.69 to 118.34 with little improvement from adding a second rate. We treat that range as a target for sensitivity analysis. It spans different analyses of one genome and has no confidence level.

Consider a grid of rates r every five generations from 10 to 250 before death. Repeat with the youngest possible contribution moved back to 30 and 50. These bounds are scenarios. We ignore genetic map corrections. Let w be the fraction of total ancestry length contributed at each rate. In the [within-segment approximation](USTPAIR.md), the curve at distance d in Morgans is the sum of w exp(−rd), with free amplitude and intercept. Among detected segments above c = 0.002 Morgans, counts are proportional to w r exp(−rc). The inverse mean excess length is therefore

    sum(w r exp(−rc)) / sum(w exp(−rc)).

Search all uninterrupted intervals of equally weighted grid points whose ratio falls in the target range. Separately, mix two equally wide windows, allowing overlap. Choose their relative weights to make the ratio exactly 111, an illustrative middle value. This works by balancing opposite signs of the sums of w (r − 111) exp(−rc). The [output](ustspan.txt) also checks 104 and 118 for two isolated events. Width counts grid points. Width zero denotes the single-interval search, where target 111 allows the entire range and target zero removes the constraint.

Here are selected diploid fits. We refit after hiding each 1 cM block. Interior error sums squared prediction errors over the eight interior blocks. The last column hides the shortest distances, 0.02 to below 1 cM. Lower is better.

| Full fit, generations before death | Segment rate | Interior error | Shortest block error |
|---|---:|---:|---:|
| One interval 10–245 | 117.94 | 1955 | 577 |
| Two events 10 and 180 | 111 | 1886 | 1025 |
| Two windows 10–30 and 165–185 | 111 | 1871 | 1019 |
| Two windows 10–90 and 160–240 | 111 | 1925 | 647 |
| One interval 50–170 | 107.40 | 2095 | 562 |

The earlier unconstrained two-rate fit gave 1879 on the interior. Several histories come close. The ranking changes when we ask them to extrapolate. Repeated selection of the youngest allowed rate warns against reading a fitted boundary as an event date.

## Make the same segments supply both measurements

For each of four shapes at each of three lower bounds, draw 125 detected segments per replicate using the count weights above and exponential excess lengths. This count lies within the [estimated range](USTDATE.md). We reuse random numbers across scenarios. In each draw we ask two questions.

1. Does a second exponential improve the segment fit by at most 1.63 in twice log likelihood, the largest reported gain? We fit by expectation maximisation from two starts for 40 iterations with rates bounded at 1–900. Incomplete optimisation can make this weak-gain condition easier to satisfy.
2. Does the two-rate curve improve explained variance by at least 3.63 percentage points over the best single rate? This threshold comes from the diploid figure. We average each ten successive values from 0.2 to below 10 cM and use the 980 bin centres. We fit an intercept and positive amplitudes at 21.8 and 206 against a single rate searched over integers 1–400. Each simulated segment of length L supplies max(L − d, 0) possible starting span for pairs. Using only distances above the detection cutoff makes shorter segments irrelevant to that calculation.

| History | Weak segment gain | Curve improvement reaches threshold | Both |
|---|---:|---:|---:|
| Single rate 111 control | 1836 | 0 | 0 |
| 10–245 | 202 | 17 | 0 |
| 10 and 180 | 92 | 869 | 0 |
| 10–30 and 165–185 | 54 | 308 | 0 |
| 10–90 and 160–240 | 40 | 18 | 0 |
| 50–170 | 1071 | 0 | 0 |

Among weak-gain draws the largest curve improvement across these simulations was about 0.24 percentage points. Adding circularly shifted residuals from the observed two-rate fit, scaled relative to the fitted signal, still gave zero joint matches. This perturbation preserves some structure in the errors and cannot reproduce ancestry-dependent measurement bias. A preliminary check fixing the single comparison at 91.7 and sampling every tenth point allowed some joint matches, though none also matched the segment rate range. The table uses the stronger refitted comparison.

## What this changes historically

The apparent disagreement can arise upstream of any geographical interpretation. Actual sites contribute unevenly, pairs can cross ancestry boundaries, and a long segment can be broken into several calls. The observations also come from separate studies. Even contact spread over several millennia leaves tension under our simplified measurement model. Assigning two genetic rates to a stop in the Gulf and a later inland encounter would require evidence about those processes and locations. This experiment supplies no odds for either route.

Run `sh replay_ustspan.sh` here with curl, uv and Lean via elan. The [code](ustspan.py) uses the digest-checked PDF and a fixed seed. [Tests](test_ustspan.py) check window weights, excess lengths, curve comparisons and segment fitting. [Lean](UstSpan.lean) checks the cancellation and cutoff identities in integer units only.
