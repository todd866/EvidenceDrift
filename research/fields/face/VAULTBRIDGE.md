# Does a forehead signal travel with the rest of the skeleton?

> **Working analysis · open for review.** AI-assisted comparison of public association summaries and aggregate reference correlations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Vault%20and%20upper%20face). Direct measurements of bone around the orbit would help interpret these signals.

A population of specialist swimmers could pass on variants that affect several skeletal regions. Forehead shape might then change alongside the limbs even without any change in exposure to violence. Equally, a local change in the forehead might leave little sign in limb measurements. **Three markers in a selected comparison have strong associations with both forehead shape and an ultrasound estimate of heel bone density. A fourth has a strong forehead signal and very little evidence of a heel association.** We still lack the direction of change in the brow itself.

## A difference of 327 bases

On chromosome 9, two craniofacial markers lie on the same side of vault marker rs10120728. The closer one has an orbital label. The slightly more distant one has an upper-face label. They tell very different stories.

| Measurement | rs72753905 | rs2417867 |
|---|---:|---:|
| Distance from rs10120728 in GRCh37 | 1,967 bases | 2,294 bases |
| Reference panels with measurable correlation | 15 | 26 |
| Median squared correlation with rs10120728 | 0.00375 | 0.916 |
| Largest squared correlation | 0.0167 | 1.000 |
| Smallest p among 15 vault segments | 0.0646 in 13 | 6.56 × 10⁻⁹ in 5 |
| Heel p, primary model | 0.026 | 4.8 × 10⁻¹⁷ |

The reference sets differ because a marker can be constant within a panel. Even so, at least nine of the 15 panels evaluable for the orbital marker must also be among the 20 where the upper-face marker has squared correlation of at least 0.8. Physical proximity and an attractive anatomical label would have pointed us to the weaker match.

The [original vault lead](VAULTMATCH.md) peaked in forehead segment 5, also reached genome-wide significance in 11, and **did not replicate in either** in the study's adult sample. Its primary heel p is 3.5 × 10⁻¹⁷. The nearby upper-face result in the same childhood scans cannot rescue the missing local adult replication. The two whole-face lookups for rs2417867 give adjusted values of 1.71 × 10⁻¹⁹ and 0.0343. Those studies do not establish that the same point above the eye moved.

## A wider comparison

I placed all 30 [vault leads](https://www.nature.com/articles/s41467-023-43237-8) and 2,579 [craniofacial leads from a version 2 preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776260/) on GRCh37. At 50,000 bases there are 47 pairs covering 26 vault leads. I required the **craniofacial marker itself** to have adjusted p below 0.05 in each of the [White](https://doi.org/10.1038/s41588-020-00741-7) and [Zhang](https://doi.org/10.1038/s41588-022-01038-7) whole-face tests and the whole-vault test in the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12776260.2/media-1.xlsx). This leaves ten craniofacial markers near nine vault leads. At 10,000 bases five vault leads remain. Requiring identical coordinates leaves one, rs970797.

I checked 15 regional scans for nine of the ten. Four peak in segments 5 or 11, the regions most affected by privacy processing in the adult replication scans. These are discovery results. Selecting on the whole vault favours more widespread associations. Each of these four markers has 13 to 16 labels in the preprint's 16-label scheme.

| Craniofacial marker | Peak segment | Peak p | Heel P.NI | Heel P.I |
|---|---:|---:|---:|---:|
| rs55696509 | 11 | 1.12 × 10⁻¹⁸ | 4.0 × 10⁻⁹ | 6.2 × 10⁻⁹ |
| rs970797 | 5 | 1.41 × 10⁻¹⁰ | 0.82 | 0.86 |
| rs2417867 | 5 | 6.56 × 10⁻⁹ | 4.8 × 10⁻¹⁷ | 1.0 × 10⁻¹⁵ |
| rs17101923 | 11 | 1.63 × 10⁻²¹ | 2.3 × 10⁻²³ | 1.5 × 10⁻²² |

For rs10843092 I found the original whole-vault row at GRCh38 chromosome 12 position 28,086,641 but no row at that position in any of the 15 harmonised ranges. The [whole-vault audit](VAULTLOOKUP.md) covers the original file. Its heel values of 4.6 × 10⁻⁸ and 1.2 × 10⁻⁷ straddle the threshold. Even if its peak were frontal, the count passing both heel models at 5 × 10⁻⁸ would stay at three.

## What happened to the chromosome 5 candidates?

Of the [two markers in the FGF10 example](VAULTMATCH.md), rs1351637 appears directly in the preprint with a posterior vault label. Its adjusted face results are 0.0169 and 0.0702. The forehead-associated rs3822730 is absent from the preprint lead list. Neither nearby lead reaches squared correlation 0.8 with it in any reference panel. One of those neighbours, rs6555969, reaches 4.73 × 10⁻⁸ in segment 5 but peaks across the whole vault. Its association cannot simply be assigned to rs3822730. Neither original chromosome 5 marker reaches genome-wide significance for the heel.

## What can travel between studies?

The [heel study](https://doi.org/10.1038/s41588-018-0302-x) and the preprint both use UK Biobank. The two heel models use the same participants. The [whole-vault lookup](VAULTLOOKUP.md) reuses the childhood discovery data. The results are dependent. Neither a shared causal variant nor an independent local replication follows from this screen. The thresholds describe selected candidates, with no joint error guarantee. The regional probabilities give no signed projection or bone thickness. The [reference panels](https://www.internationalgenome.org/category/phase-3/) describe genetic correlation among markers, with no brow measurements.

For [mechanical modelling](BROWFRAME.md), the useful contrast is between a forehead change accompanied by a change in skeletal density and one at fixed density. The genetic results motivate examining both. They cannot specify either change in millimetres, establish an advantage in swimming or identify which communities experienced blows to the head.

## Reproduction

Run `sh research/fields/face/replay_vaultbridge.sh` with curl, uv and Lean. The [replay](replay_vaultbridge.sh) retrieves the roughly 456 MiB heel file, supplementary tables, [genome coordinate chains](https://hgdownload.soe.ucsc.edu/goldenPath/hg38/liftOver/) and indexed ranges. The [script](vaultbridge.py) checks file hashes, marker alleles and positions and reads phased calls in memory. [Output](vaultbridge.txt) includes the [skull density](VAULTJOIN.md) lead distances, where inf means no tabulated lead on that chromosome. The three flags indicate direct testing in White, Zhang and Goovaerts order. Two proxy-dependent comparisons lack confirmed reference matches. The regional rows include all nearby chromosome 5 and 9 candidates as well as the nine available direct passes. [Tests](test_vaultbridge.py) check correlations, peaks and overlap. [Lean](VaultBridge.lean) checks only the panel intersection and missing-marker bounds.
