# Does the spacing of genetic markers change the Ust’-Ishim clock?

> **Working simulation · open for review.** AI-assisted comparison using published marker positions and simulated diploid genotypes. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20marker%20spacing). Applying the spacing comparison to actual genotypes with the original quality filters would be especially informative.

[How many contact episodes can the measured curve resolve?](USTPLOT.md)

**Two marker panels can agree closely because both sample the same parts of a chromosome heavily.** In this experiment, spreading a fixed number of markers across the genetic map usually brought the estimated date closer to the result from measuring the underlying stretches of ancestry. Random thinning preserved much of the original discrepancy.

Our [earlier paired simulation](USTPAIR.md) counted the space within each tract where a pair of sites could fit. The published method measures associations between alleles at specific sites. This distinction matters for reconstructing the history of modern humans moving through Eurasia. If method choice alone can move a contact date by several hundred years, assigning that contact to a stage of a migration needs additional evidence.

## What changes when sites have real positions?

We used the [221,482 positions in the public ascertainment 0 panel](https://github.com/priyamoorjani/Neanderthal_dating/blob/2ad9e49c051091fe6c1a977294aa2500cdb354a2/examples/ascertainment0_Hinch_Smap.snp). They span 28.98 Morgans across 22 autosomes between the first and last markers. Within our distance window they supply 185,263,021 pairs. Pairs share sites and ancestry stretches. Treating them as independent observations would exaggerate precision.

Each row below measures the same 100 simulated histories per column. Numbers are **median absolute differences in generations** from the earlier within-tract calculation on the very same stretches. That reference also fluctuates. It is not the true date of a mixed history.

| Site pairs used | One event at 110 generations | Two events at 21.8 and 206 generations |
|---|---:|---:|
| Uniformly sampled positions, exact ancestry | 4.5 | 6 |
| Published positions, exact ancestry | 20 | 34 |
| Published positions, simulated alleles | 21 | 35.5 |
| Random 78,055 of those markers | 21 | 38.5 |
| Same count spread across the map | 14 | 23 |

We selected one random representative per occupied 0.002 cM interval, then sampled 78,055 representatives. This limits dense clusters while retaining the original coordinates. It does not impose a minimum separation across interval boundaries. Compared with random thinning, this approach came closer to the tract reference in 74 of 100 single-event histories and 77 of 100 two-event histories. It did worse in 24 and 22 respectively. The subset size follows a comparison in [Moorjani and colleagues, Supplementary Note S1](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_1.pdf#page=9). Neither subset recreates their capture panel.

## What this means for the two clocks

The [Ust’-Ishim tables](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=107) give 91.7 generations from full genotype pairs and 103.69–118.34 from segments, a gap of about 12–27 generations in one direction. We compared the age from known simulated segments above 0.2 cM with the fitted site-pair age.

In the single-event case the segment age exceeded the pair age by at least 12 generations in 26 of 100 histories with simulated alleles at the published positions. It exceeded it by at least 27 in 15. **The discrepancy also ran the other way** by at least 12 generations in 43 histories. With the earlier tract-span approximation, those three counts were 4, 0 and 5. Marker placement can widen the disagreement without consistently shifting it towards the observed result.

In the two-event case the corresponding counts with simulated alleles were 61, 53 and 29. These scenarios use the published dates as inputs. Counting threshold crossings cannot decide between them. The real genome also has a specific pattern of improvement when fitting two dates. Our output tracks whether two fixed rates improve squared error at all, a much weaker condition than reproducing the published likelihood comparisons.

## What was simulated?

We generated two independent chromosome copies using alternating stretches of background and Neanderthal ancestry. The target ancestry fraction is 2.42%, using the paper's detected fraction as an approximate scale before filtering. The one-event scenario has exponential ancestry lengths with rate 110 per Morgan. The two-event scenario sets 31.023% of ancestry length at rate 21.8 and the remainder at 206, following the [earlier calculation](USTPAIR.md). We convert length shares to tract counts, use exponential background gaps and start each chromosome in equilibrium. Tracts stop at chromosome edges.

Exact ancestry counts range from zero to two per site. For simulated genetic markers each copy carries the selected allele with probability 0.60 inside and 0.01 outside these tracts. We also try 0.30 and 0.02 and randomly sample one allele per site. These are illustrative contrasts. We do not recreate the genealogy of the reference populations, background linkage, variable informativeness across sites, sequencing errors or map uncertainty. One fixed placement per panel is reused across histories. Uniform positions are drawn independently across the combined genetic span.

Following the [published covariance implementation](https://github.com/priyamoorjani/Neanderthal_dating/blob/2ad9e49c051091fe6c1a977294aa2500cdb354a2/src/neanderthal_dating.c), we count same-chromosome pairs in 0.001 cM bins labelled by their upper edge from 0.02 to 10 cM. Within each bin we subtract the product of the two marginal means from the mean product and apply the sample correction. We fit an exponential with free amplitude and constant on a grid of 2–350 generations. The simulation uses unrounded covariance, synthetic markers and no genetic map correction. It does not redate the fossil.

## Reproduce

Run `sh replay_ustsites.sh` with curl, uv, a C++ compiler and elan. The [simulation](ustsites.py) verifies the public marker file by hash. [Pair counting](ustsites.cpp) skips zero contributions and caches marker counts. [Tests](test_ustsites.py) compare against direct enumeration and sample covariance. [Lean](UstSites.lean) checks invariance of the covariance numerator when the allele coding is reversed at both ends. [Results](ustsites.txt) include all eight summaries in order, indexed from zero. No observed human genotypes are required.
