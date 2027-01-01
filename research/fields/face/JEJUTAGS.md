# What travels with the Jeju diving marker?

> **Working reanalysis · open for review.** AI-assisted comparison of public aggregate allele counts and linkage disequilibrium estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jeju%20marker%20neighbours). Paired allele counts from Jeju and mainland Korea would be especially informative.

[A comparison with heel and skull shape studies](DIVEVAULT.md) follows these markers into two skeletal measurements.

[Aguilar-Gómez and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12129667/) report a 33% frequency for C at rs66930627 on Jeju and 7% in mainland Korea. They relate the marker to diastolic pressure during a simulated dive. A [comparison with public reference samples](JEJUPOOL.md) found similar frequencies to Jeju in places with very different histories. What does that similarity tell us about the surrounding stretch of DNA?

**A variant just 45 bases away is an excellent proxy in all five European reference samples and cannot be an equally strong proxy in any of the five East Asian samples.** A second variant 101 bases in the other direction tracks the marker closely in two East Asian samples. The reference panels do not include Jeju. They show why it matters to measure the local genetic background before interpreting a shared allele frequency.

## Two neighbours of the same marker

I chose two contrasting nearby markers after looking at [Ensembl's regional linkage results](https://rest.ensembl.org/documentation/info/ld_id_get) with window_size=100 kb across 26 Phase 3 samples. The examples deliberately illustrate variation. The replay starts with these two choices. It does not estimate how often this happens across the genome.

On GRCh38 chromosome 1 the three positions are [161704696, A at rs10917724](https://www.ensembl.org/Homo_sapiens/Variation/Explore?v=rs10917724), [161704797, C at rs66930627](https://www.ensembl.org/Homo_sapiens/Variation/Explore?v=rs66930627) and [161704842, G at rs67618914](https://www.ensembl.org/Homo_sapiens/Variation/Explore?v=rs67618914). These are the two alleles being compared with the central C, separately. I use squared correlation (r²) of at least 0.8 as a descriptive threshold for a strong proxy. It says nothing about which variant affects a trait.

| Phase 3 reference sample | A / C / G copies | Chromosomes | A with C, r² | G with C, r² | Highest possible G with C, r² |
|---|---:|---:|---:|---:|---:|
| Chinese Dai (CDX) | 13 / 13 / 0 | 186 | 1.000 | undefined | undefined |
| Beijing Han (CHB) | 11 / 14 / 3 | 206 | .774 | .077 | .203 |
| Southern Han (CHS) | 12 / 15 / 1 | 210 | .788 | .062 | .062 |
| Tokyo Japanese (JPT) | 16 / 17 / 10 | 208 | .936 | .446 | .567 |
| Kinh (KHV) | 13 / 15 / 3 | 198 | .719 | .188 | .188 |
| Finnish (FIN) | 2 / 66 / 64 | 198 | unreported | .955 | .955 |
| Gujarati Indian in Houston (GIH) | 7 / 64 / 56 | 206 | .078 | .828 | .828 |

Across the five East Asian samples, 74 chromosomes carry C and only 17 carry G. At least 57 C copies therefore lack G even if every G occurs alongside C. In the five European samples, G with C has reported r² from .930 to .963. The counts rule out an r² of .8 for A with C in all five European samples even though the pairwise service omits those estimates. A missing result alone does not establish a weak link.

For n chromosomes with x and y copies at the two sites, the number k with both lies between max(0,x+y−n) and min(x,y). The squared correlation is (nk−xy)² divided by x y (n−x)(n−y). Its maximum occurs at an endpoint. This calculation assumes both sites were called on the same panel and each has two observed alleles. A constant marker gives no correlation. The counts are finite sample observations. They provide no population-wide impossibility result.

## Give the central allele the same frequency everywhere

I held each neighbour's estimated frequency conditional on C or on the other central allele fixed, then weighted those two frequencies by 0.33 and 0.67. This is a comparison of hypothetical mixtures, with no simulation of inheritance or selection. It asks how far the neighbourhoods could still differ when the central frequencies match.

| Sample supplying the conditional frequencies | A after weighting | G after weighting |
|---|---:|---:|
| Beijing Han | 25.9% | 4.9% |
| Tokyo Japanese | 31.1% | 17.8% |
| Finnish | 1.0–1.1% | 32.0% |
| Gujarati Indian in Houston | 3.6% | 28.9% |

The Finnish A interval is rounded outwards. For missing r² the calculation admits every feasible joint count. For reported r² it solves the squared equation in both directions, retaining feasible signs with 0.0001 tolerance in r² at the boundary. Estimated linkage can imply fractional counts. The [full results](jejutags.txt) give extrema, not confidence intervals. In the Tuscan sample exactly half the chromosomes carry C and both signs fit the reported G correlation. The two G results are 32.4% and 65.8%. Squaring loses direction. No three-site sequence is inferred here.

## What would distinguish histories on Jeju?

A specialist group could expand through intermarriage while passing along a particular stretch of DNA. Alternatively, selection could act on several backgrounds already present, or a nearby functional variant could rise with the measured marker. Bottlenecks and migration also affect these patterns. Even a close association in one modern sample cannot identify the original target of selection.

The useful next comparison is how often C appears with each neighbour in divers, island controls and mainland controls, alongside the [occupational frequency split](JEJUPOOL.md). A shared local pattern across occupations would fit common inheritance but would leave the direction of spread unresolved. Differences could reflect ancestry, recruitment or sampling. There is no basis here for assigning physiology, occupation or coastal ancestry to an individual from a marker.

## Replay

Run `sh replay_jejutags.sh` here with Python 3.10+, curl and Lean 4.36.0. The [script](replay_jejutags.sh) retrieves aggregate counts and [pairwise estimates](https://rest.ensembl.org/documentation/info/ld_pairwise_get) from Ensembl. The [analysis](jejutags.py) checks coordinates, [Phase 3 totals](jejupool.py) and canonical data digests through the output comparison. [Tests](test_jejutags.py) enumerate small joint tables and check missing and ambiguous cases. [Lean](JejuTags.lean) checks the Tokyo ceiling below .8 and the 57-copy lower bound conditional on the counts.
