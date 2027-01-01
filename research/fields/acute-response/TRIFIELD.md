# How did the same two microscope fields come to illustrate three different cancers?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTRIFIELD.md). Please use public evidence only.

Eight panels in three papers reduce to three matching microscope fields. Two fields appear in all three papers. A third connects the colorectal and lung papers. The striking part is that **both sides of a published treatment comparison recur under different experimental labels**.

The lead came from a [23 December 2026 post by Jamie Andrews](https://x.com/JamieAA_Again/status/2135676792530960435) embedded in [PAL's 29 December report](https://pal.be/2026/12/ai-dezelfde-foto-drie-kankerstudies/). We compared the archived figures directly. The table gives the panel assignments we could reproduce, without claiming priority.

| Matching field | [Bone, Fig 8A, MG63](https://pmc.ncbi.nlm.nih.gov/articles/PMC7017125/#cells-09-00087-f008) | [Colorectal, Fig 2, SW480](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091620/#Fig2) | [Lung, Fig 4C, H1975](https://pmc.ncbi.nlm.nih.gov/articles/PMC6923952/#f4-ol-0-0-11102) |
|---|---|---|---|
| 1 | B0 control | CD panel d, VDR knockdown plus scramble | L7 miR-512-5p inhibitor |
| 2 | B1 2ME plus arsenic trioxide | CE panel e, VDR and β-catenin knockdown | L4 blank |
| 3 | — | CA panel a, control | L5 negative control |

Panel d matters here. The colorectal paper also shows VDR knockdown alone in panel c. The match is to the scramble comparator in d. The lung blank and negative control are likewise distinct. In the bone paper the endpoint is migration. The other two papers describe invasion.

## Does the geometry agree across all three papers?

The [checker](trifield.py) pins three PMC JPEGs by SHA-256 and compares all 66 cross-paper pairs in these figures. There are two bone panels, five colorectal panels and eight lung panels including four A549 images in Fig 4A. It searches a central 97 × 71 pixel patch over rotations, reflections, translation and scale, then refines the position and two axis scales. The table reports grayscale Pearson correlations on overlapping pixels outside that patch and a buffer, excluding borders.

| Pair | Orientation of second crop relative to first | Outside pixels | Correlation |
|---|---|---:|---:|
| B0–CD | half turn | 12,708 | 0.9080 |
| CD–L7 | half turn | 14,973 | 0.9028 |
| B0–L7 | unchanged | 7,154 | 0.8775 |
| B1–CE | top to bottom reflection | 12,708 | 0.9101 |
| CE–L4 | top to bottom reflection | 13,141 | 0.9223 |
| B1–L4 | unchanged | 6,114 | 0.8978 |
| CA–L5 | unchanged | 13,839 | 0.9101 |

The highest remaining correlation was 0.0829. For each triplet we independently fitted the bone-to-lung alignment and compared it with the route through the colorectal image. Across the common interior, the maximum disagreement was 0.1091 lung pixels or less for field 1 (15,326 positions) and 0.0132 or less for field 2 (13,965 positions).

Seven pairwise matches represent three fields. The geometry checks that the same structures coincide across all three images. The pixels are spatially correlated, the papers were selected on a public lead and the 0.8 cutoff used to collect transforms was chosen after inspection. These numbers give neither a prevalence estimate nor a probability of wrongdoing. The search can miss other matches.

## What breaks?

The same physical field cannot independently document three different cell lines and interventions. These panels fail as independent visual support for the stated comparisons. The figures alone cannot tell us which labels, if any, are correct, who supplied the images, or whether the plotted means came from these fields. A figure assembly error and reuse of measurements would have different consequences.

The decisive records would link original image files to wells, treatments, replicate identifiers and the counts entering figures 8B, 2f and 4D. If independently traceable counts reproduce the graphs, the image problem could be confined to illustration. If the counts share the same provenance problem, the quantitative comparisons themselves need reanalysis. No patient treatment effect was measured here.
