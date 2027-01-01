# Can uneven DNA evidence imitate a second source of Neanderthal ancestry?

> **Working simulation · open for review.** AI-assisted audit of public analysis code and archived preprint estimates. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Chagyrskaya%20match%20denominators). The most useful missing information is the distribution of sampled derived-site counts within each site and sequencing method.

[Follow-up — the best matches challenge the six-or-60 model.](NEANDTAIL.md)

**The captured early genomes are hard to explain with a single match probability when segments carry similar amounts of information. Our conclusion changes when some segments carry very little.** The paper's 15-site cutoff alone cannot settle which simulation is closer to the data.

[Iasi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184710/) describe an unusual group of segments in the earliest modern Eurasian genomes. Some match a Neanderthal from Chagyrskaya Cave especially poorly. One historical possibility is that people moving through Eurasia repeatedly encountered different communities whose descendants later became rare. Another is that measurements with different precision make a single population look more varied. Both could happen together.

## Follow one segment through the code

The [matching script](https://github.com/LeonardoIasi/Neandertal-ancestry-through-time/blob/c40fef4b488cc17ddf689e9a7841270b4f5b5be6/run_Admixfrog/Phylogenetic_fragment_analysis/Diagnostic_matching.R#L235-L237) counts sites carrying the derived allele in the reference. The [bootstrap calculation](https://github.com/LeonardoIasi/Neandertal-ancestry-through-time/blob/c40fef4b488cc17ddf689e9a7841270b4f5b5be6/run_Admixfrog/Phylogenetic_fragment_analysis/Diagnostic_matching.R#L275-L284) divides shared derived calls by derived calls sampled in the human. The [analysis](https://github.com/LeonardoIasi/Neandertal-ancestry-through-time/blob/c40fef4b488cc17ddf689e9a7841270b4f5b5be6/Analysis/Script_Figure_2_Analysis_of_Spatiotemporal_patterns_of_Neandertal_Ancestry.Rmd#L3216-L3236) filters on at least 15 reference calls and a mean match rate of at least 0.3.

Suppose three sites carry the derived allele in both genomes, twelve only in the reference and three only in the sampled human. The reference count is 15. The human denominator is six. With deterministic calls the match rate is 3/6 and passes. This construction establishes what the filters allow. We do not know how common such segments were.

## Fit the same average and spread five ways

For each sequencing method we used the single-normal mean and standard deviation from [preprint Table S14](https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-2.xlsx). Each simulated segment has one of two counts of independent trials, with the same probability of matching across all segments in a scenario. We condition each binomial distribution on a rate of at least 0.3. We solve for the common probability and the fraction with fewer trials so the resulting mean and variance match the reported values. The trial counts are hypothetical. They approximate precision and omit read resampling and linkage.

Each row represents 2,000 independent simulated datasets of 228 captured segments. We compare twice the log likelihood gain from fitting two normals against one with the reported 32.887. The stricter column also requires a lower component at least as heavy and means at least as far apart as reported (approximately 5.91% and 0.273 respectively).

| Trials per segment | Share with fewer trials | Gain at least as large | All three thresholds | Expected perfect matches per dataset |
|---|---:|---:|---:|---:|
| 16 or 17 | 22.7% | 0 | 0 | 2.71 |
| 15 or 80 | 87.1% | 0 | 0 | 3.75 |
| 10 or 60 | 51.8% | 63 | 7 | 8.36 |
| 6 or 60 | 29.8% | 650 | 128 | 13.88 |
| 4 or 120 | 28.0% | 385 | 232 | 22.35 |

For 116 shotgun segments the gain threshold was lower at 7.628. With 37 or 38 trials, 73 runs reached it and two also reached the weight and separation thresholds. With six or 60 trials the counts rose to 858 and 251. Each method uses its own reported thresholds. Monte Carlo standard errors for these frequencies are at most 1.12 percentage points. Zero hits leaves room for rare events.

**The upper tail offers a check on the lower tail.** The six-or-60 model produces around fourteen perfect matches in the captured sample. A scarcity of such matches would count against this particular model. Averaging over uncertain calls can itself reduce perfect matches, so a proper comparison needs the same read sampling in the simulations. Counting only unusually poor matches would miss this constraint.

## How much does the fitting code matter?

The [public routine](https://github.com/LeonardoIasi/Neandertal-ancestry-through-time/blob/c40fef4b488cc17ddf689e9a7841270b4f5b5be6/Analysis/Script_Figure_2_Analysis_of_Spatiotemporal_patterns_of_Neandertal_Ancestry.Rmd#L3151-L3264) normally copies the second component's standard deviation to the first. It returns five numbers including both standard deviations. Subtracting the two single-normal parameters gives three degrees of freedom in the code. That explains the [previous table check](NEANDEARLY.md). It does not establish that the chi-square approximation is valid.

We independently implement that update and repeat with a shared variance pooled over both components. The six-or-60 captured result moves from 650 to 653 gains and from 128 to 131 joint hits. Both use the same starting values, tolerance and 1,000-iteration cap as the public routine. Some runs reach the cap, including 1,006 of the 2,000 shotgun runs with 37 or 38 trials under the first update. No threshold hits reached the cap. The [report](neandmix.txt) includes these counts and gains below −0.001. We use an exact single-normal optimum and numerical guards for vanishing components. This is a sensitivity analysis of the fitting procedure, without the original segment observations.

The broad historical question remains open. Multiple contacts could involve closely related groups and leave a single peak. Conversely the synthetic examples show a way to generate an apparent second component without separate contact. The simulations address similarity to Chagyrskaya alone. They leave the separate early Altai affinity comparison intact.

## Reproduce

Run `sh replay_neandmix.sh` here with curl, uv and Lean via elan. The [simulation](neandmix.py) uses the [existing hash-checked reader](neandearly.py). [Tests](test_neandmix.py) check the cutoff, moments and direct iterative updates. [Lean](NeandMix.lean) checks only the binary site-count construction. The final journal workbook and raw segment file were unavailable for this audit.
