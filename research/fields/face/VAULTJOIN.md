# Where do skull density and head shape point to the same part of the genome?

> **Working analysis · open for review.** AI-assisted comparison of published summary results. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Skull%20density%20and%20vault%20shape). Identification of a possible additional density signal would help.

A family could inherit a tendency toward lower mineral density across much of the skeleton while retaining a projecting brow. One question is whether the inherited influences on skull density also affect where the surface of the head projects. **Several genetic signals for the two traits lie unusually close together in a local comparison. The anatomical correspondence is much less clear.**

Among 30 markers associated with vault shape, four lie within 50,000 DNA bases of a skull-density signal. None of those four repeated in its strongest discovery region. Two repeated elsewhere. This distinction matters because a result for the whole head or another region may tell us little about the bone directly over the eye.

## What was measured?

The [skull mineral density study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10319806/) combined about 43,800 participants from 21 studies. It measured mineral per projected area. The [vault shape study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10654897/) used MRI-derived outer head surfaces from 6,772 children, then tested the shape associations in 16,846 UK Biobank participants. A surface can change with soft tissue, skull growth and the shape of the underlying braincase. Neither study measured resistance to a blow.

I joined the [density table, pages 13–14](https://pmc-oa-opendata.s3.amazonaws.com/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf#page=13) to the [shape table, page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=9). Their genome reference versions differ. I mapped each density position from GRCh37 to GRCh38 using the [UCSC chain](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/), subtracting one before conversion and adding one afterwards. Each position mapped once on the same chromosome. No marker identifier appears on both lists.

The density article reports 79 independent signals. I recover 78 distinct marker rows covering every numbered locus from 1 to 59. I leave that discrepancy open. Even if one more position is added, it can bring at most one more shape lead inside the 50,000 or 100,000 base windows. The minimum separation of shape leads on a chromosome is 268,287 bases. That bound assumes the existing coordinates stand.

## Nearby in the genome, where on the head?

I used the [regional replication check](REPLICATION.md) to distinguish a repeat in any tested segment from a repeat where the discovery association was strongest. Segment 1 covers the whole vault. Other segments are smaller and can overlap. The links below check the four closest density coordinates against Ensembl. The marker names label associations. They do not identify causal genes.

| Shape lead | Nearest density marker | Bases apart | Strongest segment | Repeated segments |
|---|---|---:|---:|---|
| rs1581525 near CPED1 | [rs6965195](https://rest.ensembl.org/variation/human/rs6965195?content-type=application/json) | 4,919 | 12 | None |
| rs296418 near EYA4 | [rs11759873](https://rest.ensembl.org/variation/human/rs11759873?content-type=application/json) | 14,590 | 11 | 1, 3, 10 |
| rs12940346 | [rs72856781](https://rest.ensembl.org/variation/human/rs72856781?content-type=application/json) | 14,873 | 1 | 6, 10, 12 |
| rs9491697 near RSPO3 | [rs1963689](https://rest.ensembl.org/variation/human/rs1963689?content-type=application/json) | 30,492 | 3 | None |

**EYA4 is worth following for overlap.** Its shape signal repeated in another frontal region, segment 10. **ALX1 is worth following for location.** The marker rs11609649 repeated in its peak region, segment 5, and in segment 11. Its closest listed density marker lies 4.84 million bases away. The criteria select different leads. Absence from the published density list leaves smaller effects possible.

| Search radius in bases | Shape leads nearby | Repeated anywhere | Repeated at peak | Local peaks among nearby leads | Repeated at local peak |
|---:|---:|---:|---:|---:|---:|
| 50,000 | 4 | 2 | 0 | 3 | 0 |
| 100,000 | 6 | 4 | 1 | 3 | 0 |
| 250,000 | 9 | 7 | 4 | 3 | 0 |
| 500,000 | 10 | 7 | 4 | 3 | 0 |
| 1,000,000 | 11 | 7 | 4 | 4 | 0 |
| All leads | 30 | 20 | 14 | 17 | 6 |

Count each shape lead once, even when several density markers sit nearby. Two shape leads can share a density neighbour. Only three local peaks enter the 500,000-base comparison, too few to infer that shared biology preferentially affects the whole vault.

As a location check I moved all shape coordinates together by 1 through 5 million bases in 100,000-base steps in either direction. At 50,000 bases the 82 shifted lists gave zero or one nearby lead, versus four observed. At 500,000 they gave zero to two, versus ten. This preserves spacing within chromosomes but ignores differences in gene density, variant coverage and correlation among nearby variants. Overlapping shifts are dependent. Treat this as a descriptive comparison. A shared causal signal would require regional association data and appropriate estimates of how variants are inherited together.

## What this changes for coastal histories

[Skull and limb mineral density](SKULLSHARE.md) share some genetic variation. The present comparison makes shared influences on mineralisation and head shape plausible too. Neither comparison supplies the direction of change in a [frontal wall](SINUSWALL.md) if swimming favours a lighter skeleton. A maritime community could change childhood workloads and [the social rewards of contests](SHORESTATUS.md) at the same time. To connect that history to the face, we need measurements that locate the bony surface, its internal support and its relation to the eye in the same heads.

Run `sh replay_vaultjoin.sh` here with curl, uv and Lean 4.36.0. The [script](replay_vaultjoin.sh) pins two PDFs and the coordinate chain by digest, reuses the checked [segment readings](replication.txt), and runs the [analysis](vaultjoin.py), [output comparison](vaultjoin.txt), [tests](test_vaultjoin.py) and [Lean checks](VaultJoin.lean). Ensembl positions are frozen cross-checks. Lean verifies a distance subtraction and the spacing implication conditional on the extracted minimum. No individual genotypes or scans were used.
