# Can one episode of contact look like two at the published marker positions?

> **Working simulation · open for review.** AI-assisted comparison using public marker positions, published graph coordinates and synthetic genomes. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20joint%20marker%20check). A chromosome-by-chromosome analysis of the actual genome would be especially useful.

[Do the eleven matches hold up at shorter distances?](USTSHAPE.md)

**Yes, occasionally.** In one simulated genome, the true rate was 111 generations. Segment lengths gave 104.53 and showed little improvement from adding a second rate. Yet pairs of markers gave 91, just as in our [refit of the published Ust’-Ishim graph](USTPLOT.md). Adding a second rate improved the simulated curve even more than it improved the observed one.

This example matters for reconstructions in which one encounter occurred before people left a Southwest Asian hub and another during dispersal. A single event can produce some of the evidence we might use to tell those stories apart. The example was selected after examining 2,000 draws. It demonstrates a possibility and gives no probability for that historical account.

## What changed since the zero matches?

[Our earlier comparison](USTSPAN.md) represented the opportunity for pairs of sites by the available length inside each ancestry tract. Here we place tracts along 22 chromosomes, then compare six readings of the same simulated diploid genome. Two readings use exactly the same ancestry at different marker positions. This holds chromosome boundaries, overlapping stretches on different copies and the underlying population history fixed.

Of 2,000 simulated single-event genomes, 1,793 showed weak segment evidence for a second rate. Of those, 977 also matched the reported segment rate range. We calculated the curves for these 977. Each column below keeps all the conditions to its left.

| Measurement | Also reaches observed curvature | Also pair rate 80–105 | Also 111–140 segments |
|---|---:|---:|---:|
| Length available within tracts | 0 | 0 | 0 |
| Uniform random positions, known ancestry | 0 | 0 | 0 |
| Published positions, known ancestry | 11 | 4 | 3 |
| Published positions, simulated alleles | 11 | 5 | 4 |
| Random subset, simulated alleles | 7 | 3 | 3 |
| More dispersed subset, simulated alleles | 4 | 1 | 1 |

Ten of the eleven matches in the two full published-position rows were the same genomes. Simply using those positions was sufficient for the result to appear with exact ancestry. Each panel is one fixed layout. These counts do not estimate how often a newly sampled layout would give the same answer.

## Which chromosomes carry the result?

In the opening example, replicate 1652, the two-rate gain was 5.16 percentage points of explained variance. Removing chromosome 5 brought that down to 0.72 points, below the observed 3.63. Removing any one of the other 21 chromosomes kept it above the threshold. In ten of the eleven simulated-allele matches at least one deletion lost the curvature result. One retained it across all 22 deletions. We held the segment screen fixed to isolate changes in the curve.

**The chromosome number belongs to the simulation.**

**Correction.** The 50 Mb block jackknife in [Moorjani et al., Note S2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=13) concerns simulated genomes. [Note S1](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=11) describes Bayesian standard errors for ancient genome ages. An additional check on the real genome would repeat both fits while omitting each chromosome, then repeat with dispersed markers. We cannot infer which actual region, if any, dominates from the published pooled curve.

## Can genuine mixtures also pass?

We ran 2,000 fresh histories for each row below. The younger share refers to total Neanderthal tract length in expectation. We chose the first two mixtures to approximate [bounded fits](USTSPAN.md) and the last to approximate the [site-pair estimate](USTPAIR.md). Each is one parameter choice.

| Rates | Younger share | Weak segment evidence | Also segment rate in range | Also curvature with simulated alleles |
|---|---:|---:|---:|---:|
| 10 and 180 | 32.7% | 84 | 0 | 0 |
| 50 and 190 | 49.5% | 73 | 13 | 0 |
| 21.8 and 206 | 31.023% | 43 | 0 | 0 |

Most mixture draws fail before marker placement enters the comparison. Segment lengths here are known perfectly above a threshold. [Adding breaks](USTPAIR.md) can change their distribution substantially. These results cannot rank real migration histories without modelling detection and the probability of observing all the other features of the genome. For the coastal question, the duration of a trading or technological network could differ greatly from the duration of ancestry exchange.

## Measurements and assumptions

- [Moorjani et al., Figure S2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf#page=30) supplies the diploid curve. We average ten successive points at a time from 0.2 to below 10 cM. Fitting rates 21.8 and 206 with positive amplitudes and a constant improves explained variance by 0.0363382 over the best single rate on an integer grid of 1–400. The full 0.02–10 cM single fit searches integers 2–350. The 80–105 band is an illustrative tolerance around 91.
- [Sümer et al., Tables 13.1–2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=107) motivate the segment thresholds. Twice the fitted log likelihood gain must be at most 1.63 and the inverse mean excess above 0.2 cM must fall in 103.69–118.34. The count range is [inferred](USTDATE.md). These ranges combine settings on one genome. Our two-start mixture optimisation can miss a better fit. The joint screen is exploratory.
- We reuse the [marker experiment](USTSITES.md) with 2.42% expected occupancy, exponential gaps and chromosome-end clipping. Each copy carries the simulated allele with probability 0.60 inside and 0.01 outside Neanderthal ancestry. The [public map](https://github.com/priyamoorjani/Neanderthal_dating/blob/2ad9e49c051091fe6c1a977294aa2500cdb354a2/examples/ascertainment0_Hinch_Smap.snp) has 221,482 positions. Both subsets contain 78,055. The dispersed subset samples at most one marker per 0.002 cM cell. Actual coverage, allele frequencies and genotype filters are unknown here.

Run `sh replay_ustjoint.sh` here with curl, uv, a C++ compiler and Lean via elan. The [script](ustjoint.py) checks both input digests via the earlier readers. [Output](ustjoint.txt) includes every qualifying simulated-allele replicate. [Tests](test_ustjoint.py) compare chromosome subtraction with fresh pair enumeration. [Lean](UstJoint.lean) checks only the algebra of recovering the covariance numerator after deletion.
