# Which clock puts Ust’-Ishim on the expansion map?

> **Working comparison · open for review.** AI-assisted reconstruction of published fits and simulations with synthetic lengths. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ust-Ishim%20clocks). The most useful check would pass simulated genomes through both original analysis pipelines.

**The Siberian bone gives a useful time marker. Turning its DNA into a date for one meeting with Neanderthals is much harder.** Two methods applied to this genome give sharply different evidence for two episodes of contact. The possibility of freshwater food affects the age of the bone, but leaves the distance in time between the genetic estimates unchanged.

**Follow-up.** [Measuring both clocks on the same simulated tracts](USTPAIR.md) shows why hiding the segment signal by adding breaks can worsen agreement with the site-pair date.

## Three readings of one genome

[Fu and colleagues, Supplement 18](https://www.eva.mpg.de/documents/Nature/Fu_Genome_Nature_2014_Suppl_2066008.pdf#page=105) estimated 331 ± 99 generations from a single episode to the person's death. The [Ranis study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11839475/) revisited Ust’-Ishim alongside two early European genomes. We extracted the Siberian rows of [Tables 13.1 and 13.2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=107). Ages below use 29 years per generation and an illustrative bone age of 44,239 calendar years before present.

| Reading | Generations before death | Implied years before present |
|---|---:|---:|
| Original single event | 331 | 53,838 |
| Later analysis of correlations between genetic sites, full genotypes, one event | 91.7 | 46,898 |
| Same correlations, two events | 21.8 and 206 | 44,871 and 50,213 |
| Lengths of inferred Neanderthal DNA segments, one event across six settings | 103.69–118.34 | 47,246–47,671 |

These are alternative fits, not dates to average. Table 13.1 strongly favours two events for Ust’-Ishim with either full genotypes or a randomly sampled allele. Table 13.2 gives only 0.001–1.63 for twice the log likelihood gain from fitting a second exponential, with reported p values of .44–.99. The six settings reuse the genome. They vary the recombination map and the rules used to identify segments. We use the gains directly because mixture tests can have unusual null distributions.

## Could a sample this small hide the two dates?

We tested a specific translation between methods. Assume independent segment lengths beyond the 0.2 centimorgan cutoff. Treat the two dates from Table 13.1 as exponential rates per Morgan. Choose the fraction of surviving segments from the recent event so the expected excess length equals the observed single-rate mean. This gives the proposed pair the correct mean in each setting. The shape can still disagree.

* With fitted rate r, the maximised single log likelihood is n(log r − 1). Inverting it recovers **111–140 segments** across the six settings, consistent with the precision of the printed likelihoods and rates.
* For recent and older rates y and o, solve w/y + (1 − w)/o = 1/r. The resulting 8.8–12.1% is a fraction of detected segments under this assumption. It says nothing directly about the percentage of the genome inherited in either episode.
* We generated 10,000 datasets for each of the 12 combinations of settings and date pairs. We scored the fixed generating mixture against the best single exponential in each replicate. A globally optimised two-rate fit can only improve on the fixed candidate. This comparison therefore gives the two-event interpretation room to produce small gains.

Median fixed scores ranged from 43.6 to 57.1. Only **123–279 of 10,000** per setting scored at or below the corresponding published gain plus 0.02 for rounding. In matched single-event simulations the fixed alternative exceeded that threshold just 2–6 times per 10,000. These are simulation frequencies under chosen models. They are neither p values for the observed genome nor evidence that a fitting algorithm found a global maximum.

**A way the translation can fail.** If long stretches are broken up, an independent break process can add a rate to both exponentials. Adding 60 per Morgan to the full-genotype pair and re-matching the mean raises the low-score frequency to 17.6–45.6%. This requires 55–70% of surviving segments to carry the recent rate. We have no estimate of that break rate or fraction. The exercise changes both together. Actual detection, correlations among segments, map errors, continuous exchange and the different distance windows could all matter. See also the [map simulation](MAPCLOCK.md).

## Food and travel

[Both Oxford determinations](https://intchron.org/record/oxa/Russia/Ust-Ishim) give 41,400 radiocarbon years, with standard errors of 1,300 and 1,400. Independent pooling gives 953, close to the 950 used in the [published comparison table](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf#page=9). Both date one bone. Pooling cannot remove a shared dietary effect.

[The original genome study](https://doi.org/10.1038/nature13810) considered freshwater protein plausible. A [later review](https://ipae.uran.ru/sites/default/files/publications/users/The_Paleolithic_diet_of_Siberia_and_Eastern_Europe.pdf#page=7) argues for terrestrial prey using Siberian mammal comparisons. Neither comparison supplies a measured [freshwater reservoir offset](https://doi.org/10.1186/2050-7445-1-24) for this person. We subtract hypothetical offsets from the radiocarbon age before calibration.

| Net offset in radiocarbon years | Median calendar age | Enough time from the Negev at 50 km per generation | At 100 km per generation |
|---:|---:|---:|---:|
| 0 | 44,239 | 1.13% | 23.75% |
| 500 | 43,880 | 2.72% | 37.02% |
| 1,000 | 43,610 | 5.96% | 50.44% |
| 2,000 | 43,000 | 23.97% | 76.99% |

These are independent pairings with [Boker Tachtit charcoal 7736](NEGEV.md). We retain the earlier travel scenario's 25-year generations, equivalent to 2 or 4 km per year, and a 4,068 km straight line. The separate DNA clock uses 29 years. The charcoal need not date departure. The person need not have descended from that campsite. A 1,000-year offset changes the median by 629 calendar years, enough to affect the faster travel scenario. The two full-genotype events remain 5,342 years apart at any bone age.

This evidence permits a connected Southwest Asian population followed by further contact during expansion. It leaves the geography of that contact open. Using the earliest genetic estimate to assign a departure date to a single coastal or inland hub would go beyond what these clocks resolve.

## Reproduce

Run `sh replay_ustdate.sh` with curl, uv and elan. [Code](ustdate.py) checks the supplement and IntCal20 hashes, reconstructs the table fits and uses a fixed random seed. [Output](ustdate.txt) includes a single-determination error sensitivity and six break rates. [Tests](test_ustdate.py) check inversion, mean matching and likelihood calculations. [Lean](UstDate.lean) checks conditional likelihood ordering, travel time and cancellation of the common age. It does not validate the demographic assumptions.
