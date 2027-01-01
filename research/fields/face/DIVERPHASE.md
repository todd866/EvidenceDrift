# Can a nearby genetic marker trace the spread of a diving variant?

> **Working genetic reanalysis · open for review.** AI-assisted comparison of public reference panels. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Diving%20marker%20transfer). Only aggregate counts and statistics are reported.

Among 5,008 phased reference chromosomes, **998 of the 999 carrying T at rs3008052 also carried A at rs2983527. Look in the other direction and only 998 of 1,875 A copies accompanied T.** A map of A would count 877 extra chromosomes and miss one. Even near-perfect co-occurrence in the first direction leaves considerable ambiguity about the history of the second marker.

The [2018 Bajau study, pp. 8–9](https://nielsen-lab.github.io/pdfs/papers/nomads.pdf#page=8) used three nearby markers when the lead PDE10A marker was absent from a UK health summary. It reports squared correlations of 0.8501, 0.6402 and 0.6140 in the order below and describes the linkage in Europeans. I asked how these relationships vary across the [1000 Genomes Phase 3 panels](https://www.internationalgenome.org/1000-genomes-summary/). The observations concern four markers. None of these panels represents the sampled Bajau community, and there are no diving, spleen or reproductive measurements in this analysis.

## Which markers travel together?

I counted the alleles on the same phased copy of chromosome 6, using T at rs3008052 as the reference for each comparison. The table shows r², the squared correlation of the two allele indicators. Each row pools the panels in one project grouping. The last column reverses the question and asks how often a chromosome carrying the first proxy allele A actually carries the lead T.

| Reference grouping | Lead T / chromosomes | rs2983527 A | rs3008050 T | rs3008049 G | Lead T among rs2983527 A |
|---|---:|---:|---:|---:|---:|
| AFR | 247 / 1,322 | 0.244 | 0.014 | 0.105 | 38.5% |
| AMR | 137 / 694 | 0.575 | 0.335 | 0.643 | 65.9% |
| EAS | 26 / 1,008 | 0.204 | 0.046 | 0.616 | 22.4% |
| EUR | 349 / 1,006 | 0.839 | 0.599 | 0.549 | 89.5% |
| SAS | 240 / 978 | 0.281 | 0.128 | 0.486 | 46.0% |

These are sample counts. The project groupings combine distinct sampling histories, and the pooled totals give each sampled chromosome equal weight. They cannot estimate worldwide prevalence. The European ordering agrees with the paper. The coefficients differ, as can happen with a different reference sample or a different definition of correlation.

The leading proxy changes from rs2983527 in EUR to rs3008049 in EAS. The switch survives removing any one panel within each group, subtracting panel means before calculating correlation, and counting alleles per person instead of using phase. In EAS the G allele at rs3008049 accompanies 18 of 26 lead T copies and 18 of 20 G copies accompany T. With so few observations, sampling and phasing uncertainty matter.

## What limits transfer?

For two alleles with counts x and y among n chromosomes, the overlap can range only from max(0, x+y−n) to min(x,y). At fixed counts the greatest squared correlation occurs at one of those endpoints. In EAS all 26 lead T copies already carry rs2983527 A, but there are 116 A copies. **Even the best possible arrangement of those counts cannot beat r² = 0.204.** Low correlation here requires no breakdown of the lead T and A combination.

Across the 26 separate panels, only four could reach r² of 0.8 for rs2983527 given the observed frequencies, and all four did. For rs3008049, 17 could reach it and only one did. The second contrast leaves more room for differences in how the alleles occur together. Neither result identifies where a variant arose or which historical process shaped its frequency.

I also asked what information remains when the three proxies are read together. Within each project grouping I held out one panel at a time. For each three-marker combination I used the fraction carrying lead T in the remaining panels, falling back to their overall frequency for an unseen combination. Relative to using that overall frequency alone, total squared prediction error fell by 87.8% in EUR and 66.3% in EAS. This predicts one marker from others. It does not predict physiology. The folds share training panels.

## Implications for a coastal history

A small group of divers could teach their children, marry into neighbouring settlements and provision people who never dive. [Household transmission](ISLANDWORK.md) shows how a variant could become widely distributed without increasing in frequency overall. [Genetic connections among maritime settlements](../diversity/BAJOLINKS.md) also depend on how recently one looks. Here even a marker just 749 bases from the lead can be common on chromosomes lacking the lead allele. An old, widespread genetic background could coexist with a much more local change in frequency. These counts cannot distinguish that history from drift, migration or selection for another function.

The [later UK spleen analysis](BAJAU.md) includes the lead marker itself. A poor proxy cannot explain away that direct result. The lead could still tag an unknown causal change differently, or the effect could depend on exposure. Inferring a shared history for spleen size, swimming and skeletal gracility would require additional evidence for each link.

## Reproduction

Run `sh research/fields/face/replay_diverphase.sh` from the repository root. The [replay](replay_diverphase.sh) checks the source PDF, reads small ranges of the public Phase 3 release in memory and compares the aligned data digest and [aggregate results](diverphase.txt). The [analysis](diverphase.py) uses the [build 37 positions](bajau.txt) and [phased reader](phasecheck.py), checking allele order and panel membership. [Tests](test_diverphase.py) enumerate feasible overlap bounds for small counts and check phase, held-out scoring and unseen combinations. [Lean](DiverPhase.lean) checks a lower bound on discordant proxy copies and the upper bound on the positive covariance numerator. It does not establish a causal allele or a history of selection.
