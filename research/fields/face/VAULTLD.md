# Which skull density and shape markers travel together?

> **Working analysis · open for review.** AI-assisted comparison of public genetic reference data with published associations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Vault%20marker%20inheritance). Only aggregate results are reported.

**Two markers near EYA4 track one another closely across all 26 reference panels. A third marker carrying the same gene label does not.** That matters for the history of the brow. If a change affecting mineral density also changes the position of the forehead, selection on one trait could move the other. The first step is to check whether the genetic studies even point to the same inherited stretch of DNA.

I compared the [vault shape study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10654897/) with the [skull mineral density study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10319806/). The [coordinate comparison](VAULTJOIN.md) found four pairs of lead markers within 50,000 bases. The closest pair turns out to be a much less consistent match than the second closest.

## A direct count on phased chromosomes

For each pair I calculated r², the squared correlation of the two allele indicators on the same chromosome, separately in each [1000 Genomes Phase 3 reference panel](https://www.internationalgenome.org/1000-genomes-summary/). A high value means knowing which allele occurs at one position tells us a lot about which occurs at the other. Squaring removes direction. It does not tell us whether more mineral accompanies more projection.

| Shape marker | Density marker | Bases apart | Panels with variation at both | Minimum / median / maximum r² | Panels at or above 0.90 |
|---|---|---:|---:|---:|---:|
| rs1581525 | rs6965195 | 4,919 | 26 | 0.002 / 0.475 / 0.809 | 0 |
| rs296418 | rs11759873 | 14,590 | 26 | 0.918 / 1.000 / 1.000 | 26 |
| rs12940346 | rs72856781 | 14,873 | 25 | 0.034 / 0.974 / 1.000 | 18 |
| rs9491697 | rs1963689 | 30,492 | 26 | 0.149 / 0.566 / 0.828 | 0 |

Panels have equal weight in the medians. These are sample summaries. A perfect observed correlation in a small panel can miss rare combinations. The panels share population history and provide no independent tests of skull anatomy.

I extended the comparison to all 19 pairs within 500,000 bases from the two printed lists. Of 494 possible comparisons, **436 yielded r² and 45 reached 0.90**. The first three rows above account for 44 of those 45 high values. The remaining one was for rs7813717 and rs10108399, 149,874 bases apart. Thresholds of 0.80 and 0.90 are descriptive. Neither marks a biological boundary.

## Why the gene name can mislead

An [earlier regional study, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4063697/) reports rs3012465 near EYA4 with larger estimated effects on skull density than either limb. As an additional check I compared that marker with each member of the strong pair. Both comparisons had a median r² of 0.017 and a maximum of 0.196 across 26 panels. The other density lead in the same numbered locus, rs13204469, also tracks the shape lead weakly, with a median of 0.014. A history built by merging every mention of EYA4 would lose these distinctions.

The [regional replication analysis](REPLICATION.md) places the strongest rs296418 discovery in segment 11. It repeated in segments 1, 3 and 10, including another frontal region. This makes rs296418 and rs11759873 a useful pair for investigating shared developmental influences. Distinct causal changes can travel together. The MRI surface includes soft tissue, and the density scan averages mineral over projected area. Neither measures [support behind the brow](SINUSWALL.md). The reference data give no evidence about swimming, combat, social organisation or the direction of selection in any population.

## What was missing from the first calculation?

The [Ensembl pairwise service](https://rest.ensembl.org/documentation/info/ld_pairwise_get) returned 213 of the 494 panel comparisons. I kept only Phase 3 panels. Repeating the queries with both reporting thresholds explicitly set to zero returned the same panel values. The [service summary](vaultld.txt) gives lower and upper counts treating all unreported entries as unknown. Taking the median over returned values alone can give a misleading impression. For rs296418 and rs13204469 the nine returned panels have median 0.160, compared with 0.014 using all 26 directly.

I checked the underlying public Phase 3 release separately. All 213 reported comparisons could be calculated directly. The largest absolute difference from Ensembl was 0.1174. I have not established whether the difference arises from sample handling, phasing or estimation. These are two calculations on related data, so agreement is a numerical check only.

* The marker rs202055590 was absent at its expected chromosome 7 position 96,214,343 in the build 37 file. I left all 26 comparisons for that pair unknown.
* In 32 more comparisons one or both allele indicators had zero variance. Correlation is undefined there.
* The remaining 223 comparisons beyond Ensembl's coverage could be calculated. Each panel with n chromosomes contributes r² = (n × joint count − count A × count B)² / [count A × count B × (n − count A) × (n − count B)].

## Reproduction

Run `sh replay_vaultld.sh` here with curl, uv and Lean 4.36.0. The [replay](replay_vaultld.sh) verifies the original tables and coordinate maps, checks the [Ensembl analysis](vaultld.py) and reruns the [direct calculation](phasecheck.py). The latter reads indexed byte ranges from the [public Phase 3 collection](https://www.internationalgenome.org/data/) on AWS, release 20130502, integrated v5a, with its v3 panel assignments. It matches samples to the header of each chromosome and reads phased biallelic calls in memory. It writes no participant data. The [direct results](phasecheck.txt) include the two extra comparisons last. Ensembl is a live service, so changes can trigger a difference against the saved digest. [Tests](test_vaultld.py) cover linkage, filtering, missingness and distance. [Lean](VaultLD.lean) checks coverage arithmetic and threshold comparisons conditional on the results.
