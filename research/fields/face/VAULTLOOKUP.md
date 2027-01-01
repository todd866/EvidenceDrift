# Which sample supplied the skull shape results?

> **Working source audit · open for review.** AI-assisted comparison of public association summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Vault%20sample%20description). The analysis identifies agreement between files. Participant inclusion cannot be verified from these summaries.

**All 2,527 whole-vault probabilities in the preprint's replication workbook match a public file described as covering 6,772 children.** The [version 2 preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776260/) describes the comparison as European and gives a sample size of 4,198. This distinction matters if we want to know whether a finding has travelled between populations, age groups or methods for measuring heads.

## What the public files establish

[Goovaerts and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10654897/) report a main analysis of 6,772 children with global and local ancestry adjustment. They also describe a separate analysis in 4,198 children assigned European ancestry, without local ancestry adjustment. The [whole-vault file metadata](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90270001-GCST90271000/GCST90270327/GCST90270327.tsv.gz-meta.yaml) lists 4,198 and 2,574 participants and local genomic ancestry covariates. These describe the main design.

I read the actual marker tested in each Goovaerts column of [Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12776260.2/media-1.xlsx). When the authors substituted a correlated marker, I searched for that substitute in [GCST90270327](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90270001-GCST90271000/GCST90270327/). I compared unadjusted probabilities before rounding. Each tested ID occurred once in the matched rows of the public file.

| Lookup | Reported | Found | Largest relative difference |
|---|---:|---:|---:|
| Original marker | 2,119 | 2,119 | 4.82 × 10⁻¹⁵ |
| Substitute | 408 | 408 | 4.95 × 10⁻¹⁵ |

The other 52 of 2,579 rows have no vault result. As a second check I selected all 13 leads whose smallest discovery probability was for the whole vault in [the original study, Supplementary Table 1, page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=9). All 13 public file values reproduce the published negative log probabilities within 0.0051 units on the base-10 scale.

The best-supported reading is that the workbook reports the main vault statistics. The file match cannot locate the source of the discrepancy or rule out a metadata error. I would cite these as results matching the public multi-ancestry deposit and leave a European-only comparison unresolved. The [earlier count of 45 markers passing three checks](ORBITVAULT.md) is unchanged. Looking up the same vault file again adds no independent participants.

## Where do the signals appear?

The earlier comparison identified three leads with primary labels for the upper inner orbital region or anterior vault. One, rs10923781, used a substitute in one face study. I also followed rs11757185 because of its proximity to a skull density marker near EYA4. All four were tested directly in the vault study. I looked up the exact markers in all 15 segments, checking identifiers, genome coordinates and allele pairs. Goovaerts and colleagues classify segments 5, 10, 11 and 12 as frontal. Segment 1 covers the whole vault. These regions come from a different segmentation than the preprint's.

| Marker | Whole vault p | Smallest p and its segment | Frontal segments below 0.05 / 60 | Frontal segments below 0.05 / 37,905 |
|---|---:|---|---|---|
| rs2247822 | 3.69 × 10⁻⁵ | 3.69 × 10⁻⁵ in 1 | 11 | None |
| rs9557284 | 1.31 × 10⁻⁵ | 1.31 × 10⁻⁵ in 1 | 5, 11 | None |
| rs10923781 | 1.35 × 10⁻⁸ | 6.38 × 10⁻¹² in 11 | 5, 11 | 5, 11 |
| rs11757185 | 2.36 × 10⁻¹⁸ | 2.03 × 10⁻²⁰ in 2 | 5, 10, 11 | 5, 11 |

The first threshold counts four markers times 15 regions. The four were selected partly for their whole-vault results, making that a lenient exploratory comparison. The second counts all 2,527 workbook lookups times 15 regions, including possible lookups never run here. This is a conservative sensitivity check for that search space. It does not cover every earlier selection decision. The regions overlap and a smaller probability need not mean a larger physical effect.

**The clearest local lead in this comparison is rs10923781.** Its strongest result is in frontal segment 11. That makes its anatomy worth following despite its reliance on a substitute in one separate face study. The two markers tested directly across all three prior studies peak at the whole vault. Neither result tells us how far a bony arch extends over the eye. I could not verify corresponding local effects in the [White](https://doi.org/10.1038/s41588-020-00741-7) and [Zhang](https://doi.org/10.1038/s41588-022-01038-7) face studies. The preprint workbook gives whole-face tests.

For the [mechanical reconstruction](BROWFRAME.md), the next distinction is between changes to the ridge and changes to surrounding support. These unsigned tests of outer shape do not identify the direction of change, the wall beneath the surface, or any history of selection for protection.

## Reproduction

Run `sh research/fields/face/replay_vaultlookup.sh` with curl, uv and elan. The [replay](replay_vaultlookup.sh) downloads a roughly 200 MiB whole-vault file plus source summaries, indexes and small ranges of the 15 harmonised files. The [analysis](vaultlookup.py) checks hashes of the full input tables and coordinate chain, reads segment numbers from accession metadata, converts build 37 to 38, and checks the four harmonised whole-vault values against the workbook. The [results](vaultlookup.txt) include all 60 lookups. [Tests](test_vaultlookup.py) check index parsing, result coverage, minima and threshold counts. [Lean](VaultLookup.lean) checks only the nesting of the two thresholds and the interval containing the two rounded whole-vault values.
