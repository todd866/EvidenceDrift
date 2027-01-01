# How often do the forehead shape and skull density markers come apart?

> **Working analysis · open for review.** AI-assisted analysis of published results and public reference genotypes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Skull%20marker%20phase).

**Only 11 of 2,504 people had different numbers of A alleles at the two markers near EYA4.** The A at rs11759873 was associated with higher skull mineral density in the [density study, supplement pp. 13–14](https://pmc-oa-opendata.s3.amazonaws.com/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf#page=13). It almost always travelled with A at rs296418, a marker associated with forehead shape in the [vault study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10654897/).

This matters for reconstructing how traits evolved together. Imagine a population in which changes in growth, nutrition and mechanical loading all affect skull development. If a heritable shift in one trait spreads, a nearby variant affecting another trait could spread with it. A single variant affecting both traits could leave a similar pattern. Even a very large association with each trait could tell us little about which change mattered for reproductive success.

## Two ways of counting

The [earlier comparison](VAULTLD.md) squared the correlation and lost its sign. Here are all 5,008 phased chromosome copies in the [1000 Genomes Phase 3 reference sample](https://www.internationalgenome.org/1000-genomes-summary/). These are reference genotypes, separate from the phenotypic studies.

| rs296418 | rs11759873 A | Other allele |
|---|---:|---:|
| A | 3,653 | 6 |
| G | 7 | 1,342 |

The 13 discordant chromosome copies need not give 13 people with different counts. Each person contributes two copies and opposite differences can cancel. The second calculation counts each allele zero, one or two times per person. This survives swaps of phase within a person. Calling errors could still matter when differences are so rare.

## How much independent variation is available?

For all four pairs [within 50 kb](VAULTJOIN.md), I centered both allele counts within each of 26 reference panels, then fitted a common linear slope. The fraction of variation left in one count after fitting the other is 1 − r² using the pooled centered counts. The last column repeats the entire calculation dropping one panel at a time. These ranges measure sensitivity to sample composition.

| Shape / density markers | Fraction left | Range omitting one panel |
|---|---:|---:|
| rs1581525 / rs6965195 | 60.69% | 58.85–62.20% |
| rs296418 / rs11759873 | **1.17%** | **0.88–1.24%** |
| rs12940346 / rs72856781 | 11.54% | 9.55–12.31% |
| rs9491697 / rs1963689 | 48.87% | 47.48–50.11% |

For EYA4, the dosage correlation was positive in every panel and exactly +1 in 18. With equal independent error variance in a linear model, adding the other marker multiplies the sampling variance of the first coefficient by about 85 in this design. That figure describes the difficulty of separating two predictors. It says nothing about the percentage of forehead shape inherited or explained.

## Which way does the forehead move?

The [shape table, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=9) lists A and G. The authors describe counting the major allele. Their [shape map, p. 15, with legend on p. 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM4_ESM.pdf#page=15) shows a central outward region flanked by inward regions in the front view. The caption defines displacement relative to the average and leaves the allele for that plotted direction unspecified. A signed displacement per copy at named landmarks would resolve this ambiguity. The strongest discovery segment, 11, also [missed the replication threshold](REPLICATION.md).

Even with that sign, an outer head surface and whole-skull mineral density leave local bone thickness, brow projection and resistance to impact unmeasured. To connect the historical account to anatomy, the useful observation would be all three local measures in the same people, alongside the linked genotypes and developmental history. A coastal or inland label alone would collapse much of that variation.

## Reproduce

Run `sh research/fields/face/replay_vaultphase.sh` from the repository root with curl, uv and Lean via elan. The [replay](replay_vaultphase.sh) checks the source PDFs and coordinate chains by digest, reads public VCF ranges in memory and compares the aggregates to the [saved output](vaultphase.txt). The figure interpretation is manual. [Python](vaultphase.py) uses the [Phase 3 reader](phasecheck.py) and matches forward-strand allele letters, assuming the published density allele is on that strand. The output encodes shape A1 then density-increasing allele as two indicators in n00 through n11. Flipping either coding preserves the residual fraction. Positive and negative count panels by dosage covariance. Collinear counts exclude invariant panels.

[Tests](test_vaultphase.py) check coding, phase cancellation and centering. [Lean](VaultPhase.lean) checks the arithmetic and proves that shifting integer coefficients between identical predictors preserves a linear prediction. It does not verify the input data or establish a biological mechanism.
