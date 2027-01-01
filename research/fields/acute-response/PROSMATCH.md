# How did four mouse prostate wells become two human stomach cancer cell lines?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPROSMATCH.md). Please use public evidence only.

A [22 December 2026 post](https://x.com/JamieAA_Again/status/2135344603691942109) shared a Strange Models comparison of two control wells. The overlap extends to the knockdown column. **All four images in the gastric colony panel match one contiguous block of the earlier mouse panel.** In the original figures the rows and columns already line up.

| [Yuan et al. 2021, Fig 2c](https://pmc.ncbi.nlm.nih.gov/articles/PMC8806414/#f0002) | [Aytes et al. 2018, Fig 5d](https://www.nature.com/articles/s41467-018-07511-4/figures/5) | Interior r | Detail r |
|---|---|---:|---:|
| AGS control | NPK row 1, control | 0.794 | 0.687 |
| AGS circRNA knockdown | NPK row 1, Nsd2 knockdown 1 | 0.917 | 0.868 |
| MKN45 control | NPK row 2, control | 0.732 | 0.616 |
| MKN45 circRNA knockdown | NPK row 2, Nsd2 knockdown 1 | 0.853 | 0.770 |

The [checker](prosmatch.py) compares four gastric wells with all 18 wells in panels 5d and 5e, including the human DU145 prostate cells. Fixed centres and a common scale ratio of 1.15 were read from the archived JPEGs. Pearson correlations use the inner 24-pixel radius in prostate coordinates, excluding rims. Detail subtracts a Gaussian smooth with σ = 2 pixels. The strongest alternative detail match was 0.090. All assignments persist at radius 20. The figures were selected on a public lead. These are descriptive comparisons.

In the mouse figure, rows repeat a condition. In the gastric figure, rows represent different human cell lines. In both, the second column represents a perturbation, but the molecular targets differ. The [prostate Methods](https://www.nature.com/articles/s41467-018-07511-4) specify 1,000 cells and ten days. The [gastric Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8806414/) specify 800 and fourteen days. These images cannot independently document both accounts. They do not identify who supplied the images or establish whether the adjacent numerical measurements were reused.

## What information did the bar charts discard?

A separate question concerns the prostate paper itself. The Figure 5 legend reports standard deviations, two-sided Student tests and three independent biological experiments in triplicate. The colony Methods explicitly give an aggregate n of nine. We read bar tops and error caps from the PDF's embedded rasters on page 9. The table uses a two-sided unpaired equal-variance test on the displayed summaries with two alternative sample sizes per arm.

| Comparison with control | Printed p | n = 3 | n = 9 |
|---|---:|---:|---:|
| NPK 1 | <0.0001 | 0.00763 | 0.000000209 |
| NPK 2 | <0.00001 | 0.00155 | 0.000000000456 |
| DU145 1 | <0.0001 | 0.0145 | 0.00000228 |
| DU145 2 | <0.0008 | 0.0940 | 0.00161 |

The first three inequalities are compatible with treating nine observations as independent. The fourth, **in a different panel from the matched wells**, is tighter than either calculation. Moving each endpoint by up to two pixels gives a conservative n = 9 range of 0.000943–0.00265 for DU145 2. Pairing, normalization, different error summaries or a different analysis could change this. The n = 3 column holds the displayed SD fixed and cannot recover the actual between-experiment SD.

For DU145 2 we constructed nine positive synthetic relative readings per arm with exactly the indicated sample means and SDs. We changed only the assignment to triplicates and tested the three experiment means per arm. Grouping adjacent ranks gave **p = 0.1034**. Mixing ranks gave **p = 0.00203**. The pooled observations, bars and error caps are identical. These are existence examples, not estimates of the original data or the frequency of either outcome. The missing information is the mapping from wells to biological experiments and any pairing between arms.

## What travelled forward?

A [2025 review, Table 1, reference 179](https://pmc.ncbi.nlm.nih.gov/articles/PMC11748638/#Tab1) lists the gastric RNA–IRTKS mechanism. [Another review, reference 148](https://pmc.ncbi.nlm.nih.gov/articles/PMC12536590/#b0740) discusses the gastric findings. Neither citation supplies new colony measurements. The gastric study also reports other assays, including protein stability experiments, which this image comparison does not test. No treatment recommendation follows from this audit.

The useful records would be the original plate photographs, experiment and well identifiers, per-well counts, normalization and the test inputs behind each graph. These could separate a figure assembly problem from a quantitative one.
