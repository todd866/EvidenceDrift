# Which genetic signal belongs to the forehead?

> **Working source audit · open for review.** AI-assisted comparison of public association summaries and replication diagrams. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Vault%20marker%20and%20replication). The original segment-level replication probabilities would help resolve the remaining uncertainty.

A published example points to two different markers on chromosome 5. One has a striking association with the side of the head. The other has a replicated association in a forehead region. **Following the marker named in the article would send a researcher studying FGF10 to a different part of the chromosome, 127,305,649 bases away from the lead listed for that gene in the supplement.**

## Reconstructing the example

[Goovaerts and colleagues](https://www.nature.com/articles/s41467-023-43237-8) compare human head shape with gene expression in embryonic mouse skull tissue. Table 1 and the discussion of regional expression pair FGF10 with rs3822730. The paragraph describes a peak in segment 8, strong signals in 4, 7 and 15 and no nominal association in four frontal regions. I checked the [lead table, PDF page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=9), [regional diagrams, pages 10–11](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM4_ESM.pdf#page=10) and all 15 [GWAS Catalog scans](https://www.ebi.ac.uk/gwas/studies/GCST90270327).

| GRCh38 marker | Candidate annotation in supplement | Strongest segment | Segments below 5 × 10⁻⁸ | Replication symbols |
|---|---|---|---|---|
| rs1351637 at 44,441,601 | FGF10 and MRPS30 | 8 | 1, 2, 4, 7, 8, 15 | 1, 4, 7, 8, 15 |
| rs3822730 at 171,747,250 | FGF18 and SMIM23 | 2 | 1, 2, 5 | 1, 2, 5 |

For rs1351637 the smallest discovery p in frontal segments 5, 10, 11 and 12 is 0.109. For rs3822730 all four fall below 0.05 and [segment 5](https://www.ebi.ac.uk/gwas/studies/GCST90270331) reaches 3.40 × 10⁻⁸. **The described distribution fits rs1351637.** A marker label error could explain this while leaving the regional observation intact. I would retain rs3822730 as a lead for studying forehead shape and keep its gene assignment open. Only the authors can confirm the intended cross-species pairing.

## How much of the replication gap survives matching?

The discovery scans measured outer head shape in 6,772 children. The replication study used 16,846 UK Biobank participants. Privacy processing affected the frontal surfaces, especially relevant to segments 5 and 11. The [earlier audit](REPLICATION.md) counted 4 replication symbols among 24 discoveries in those segments and 50 among 84 elsewhere. Markers with broad effects contribute many times to that comparison.

I joined all 108 discoveries to their original p-values by segment, marker ID, position and allele pair. All passed the discovery cutoff. All 30 peak segments and their reported discovery scores agreed within rounding tolerance. For each marker I selected the strongest discovery in the target regions and the remaining segment closest to it in −log₁₀(p), without consulting the replication symbols. Only markers with both kinds of discovery qualify.

| Target and eligible comparator | Markers | Neither repeats | Comparator only | Target only | Both |
|---|---:|---:|---:|---:|---:|
| 5 or 11 against any other segment | 10 | 5 | 3 | 0 | 2 |
| Same, excluding the whole vault as comparator | 10 | 7 | 1 | 0 | 2 |
| All four frontal regions, excluding whole vault | 11 | 8 | 1 | 0 | 2 |

Two of the three discordant comparisons in the first row depend on using the whole vault. Among the ten matched markers, rs3822730 and rs10843158 repeat on both sides. The [ALX1 candidate](REPLICATION.md) repeats in 5 and 11 but has no qualifying comparison region. Matching would discard that local success entirely if used as the sole screen for candidates.

I also allowed **any** target and comparator pair with discovery p-values within a factor of ten. For each eligible marker I took the smallest and largest possible difference between the two binary replication outcomes, then summed across markers. For 5 and 11, seven markers qualify and the comparator wins by two to three successes. Excluding the whole vault leaves six markers and a margin of one to two. Without the factor-of-ten limit the ten-marker margin can be zero. These ranges measure sensitivity to analytic choices, without assigning probabilities to them.

The diagrams contain 54 successes and the paper reports 55. If one success alone is missing from the diagrams, it can erase a one-success margin. A margin of two survives that particular change. More complicated discrepancies remain possible. The exercise is retrospective, regions overlap and matching discovery p-values does not equalise effect sizes, measurement quality or power. It cannot attribute a failure to privacy processing.

## What this changes for a history of the brow

A group could change in frontal outline while retaining much the same support above the eye. A change in the [bone behind the arch](BROWREAR.md) could also alter mechanical behaviour with little surface change. The two chromosome 5 leads give contrasting targets for studying that separation. Neither supplies the direction of a change in bony projection, evidence of protective selection or a ranking of populations by fighting history.

## Reproduction

Run `sh research/fields/face/replay_vaultmatch.sh` from the repository root. The [replay](replay_vaultmatch.sh) checks the [archived article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10654897/) and two supplements by SHA-256. The [analysis](vaultmatch.py) uses the [diagram decoder](replication.py) and [indexed reader](vaultlookup.py) for GCST90270327 through GCST90270341. The catalog files are checked by metadata, marker identity and agreement with the [saved output](vaultmatch.txt). Each discovery entry gives segment, −log₁₀(p) and replication symbol as 0 or 1. The [tests](test_vaultmatch.py) cover matching, the two marker profiles and bounds. [Lean](VaultMatch.lean) checks only the coordinate difference and the conditional one-omission bound.
